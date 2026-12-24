"""Methods that are tuned on one sensor and then used, unchanged, on another."""
from itertools import product

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

from .data import DUST
from .features import INTENSITY_COLUMNS, point_features
from .filters import dror, low_intensity, lidror, neighbour_distance, search_radius
from .metrics import count, scores

SCALES = (0.0022, 0.005, 0.01, 0.02)
MIN_POINTS = (3, 5, 8)


def choose(results, target):
    """Pick the setting that reaches the target dust recall with the least obstacle loss.

    If none reaches it, pick the one with the highest recall.
    """
    def key(item):
        s = scores(item[1])
        recall, loss, precision = (np.nan_to_num(s[k], nan=n) for k, n in
                                   (("dust_recall", 0), ("obstacle_loss", 1), ("dust_precision", 0)))
        return (0, loss, -precision) if recall >= target else (1, -recall, loss)
    return min(results.items(), key=key)[0]


class NoFilter:
    name, uses_intensity = "no filter", False

    def fit(self, train, tune, target, seed):
        return self

    def __call__(self, points, intensity):
        return np.zeros(len(points), dtype=bool)


class PublishedLidror(NoFilter):
    """LIDROR with its published settings, which were chosen for a Velodyne VLP-16."""
    name, uses_intensity = "LIDROR, published settings", True

    def __call__(self, points, intensity):
        return lidror(points, intensity)


class Tuned:
    """A rule-based filter whose settings are chosen on the tuning sequences."""

    def __init__(self, name):
        self.name, self.uses_intensity = f"{name}, tuned", name != "DROR"
        self.kind, self.settings = name, None

    def grid(self, tune):
        if self.kind == "DROR":
            return [dict(scale=s, min_points=m) for s, m in product(SCALES, MIN_POINTS)]
        values = np.concatenate([i for _, i, _ in tune])
        thresholds = np.unique(np.percentile(values, (2, 5, 10, 20, 35, 50, 70, 90)))
        if self.kind == "Intensity":
            return [dict(threshold=float(t)) for t in thresholds]
        return [dict(threshold=float(t), scale=s, min_points=m) for t, s, m in product(thresholds, SCALES, MIN_POINTS)]

    def apply(self, points, intensity, settings):
        return {"DROR": dror, "LIDROR": lidror, "Intensity": low_intensity}[self.kind](points, intensity, **settings)

    def fit(self, train, tune, target, seed):
        results, options = {}, self.grid(tune)
        for i in range(len(options)):
            results[i] = 0
        for points, intensity, labels in tune:
            # The distances do not depend on the settings, so they are measured once per cloud
            distance = {} if self.kind == "Intensity" else {m: neighbour_distance(points, points, m) for m in MIN_POINTS}
            for i, option in enumerate(options):
                if self.kind == "Intensity":
                    removed = low_intensity(points, intensity, **option)
                else:
                    removed = distance[option["min_points"]] > search_radius(points, option["scale"], 0.044)
                    if self.kind == "LIDROR":
                        removed = removed & (intensity <= option["threshold"])
                results[i] = results[i] + count(points, labels, removed)
        self.settings = options[choose(results, target)]
        return self

    def __call__(self, points, intensity):
        return self.apply(points, intensity, self.settings)


class BoostedTrees:
    name, uses_intensity = "boosted trees", True

    def __init__(self, per_frame=4000):
        self.per_frame, self.model, self.threshold = per_frame, None, None

    def features(self, points, intensity):
        x = point_features(points, intensity)
        if not self.uses_intensity:
            x = np.delete(x, INTENSITY_COLUMNS, axis=1)
        return x

    def fit(self, train, tune, target, seed):
        rng = np.random.default_rng(seed)
        xs, ys = [], []
        for points, intensity, labels in train:
            rows = rng.choice(len(points), min(self.per_frame, len(points)), replace=False)
            xs.append(self.features(points, intensity)[rows])
            ys.append(labels[rows] == DUST)
        self.model = HistGradientBoostingClassifier(max_iter=200, class_weight="balanced", random_state=seed)
        self.model.fit(np.concatenate(xs), np.concatenate(ys))
        thresholds = np.linspace(0.02, 0.98, 49)
        results = {t: 0 for t in thresholds}
        for points, intensity, labels in tune:
            p = self.probability(points, intensity)
            for t in thresholds:
                results[t] = results[t] + count(points, labels, p >= t)
        self.threshold = choose(results, target)
        return self

    def probability(self, points, intensity):
        return self.model.predict_proba(self.features(points, intensity))[:, 1]

    def __call__(self, points, intensity):
        return self.probability(points, intensity) >= self.threshold


class BoostedTreesNoIntensity(BoostedTrees):
    name, uses_intensity = "boosted trees, no intensity", False


def all_methods():
    return [NoFilter(), PublishedLidror(), Tuned("Intensity"), Tuned("DROR"), Tuned("LIDROR"),
            BoostedTrees(), BoostedTreesNoIntensity()]
