"""Read LiDARDustX frames and split them by sequence."""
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


def find_frames(root, sensor):
    folder = Path(root) / sensor
    if not folder.is_dir():
        raise FileNotFoundError(f"No folder for sensor {sensor!r} in {root}")
    return [Frame(sensor, sequence_of(p.stem), p) for p in sorted(folder.rglob("*.bin")) if p.with_suffix(".label").exists()]


def split_sequences(names, seed=0):
    """Give whole sequences to train (50%), tune (20%) or test (30%)."""
    names = sorted(set(names))
    order = np.random.default_rng(seed).permutation(len(names))
    train, tune = round(0.5 * len(names)), round(0.7 * len(names))
    return {names[j]: "train" if i < train else "tune" if i < tune else "test" for i, j in enumerate(order)}


def select(frames, split, limit, seed=0):
    """Return up to `limit` frames of a split, spread evenly over its sequences and over time."""
    groups, splits = defaultdict(list), split_sequences((f.sequence for f in frames), seed)
    for frame in frames:
        if splits[frame.sequence] == split:
            groups[frame.sequence].append(frame)
    if not groups:
        return []
    share = max(1, limit // len(groups))
    chosen = []
    for name in sorted(groups):
        group = groups[name]
        chosen += [group[i] for i in np.unique(np.linspace(0, len(group) - 1, min(share, len(group))).astype(int))]
    return chosen[:limit]
