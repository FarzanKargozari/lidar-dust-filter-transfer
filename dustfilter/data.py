"""Read LiDARDustX frames and split them by sequence."""
import hashlib
import re
from collections import defaultdict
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

    def load(self):
        """Return points (N, 3), intensity (N,) and labels (N,)."""
        cloud = np.fromfile(self.path, dtype=np.float32)
        labels = np.fromfile(self.path.with_suffix(".label"), dtype=np.uint8)
        if cloud.size != 4 * labels.size:
            raise ValueError(f"{self.path}: {cloud.size / 4:g} points but {labels.size} labels")
        cloud = cloud.reshape(-1, 4)
        keep = np.isfinite(cloud).all(axis=1) & ~np.isin(labels, IGNORED)
        return cloud[keep, :3].astype(np.float64), cloud[keep, 3].astype(np.float64), labels[keep]


def sequence_of(stem):
    """The sequence name is the file name without its last number (the frame)."""
    return re.sub(r"[_-]?\d+$", "", stem) or stem


def find_frames(root, sensor):
    folder = Path(root) / sensor
    if not folder.is_dir():
        raise FileNotFoundError(f"No folder for sensor {sensor!r} in {root}")
    return [Frame(sensor, sequence_of(p.stem), p) for p in sorted(folder.rglob("*.bin")) if p.with_suffix(".label").exists()]


def split_of(sequence, seed=0):
    """Give a sequence the same split for every sensor, so that no scene is in two splits."""
    value = int(hashlib.sha256(f"{seed}:{sequence}".encode()).hexdigest(), 16) % 100
    return "train" if value < 50 else "tune" if value < 70 else "test"


def select(frames, split, limit, seed=0):
    """Return up to `limit` frames of a split, spread evenly over its sequences and over time."""
    groups = defaultdict(list)
    for frame in frames:
        if split_of(frame.sequence, seed) == split:
            groups[frame.sequence].append(frame)
    if not groups:
        return []
    share = max(1, limit // len(groups))
    chosen = []
    for name in sorted(groups):
        group = groups[name]
        chosen += [group[i] for i in np.unique(np.linspace(0, len(group) - 1, min(share, len(group))).astype(int))]
    return chosen[:limit]
