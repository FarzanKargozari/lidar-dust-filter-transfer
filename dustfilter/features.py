"""Intensity scaling and per-point features."""
import numpy as np

INTENSITY_COLUMNS = (2, 3, 4)


class IntensityScale:
    """Turn raw intensity into raw values, ranks within the sensor, or a constant.

    Ranks are fitted on unlabelled clouds of the same sensor, so using them on a new sensor needs
    recordings from it but no labels.
    """

    def __init__(self, mode, sample=None):
        if mode not in ("raw", "rank", "none"):
            raise ValueError(f"Unknown intensity mode: {mode}")
        self.mode = mode
        self.reference = np.sort(np.asarray(sample)) if mode == "rank" else None

    def __call__(self, intensity):
        if self.mode == "raw":
            return intensity
        if self.mode == "none":
            return np.zeros_like(intensity)
        # Middle rank, so that many equal values share one fair position
        low = np.searchsorted(self.reference, intensity, side="left")
        high = np.searchsorted(self.reference, intensity, side="right")
        return 100.0 * (low + high) / (2 * len(self.reference))


def point_features(points, intensity, voxel=0.4):
    """Range, height, own intensity, voxel mean and spread of intensity, density, and voxel shape."""
    cells = np.floor(points / voxel).astype(np.int64)
    cells -= cells.min(axis=0)
    size = cells.max(axis=0) + 1
    _, inverse, count = np.unique(cells[:, 0] * size[1] * size[2] + cells[:, 1] * size[2] + cells[:, 2],
                                  return_inverse=True, return_counts=True)

    def mean(values):
        return np.bincount(inverse, values) / count

    centre = np.stack([mean(points[:, i]) for i in range(3)], axis=1)
    offset = points - centre[inverse]
    covariance = np.empty((len(count), 3, 3))
    for i in range(3):
        for j in range(3):
            covariance[:, i, j] = mean(offset[:, i] * offset[:, j])
    values = np.clip(np.linalg.eigvalsh(covariance), 0, None)  # smallest first
    largest = np.maximum(values[:, 2], 1e-12)
    level = mean(intensity)
    spread = np.sqrt(np.clip(mean((intensity - level[inverse]) ** 2), 0, None))
    distance = np.linalg.norm(points, axis=1)
    return np.column_stack([
        distance, points[:, 2], intensity, level[inverse], spread[inverse],
        np.log(count[inverse] * np.maximum(distance, 1) ** 2),  # density, corrected for range
        np.sqrt(values[:, 0])[inverse],                          # roughness
        ((values[:, 1] - values[:, 0]) / largest)[inverse],      # planarity
        (values[:, 0] / np.maximum(values.sum(axis=1), 1e-12))[inverse],  # curvature
    ])
