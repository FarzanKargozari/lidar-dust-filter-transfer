"""Rule-based filters. Each returns True for the points that it calls dust.

DROR: Charron et al., 2018. LIDROR: Afzalaghaeinaeini et al., 2022, doi.org/10.3390/s22114051.
Both are written from the published descriptions; they are not the authors' code.
"""
import numpy as np
from scipy.spatial import cKDTree


def neighbour_distances(points, counts):
    """Distance from each point to its k-th nearest other point, one column for each k in counts."""
    distance, _ = cKDTree(points).query(points, k=[k + 1 for k in counts], workers=-1)  # the first is the point itself
    return distance.astype(np.float32)


def search_radius(points, scale, min_radius):
    """A radius that grows with range, because the gap between beams does too."""
    return np.maximum(min_radius, scale * np.hypot(points[:, 0], points[:, 1]))


def dror(points, intensity, scale=0.0022, min_radius=0.044, min_points=5):
    """Points with fewer than min_points neighbours inside the search radius."""
    return neighbour_distances(points, [min_points])[:, 0] > search_radius(points, scale, min_radius)


def lidror(points, intensity, threshold=8.0, scale=0.0022, min_radius=0.044, min_points=5):
    """DROR, applied only to points with low intensity."""
    return (intensity <= threshold) & dror(points, intensity, scale, min_radius, min_points)


def low_intensity(points, intensity, threshold=8.0):
    """The simplest rule: every low-intensity point is dust."""
    return intensity <= threshold
