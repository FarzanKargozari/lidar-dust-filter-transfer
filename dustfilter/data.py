"""Read LiDARDustX frames, and find out where and when each one was recorded."""
import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np

SENSORS = ("ls128", "ls64", "ly150", "ly300", "m1", "ouster")
DUST = 9
# Things that a machine must not hit: barriers, vehicles, people, animals
OBSTACLES = (7, 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 24)
# Ignore, noise, rainwater, unknown: neither clearly dust nor clearly solid
IGNORED = (0, 10, 11, 25)


@dataclass(frozen=True)
class Frame:
    sensor: str
    sequence: str
    path: Path
    time: int | None = None  # seconds since 1970, or None when the clock was not set

    def load(self):
        """Return points (N, 3), intensity (N,) and labels (N,)."""
        cloud = np.fromfile(self.path, dtype=np.float32)
        labels = np.fromfile(self.path.with_suffix(".label"), dtype=np.uint8)
        if cloud.size != 4 * labels.size:
            raise ValueError(f"{self.path}: {cloud.size / 4:g} points but {labels.size} labels")
        cloud = cloud.reshape(-1, 4)
        # Missing returns are stored at the origin, with labels. In the Ouster files that is most points.
        real = np.isfinite(cloud).all(axis=1) & (np.abs(cloud[:, :3]).sum(axis=1) > 1e-3)
        keep = real & ~np.isin(labels, IGNORED)
        return cloud[keep, :3], cloud[keep, 3], labels[keep]


def sequence_of(stem):
    """The recording that a frame belongs to, named the same way for every sensor.

    LiDARDustX names look like sequence_0111_ls64_0001_1712989108_5012841. For other names, the
    last number is taken to be the frame.
    """
    known = re.match(r"(sequence_\d+)_", stem)
    return known.group(1) if known else re.sub(r"[_-]?\d+$", "", stem) or stem


def time_of(stem):
    """Recording time in seconds. A few recordings have a clock that was never set, so theirs is unknown."""
    known = re.match(r"sequence_\d+_[a-z0-9]+_\d+_(\d+)_\d+$", stem)
    return int(known.group(1)) if known and int(known.group(1)) > 1_000_000_000 else None


def find_frames(root, sensor):
    folder = Path(root) / sensor
    if not folder.is_dir():
        raise FileNotFoundError(f"No folder for sensor {sensor!r} in {root}")
    return [Frame(sensor, sequence_of(p.stem), p, time_of(p.stem)) for p in sorted(folder.rglob("*.bin")) if p.with_suffix(".label").exists()]
