"""Point clouds with everything the filters need, measured once."""
from dataclasses import dataclass, field

import numpy as np

from .features import IntensityScale, point_features
from .filters import neighbour_distances
from .metrics import kinds

NEIGHBOURS = (3, 5, 8, 15, 30, 50)


@dataclass
class Cloud:
    """The scored points of one frame. Neighbours and features come from the full cloud."""
    sensor: str
    sequence: str
    session: str
    points: np.ndarray
    labels: np.ndarray
    kind: np.ndarray                               # see metrics.kinds
    distances: np.ndarray                          # one column for each of NEIGHBOURS
    intensity: dict = field(default_factory=dict)  # "raw" and "rank"
    features: dict = field(default_factory=dict)   # "raw" and "rank"


def measure(frame, session, points, intensity, labels, ranks=None, limit=10000, seed=0):
    """Build a Cloud, scoring at most `limit` randomly chosen points."""
    rows = np.arange(len(points))
    if len(points) > limit:
        rows = np.sort(np.random.default_rng(seed).choice(len(points), limit, replace=False))
    cloud = Cloud(frame.sensor, frame.sequence, session, points[rows], labels[rows],
                  kinds(points[rows], labels[rows]), neighbour_distances(points, NEIGHBOURS)[rows])
    for name, scale in (("raw", IntensityScale("raw")), ("rank", ranks)):
        if scale is not None:
            values = scale(intensity)
            cloud.intensity[name] = values[rows]
            cloud.features[name] = point_features(points, values)[rows].astype(np.float32)
    return cloud


def intensity_sample(loaded, per_frame=2000, seed=0):
    rng = np.random.default_rng(seed)
    return np.concatenate([rng.choice(i, min(per_frame, len(i)), replace=False) for _, i, _ in loaded])


def match_intensity(own, other):
    """A function that gives one sensor's intensity the distribution of another's, keeping the order."""
    share = np.linspace(0, 100, 1001)
    ranks, target = IntensityScale("rank", own), np.percentile(other, share)
    return lambda values: np.interp(ranks(values), share, target)
