"""Rule-based filters. Each returns True for the points that it calls dust.

DROR: Charron et al., 2018. LIDROR: Afzalaghaeinaeini et al., 2022, doi.org/10.3390/s22114051.
Both are written from the published descriptions; they are not the authors' code.
"""
import numpy as np
from scipy.spatial import cKDTree


def neighbour_distance(points, query, k):
    """Distance from each query point to its k-th nearest other point."""
    distance, _ = cKDTree(points).query(query, k=[k + 1], workers=-1)  # the nearest is the point itself
    return distance[:, 0]


def search_radius(points, scale, min_radius):
    return np.maximum(min_radius, scale * np.hypot(points[:, 0], points[:, 1]))


def few_neighbours(points, candidates, scale, min_radius, min_points):
    """True for candidates with fewer than min_points neighbours inside a radius that grows with range."""
    dust = np.zeros(len(points), dtype=bool)
    if candidates.any():
        query = points[candidates]
        dust[candidates] = neighbour_distance(points, query, min_points) > search_radius(query, scale, min_radius)
    return dust


def dror(points, intensity, scale=0.0022, min_radius=0.044, min_points=5):
    return few_neighbours(points, np.ones(len(points), dtype=bool), scale, min_radius, min_points)


def lidror(points, intensity, threshold=8.0, scale=0.0022, min_radius=0.044, min_points=5):
    """Only points with low intensity can be dust."""
    return few_neighbours(points, intensity <= threshold, scale, min_radius, min_points)


def low_intensity(points, intensity, threshold=8.0):
    """The simplest rule: every low-intensity point is dust."""
    return intensity <= threshold
