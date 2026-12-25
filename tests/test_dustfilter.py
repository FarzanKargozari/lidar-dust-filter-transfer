import json
import sys
import zipfile

import numpy as np
import pytest

from dustfilter import extract, report, run, studies
from dustfilter.clouds import match_intensity, measure
from dustfilter.data import DUST, Frame, find_frames, sequence_of, time_of
from dustfilter.features import IntensityScale, point_features
from dustfilter.filters import dror, lidror
from dustfilter.methods import Method, Rule, choose
from dustfilter.metrics import bootstrap, count, kinds, scores
from dustfilter.splits import UNKNOWN, session_folds, sessions, shared_sessions


def quiet(*_):
    pass


# Reading

def test_frames_load_and_wrong_sizes_are_refused(dataset, tmp_path):
    points, intensity, labels = find_frames(dataset, "ouster")[0].load()
    assert points.shape == (4100, 3) and len(intensity) == len(labels) == 4100
    (tmp_path / "m1").mkdir()
    np.array([[0, 0, 0, 5], [1, 2, 3, 5]], np.float32).tofile(tmp_path / "m1/z_1.bin")
    np.array([9, 9], np.uint8).tofile(tmp_path / "m1/z_1.label")
    assert len(find_frames(tmp_path, "m1")[0].load()[0]) == 1  # the missing return is dropped
    np.zeros(8, np.float32).tofile(tmp_path / "m1/a_1.bin")
    np.zeros(3, np.uint8).tofile(tmp_path / "m1/a_1.label")
    with pytest.raises(ValueError, match="labels"):
        find_frames(tmp_path, "m1")[0].load()


def test_names_give_sequence_and_time():
    assert sequence_of("sequence_0111_ls64_0001_1712989108_5012841") == "sequence_0111"
    assert time_of("sequence_0111_ls64_0001_1712989108_5012841") == 1712989108
    assert time_of("sequence_0146_ouster_0001_4_739198312") is None  # the clock was never set


def test_extract_takes_labelled_frames_in_time_order(dataset, tmp_path, monkeypatch):
    archive = tmp_path / "x.zip"
    with zipfile.ZipFile(archive, "w") as z:
        for path in sorted((dataset / "ouster").iterdir()):
            z.write(path, f"LiDARDustX/ouster/{path.name}")
    monkeypatch.setattr(sys, "argv", ["extract", str(archive), str(tmp_path / "out"), "--sensors", "ouster", "--per-sequence", "1"])
    extract.main()
    assert len(find_frames(tmp_path / "out", "ouster")) == 8


# Splits

def frame(sensor, sequence, time):
    return Frame(sensor, sequence, None, time)


def test_sessions_join_recordings_that_are_close_in_time():
    found = sessions([frame("a", "1", 0), frame("a", "1", 30), frame("a", "2", 100), frame("b", "3", 110),
                      frame("a", "4", 9000), frame("b", "5", None)], gap=900)
    assert found["a", "1"] == found["a", "2"] == found["b", "3"] != found["a", "4"]
    assert found["b", "5"] == UNKNOWN
    assert shared_sessions(found, ["a", "b"]) == [found["a", "1"]]


def test_folds_spread_the_sequences():
    found = {("a", str(i)): f"s{i // 2}" for i in range(16)}
    folds = session_folds(found, 4)
    sizes = np.bincount([folds[s] for s in found.values()])
    assert sizes.tolist() == [4, 4, 4, 4]


# Filters and features

def test_neighbour_count_does_not_include_the_point_itself():
    cluster = np.zeros((5, 3)) + [5, 0, 0]
    assert dror(np.vstack([cluster, [[90, 0, 0]]]), np.zeros(6), min_points=5)[:5].all()  # four neighbours each
    assert not dror(cluster, np.zeros(5), min_points=4).any()


def test_lidror_keeps_bright_points():
    points = np.array([[5.0, 0, 0], [50, 0, 0]])
    assert lidror(points, np.array([2.0, 90.0]), min_points=1).tolist() == [True, False]


@pytest.mark.parametrize("name", ["DROR", "LIDROR"])
def test_study_and_plain_filters_agree(dataset, name):
    f = find_frames(dataset, "ouster")[0]
    points, intensity, labels = f.load()
    cloud = measure(f, "s", points, intensity, labels, limit=10**6)
    ours = Rule(name, intensity=name == "LIDROR", neighbours=True)(cloud, (8.0, 0.0022, 5))
    plain = {"DROR": dror, "LIDROR": lidror}[name](points, intensity)
    assert (ours == plain).mean() > 0.9995  # 32-bit distances may differ at the border


def test_ranks_remove_a_change_of_scale():
    values = np.random.default_rng(0).integers(0, 40, 5000).astype(float)
    a, b = IntensityScale("rank", values)(values), IntensityScale("rank", 7 * values)(7 * values)
    assert np.allclose(a, b) and 0 <= a.min() and a.max() <= 100


def test_matched_intensity_has_the_other_distribution_and_the_same_order():
    rng = np.random.default_rng(0)
    own, other = rng.exponential(10, 20000), rng.uniform(100, 200, 20000)
    changed = match_intensity(own, other)(own)
    assert np.percentile(changed, [10, 50, 90]) == pytest.approx([110, 150, 190], abs=2)
    assert (np.diff(changed[np.argsort(own)]) >= 0).all()


def test_features_are_finite_and_see_flat_ground():
    rng = np.random.default_rng(0)
    flat = np.column_stack([rng.uniform(0, 2, (4000, 2)), np.full(4000, 0.1)])
    blob = np.column_stack([rng.uniform(0, 2, (4000, 3))])
    f, g = (point_features(p, np.ones(4000)) for p in (flat, blob))
    assert np.isfinite(f).all() and f[:, 6].max() < 1e-6 < g[:, 6].mean()


# Scores and tuning

def test_scores_and_paired_difference():
    points, labels = np.array([[1.0, 0, 0], [2, 0, 0], [3, 0, 0], [90, 0, 0]]), np.array([DUST, DUST, 13, 13])
    c = count(kinds(points, labels), np.array([True, False, True, True]))
    assert c.tolist() == [1, 2, 2, 1, 1]
    assert scores(c)["dust_precision"] == pytest.approx(1 / 3)
    same = bootstrap({"a": c, "b": c}, {"a": c, "b": c})
    assert same["dust_f1"] == {"value": 0.0, "interval_95": [0.0, 0.0]}


def test_the_two_goals_choose_differently():
    results = {"careful": np.array([70, 100, 0, 0, 50.]), "strong": np.array([95, 100, 200, 20, 50.]),
               "stronger": np.array([99, 100, 400, 40, 50.])}
    assert choose(results, "recall") == "strong" and choose(results, "f1") == "careful"


# Studies

def few_methods():
    return [Method("no filter"), Rule("intensity threshold", intensity=True),
            Rule("intensity threshold, ranks", "rank", intensity=True), Rule("LIDROR", intensity=True, neighbours=True)]


@pytest.fixture(scope="module")
def loaded(dataset):
    return studies.load(dataset, ["ouster", "ls128"], quiet)


def recall(tally, *key):
    return scores(sum(tally.counts[key].values()))["dust_recall"]


def test_transfer_shows_the_intensity_gap_and_ranks_close_it(loaded):
    clouds, _, where = loaded
    tally, _, _ = studies.transfer(clouds, where, ["ouster", "ls128"], methods=few_methods, log=quiet)
    raw = recall(tally, "intensity threshold", "recall", "ouster", "ls128")
    assert recall(tally, "intensity threshold, ranks", "recall", "ouster", "ls128") > raw + 0.3
    assert recall(tally, "no filter", "recall", "ouster", "ls128") == 0
    assert all(len(v) == 8 for v in tally.counts.values())  # each sequence is tested once


def test_no_method_is_tested_on_a_session_that_it_learned_from(loaded):
    clouds, _, where = loaded
    tested = []

    class Spy(Method):
        def fit(self, train, tune, seed=0):
            assert train and tune and not {id(c) for c in train} & {id(c) for c in tune}
            super().fit(train, tune, seed)
            self.sessions = {c.session for c in train + tune}
            return self

        def prepare(self, cloud):
            if hasattr(self, "sessions"):
                tested.append(cloud.session in self.sessions)

    for study in (studies.transfer, studies.shared):
        study(clouds, where, ["ouster", "ls128"], methods=lambda: [Spy("spy")], log=quiet)
    assert len(tested) == 2 * 2 * len(clouds) and not any(tested)


def test_empty_folds_are_passed_over():
    assert studies.tuning_and_training([[], ["a"], ["b", "c"]]) == (["a"], ["b", "c"])
    with pytest.raises(ValueError, match="three folds"):
        studies.tuning_and_training([[], [], ["a"]])


def test_controlled_study_changes_only_what_it_says(loaded):
    clouds, read, where = loaded
    _, models, fold_of = studies.transfer(clouds, where, ["ouster", "ls128"], methods=few_methods, log=quiet)
    tally = studies.controlled(read, where, models, fold_of, ["ouster", "ls128"], names=("intensity threshold",), log=quiet)
    same = recall(tally, "intensity threshold", "recall", "ouster", "unchanged")
    assert recall(tally, "intensity threshold", "recall", "ouster", "intensity scale of ls128") < same - 0.3
    assert recall(tally, "intensity threshold", "recall", "ouster", "half of the points") == pytest.approx(same, abs=0.05)


def test_no_tuned_rule_beats_the_ceiling(loaded):
    clouds, _, where = loaded
    best = {(r["method"], r["tested_on"]): r["dust_f1"] for r in studies.ceiling(clouds, ["ouster", "ls128"])}
    tally, _, _ = studies.transfer(clouds, where, ["ouster", "ls128"], methods=few_methods, log=quiet)
    for sensor in ("ouster", "ls128"):
        tuned = scores(sum(tally.counts["LIDROR", "f1", sensor, sensor].values()))["dust_f1"]
        assert tuned <= best["LIDROR", sensor] + 0.01 and best["DROR", sensor] <= best["LIDROR", sensor] + 1e-9


def test_command_writes_all_results(dataset, tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["run", str(dataset), "--sensors", "ouster", "ls128", "--pairs", "ouster,ls128",
                                      "--seeds", "0", "--out", str(tmp_path)])
    run.main()
    saved = json.loads((tmp_path / "results.json").read_text())
    assert {"transfer", "shared", "controlled"} <= set(saved)
    report.write(saved, tmp_path)
    for name in ("transfer", "shared-ouster-ls128", "controlled"):
        assert "| Method | Tuned on |" in (tmp_path / f"{name}.md").read_text()
    assert "delete every point" in (tmp_path / "ceiling.md").read_text()
