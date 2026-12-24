"""A made-up dataset for testing the code. Its numbers say nothing about real sensors."""
import numpy as np
import pytest

START = 1_700_000_000


def write_frame(path, rng, gain):
    ground = np.column_stack([rng.uniform(-25, 25, (3000, 2)), rng.normal(0, 0.02, 3000)])
    truck = np.column_stack([rng.uniform(6, 6.3, 600), rng.uniform(-2, 2, 600), rng.uniform(0, 3, 600)])
    dust = np.column_stack([rng.normal(-6, 2, 500), rng.normal(5, 2, 500), rng.uniform(0.3, 4, 500)])
    points = np.vstack([ground, truck, dust])
    intensity = gain * np.concatenate([rng.uniform(15, 60, 3000), rng.uniform(20, 90, 600), rng.uniform(0, 8, 500)])
    labels = np.repeat([1, 13, 9], [3000, 600, 500]).astype(np.uint8)
    np.column_stack([points, intensity]).astype(np.float32).tofile(path)
    labels.tofile(path.with_suffix(".label"))


@pytest.fixture(scope="session")
def dataset(tmp_path_factory):
    """Two sensors that recorded the same 4 sessions, an hour apart, with 2 sequences in each."""
    root, rng = tmp_path_factory.mktemp("made_up"), np.random.default_rng(0)
    for number, (sensor, gain) in enumerate({"ouster": 1.0, "ls128": 4.0}.items()):
        (root / sensor).mkdir()
        for sequence in range(8):
            for frame in range(2):
                time = START + 3600 * (sequence // 2) + 40 * (sequence % 2) + 10 * frame
                name = f"sequence_{100 * number + sequence:04d}_{sensor}_{frame:04d}_{time}_0000001.bin"
                write_frame(root / sensor / name, rng, gain)
    return root
