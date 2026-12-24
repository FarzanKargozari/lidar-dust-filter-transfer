import numpy as np
import pytest

from dustfilter.data import DUST, find_frames, select, sequence_of, split_of
from dustfilter.experiment import markdown, run
from dustfilter.features import IntensityScale, point_features
from dustfilter.filters import dror, lidror
from dustfilter.metrics import bootstrap, count, scores


def test_frames_load_and_wrong_sizes_are_refused(dataset, tmp_path):
    points, intensity, labels = find_frames(dataset, "ouster")[0].load()
    assert points.shape == (4100, 3) and len(intensity) == len(labels) == 4100
    (tmp_path / "m1").mkdir()
    np.zeros(8, np.float32).tofile(tmp_path / "m1/a_1.bin")
    np.zeros(3, np.uint8).tofile(tmp_path / "m1/a_1.label")
    with pytest.raises(ValueError, match="labels"):
        find_frames(tmp_path, "m1")[0].load()


def test_a_sequence_is_in_one_split_for_every_sensor(dataset):
    assert sequence_of("site3_run2_00017") == "site3_run2"
    seen = {}
    for sensor in ("ouster", "ls128"):
        for split in ("train", "tune", "test"):
            for frame in select(find_frames(dataset, sensor), split, 100):
                assert seen.setdefault(frame.sequence, split) == split == split_of(frame.sequence)


def test_neighbour_count_does_not_include_the_point_itself():
    cluster = np.zeros((5, 3)) + [5, 0, 0]
    assert dror(cluster, np.zeros(5), min_points=5).all()       # four neighbours each
    assert not dror(cluster, np.zeros(5), min_points=4).any()


def test_lidror_keeps_bright_points():
    points = np.array([[5.0, 0, 0], [50, 0, 0]])
    assert lidror(points, np.array([2.0, 90.0])).tolist() == [True, False]


def test_ranks_remove_a_change_of_scale():
    values = np.random.default_rng(0).integers(0, 40, 5000).astype(float)
    a, b = IntensityScale("rank", values)(values), IntensityScale("rank", 7 * values)(7 * values)
    assert np.allclose(a, b) and 0 <= a.min() and a.max() <= 100


def test_features_are_finite_and_see_flat_ground():
    rng = np.random.default_rng(0)
    flat = np.column_stack([rng.uniform(0, 2, (4000, 2)), np.full(4000, 0.1)])
    blob = np.column_stack([rng.uniform(0, 2, (4000, 3))])
    f, g = (point_features(p, np.ones(4000)) for p in (flat, blob))
    assert np.isfinite(f).all() and f[:, 6].max() < 1e-6 < g[:, 6].mean()


def test_scores_and_paired_difference():
    points, labels = np.array([[1.0, 0, 0], [2, 0, 0], [3, 0, 0], [90, 0, 0]]), np.array([DUST, DUST, 13, 13])
    c = count(points, labels, np.array([True, False, True, True]))
    assert c.tolist() == [1, 2, 2, 1, 1]
    assert scores(c)["dust_precision"] == pytest.approx(1 / 3)
    same = bootstrap({"a": c, "b": c}, {"a": c, "b": c})
    assert same["dust_f1"] == {"value": 0.0, "interval_95": [0.0, 0.0]}


def test_whole_experiment(dataset):
    report = run(dataset, ["ouster", "ls128"], {"train": 9, "tune": 6, "test": 9}, log=lambda *_: None)
    found = {(r["method"], r["tuned_on"], r["tested_on"]): r for r in report["results"]}
    assert found["no filter", "ouster", "ls128"]["dust_recall"]["value"] == 0
    raw = found["Intensity, tuned [raw]", "ouster", "ls128"]["dust_recall"]["value"]
    rank = found["Intensity, tuned [rank]", "ouster", "ls128"]["dust_recall"]["value"]
    assert rank > raw + 0.3  # the made-up sensors differ only in intensity scale
    assert "| Method | Tuned on |" in markdown(report)
