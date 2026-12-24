"""The compared methods. Each is tuned on one sensor and then used, unchanged, on others."""
from itertools import product

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

from .clouds import NEIGHBOURS
from .data import DUST
from .features import INTENSITY_COLUMNS
from .filters import low_intensity, search_radius
from .metrics import count, scores

# The published LIDROR uses 0.0022, with a smallest radius equal to the radius at 20 m
SCALES = (0.0002, 0.0005, 0.001, 0.0022, 0.005, 0.01, 0.02, 0.05)
FLOOR = 20.0
PERCENTILES = (2, 5, 10, 20, 35, 50, 70, 90)


def choose(results, goal, target=0.9):
    """Pick a setting from {setting: counts}.

    goal "recall": the least obstacle loss among those that remove the target share of dust, or the
    highest recall if none does. goal "f1": the best dust F1.
    """
    def key(item):
        s = scores(item[1])
        recall, loss, precision, f1 = (np.nan_to_num(s[k], nan=n) for k, n in (
            ("dust_recall", 0), ("obstacle_loss", 1), ("dust_precision", 0), ("dust_f1", 0)))
        if goal == "f1":
            return (-f1, loss)
        return (0, loss, -precision) if recall >= target else (1, -recall, loss)
    return min(results.items(), key=key)[0]


class Method:
    """fit() learns from training clouds and keeps the counts for every setting; pick() chooses one."""

    def __init__(self, name, mode="raw"):
        self.name, self.mode, self.results, self.setting = name, mode, {}, None

    def options(self, tune):
        return [None]

    def learn(self, train, seed):
        pass

    def prepare(self, cloud):
        """The part of the work that does not depend on the setting."""

    def removed(self, cloud, prepared, setting):
        return np.zeros(len(cloud.labels), dtype=bool)

    def fit(self, train, tune, seed=0):
        self.learn(train, seed)
        options = self.options(tune)
        self.results = {o: 0 for o in options}
        for cloud in tune:
            prepared = self.prepare(cloud)
            for o in options:
                self.results[o] = self.results[o] + count(cloud.kind, self.removed(cloud, prepared, o))
        return self

    def pick(self, goal):
        self.setting = choose(self.results, goal)
        return self.setting

    def __call__(self, cloud, setting=None):
        return self.removed(cloud, self.prepare(cloud), self.setting if setting is None else setting)


class Rule(Method):
    """An intensity threshold, DROR, or both together (LIDROR). A setting is (threshold, scale, k)."""

    def __init__(self, name, mode="raw", intensity=False, neighbours=False, fixed=None):
        super().__init__(name, mode)
        self.intensity, self.neighbours, self.fixed = intensity, neighbours, fixed
        self.scales, self.percentiles = SCALES, PERCENTILES

    def options(self, tune):
        if self.fixed:
            return [self.fixed]
        thresholds = [None]
        if self.intensity:
            values = np.concatenate([c.intensity[self.mode] for c in tune])
            thresholds = np.unique(np.percentile(values, self.percentiles)).tolist()
        return list(product(thresholds, self.scales, NEIGHBOURS)) if self.neighbours else [(t, None, None) for t in thresholds]

    def prepare(self, cloud):
        # Distance over radius for a scale of 1, so that a point is alone when this is above the scale
        return cloud.distances / search_radius(cloud.points, 1.0, FLOOR)[:, None] if self.neighbours else None

    def removed(self, cloud, prepared, setting):
        threshold, scale, k = setting
        dust = np.ones(len(cloud.labels), dtype=bool)
        if self.intensity:
            dust &= low_intensity(cloud.points, cloud.intensity[self.mode], threshold)
        if self.neighbours:
            dust &= prepared[:, NEIGHBOURS.index(k)] > scale
        return dust


class BoostedTrees(Method):
    """Gradient-boosted trees on voxel features. The setting is the probability above which a point is dust."""

    def __init__(self, name, mode="raw", intensity=True, per_frame=4000):
        super().__init__(name, mode)
        self.intensity, self.per_frame, self.model = intensity, per_frame, None

    def inputs(self, cloud):
        x = cloud.features[self.mode]
        return x if self.intensity else np.delete(x, INTENSITY_COLUMNS, axis=1)

    def learn(self, train, seed):
        rng, xs, ys = np.random.default_rng(seed), [], []
        for cloud in train:
            rows = rng.choice(len(cloud.labels), min(self.per_frame, len(cloud.labels)), replace=False)
            xs.append(self.inputs(cloud)[rows])
            ys.append(cloud.labels[rows] == DUST)
        self.model = HistGradientBoostingClassifier(max_iter=100, early_stopping=False, class_weight="balanced", random_state=seed)
        self.model.fit(np.concatenate(xs), np.concatenate(ys))

    def options(self, tune):
        return (1 / (1 + np.exp(-np.linspace(-9, 9, 73)))).tolist()  # fine steps close to 0 and to 1

    def prepare(self, cloud):
        return self.model.predict_proba(self.inputs(cloud))[:, 1]

    def removed(self, cloud, prepared, setting):
        return prepared >= setting


def all_methods():
    return [
        Method("no filter"),
        Rule("LIDROR, published settings", intensity=True, neighbours=True, fixed=(8.0, 0.0022, 5)),
        Rule("DROR", neighbours=True),
        Rule("intensity threshold", intensity=True),
        Rule("intensity threshold, ranks", "rank", intensity=True),
        Rule("LIDROR", intensity=True, neighbours=True),
        Rule("LIDROR, ranks", "rank", intensity=True, neighbours=True),
        BoostedTrees("boosted trees"),
        BoostedTrees("boosted trees, ranks", "rank"),
        BoostedTrees("boosted trees, no intensity", intensity=False),
    ]


def at_edge(method, setting):
    """True if a neighbour filter's setting is on the border of the search, where a better one could lie outside."""
    if not isinstance(method, Rule) or not method.neighbours or method.fixed:
        return False
    return setting[1] in (SCALES[0], SCALES[-1]) or setting[2] in (NEIGHBOURS[0], NEIGHBOURS[-1])
