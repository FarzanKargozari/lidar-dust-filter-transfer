"""Scores from counts, with confidence intervals that resample whole sequences."""
import numpy as np

from .data import DUST, OBSTACLES

COUNTS = ("dust_removed", "dust", "solid_removed", "near_obstacle_removed", "near_obstacle")


def count(points, labels, removed, near=20.0):
    dust = labels == DUST
    obstacle = np.isin(labels, OBSTACLES) & (np.linalg.norm(points, axis=1) <= near)
    return np.array([(removed & dust).sum(), dust.sum(), (removed & ~dust).sum(),
                     (removed & obstacle).sum(), obstacle.sum()], dtype=float)


def scores(counts):
    """counts has COUNTS on its last axis."""
    hit, dust, wrong, lost, obstacle = np.moveaxis(np.asarray(counts, dtype=float), -1, 0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return {"dust_recall": hit / dust, "dust_precision": hit / (hit + wrong),
                "dust_f1": 2 * hit / (dust + hit + wrong), "obstacle_loss": lost / obstacle}


def bootstrap(per_sequence, other=None, draws=2000, seed=0):
    """Score, or paired difference from `other`, with a 95% interval over sequences."""
    names = sorted(per_sequence)
    table = np.stack([per_sequence[n] for n in names])
    picks = np.random.default_rng(seed).integers(0, len(names), (draws, len(names)))
    value, sampled = scores(table.sum(axis=0)), scores(table[picks].sum(axis=1))
    if other is not None:
        second = np.stack([other[n] for n in names])
        base, base_sampled = scores(second.sum(axis=0)), scores(second[picks].sum(axis=1))
        value = {k: value[k] - base[k] for k in value}
        sampled = {k: sampled[k] - base_sampled[k] for k in sampled}
    result = {}
    for key in value:
        usable = sampled[key][np.isfinite(sampled[key])]
        interval = np.percentile(usable, [2.5, 97.5]).tolist() if len(usable) else [None, None]
        result[key] = {"value": float(value[key]) if np.isfinite(value[key]) else None, "interval_95": interval}
    return result
