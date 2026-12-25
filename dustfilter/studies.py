"""Four studies of what happens to a dust filter when the sensor changes.

transfer    every sensor to every other one. Sensor and site change together.
shared      only sessions that two sensors recorded at the same time, so the site stays the same.
controlled  the same clouds with one property changed, so nothing else can differ.
ceiling     the best that a rule-based filter could do if it were tuned on the test data itself.
"""
from collections import defaultdict

import numpy as np

from .clouds import intensity_sample, match_intensity, measure
from .data import find_frames
from .features import IntensityScale
from .methods import BoostedTrees, Rule, all_methods, at_edge
from .metrics import bootstrap, count, scores
from .splits import session_folds, sessions, shared_sessions

GOALS = ("recall", "f1")


def load(root, sensors, log=print):
    """Read and measure all frames. Returns the clouds, the frames and an intensity sample of each sensor, and the session of each sequence."""
    frames = {s: find_frames(root, s) for s in sensors}
    where = sessions([f for group in frames.values() for f in group])
    clouds, samples = [], {}
    for sensor, group in frames.items():
        samples[sensor] = intensity_sample(f.load() for f in group)
        ranks = IntensityScale("rank", samples[sensor])
        clouds += [measure(f, where[f.sensor, f.sequence], *f.load(), ranks) for f in group]
        log(f"{sensor:7}{len(group):5} frames, {len({f.sequence for f in group}):3} sequences, "
            f"{len({where[f.sensor, f.sequence] for f in group}):3} sessions")
    return clouds, (frames, samples), where


class Tally:
    """Counts for each (method, goal, tuned on, tested on), kept by session and sequence."""

    def __init__(self):
        self.counts, self.settings = defaultdict(lambda: defaultdict(int)), []

    def add(self, method, goal, source, cloud, removed, tested=None):
        key = (method, goal, source, tested or cloud.sensor)
        self.counts[key][cloud.session, cloud.sequence] = (
            self.counts[key][cloud.session, cloud.sequence] + count(cloud.kind, removed))

    def by_session(self, key):
        total = defaultdict(int)
        for (session, _), value in self.counts[key].items():
            total[session] = total[session] + value
        return dict(total)

    def rows(self):
        return [dict(zip(("method", "goal", "tuned_on", "tested_on"), key), sessions=len(self.by_session(key)),
                     sequences=len(self.counts[key]), **bootstrap(self.by_session(key))) for key in self.counts]

    def difference(self, key, base):
        return bootstrap(self.by_session(key), self.by_session(base))


def fit_and_test(tally, method, source, train, tune, tests, seed, fold):
    method.fit(train, tune, seed)
    picked = {goal: method.pick(goal) for goal in GOALS}
    for goal, setting in picked.items():
        tally.settings.append({"method": method.name, "goal": goal, "tuned_on": source, "fold": fold, "seed": seed,
                               "setting": setting, "at_edge": at_edge(method, setting)})
    for cloud in tests:
        prepared = method.prepare(cloud)
        for goal, setting in picked.items():
            tally.add(method.name, goal, source, cloud, method.removed(cloud, prepared, setting))


def with_seeds(methods, seeds):
    return [(m, s) for m in range(len(methods())) for s in (seeds if isinstance(methods()[m], BoostedTrees) else seeds[:1])]


def tuning_and_training(groups):
    """The first group that has frames is for tuning and the others are for training. A sensor with few sessions can leave a group empty."""
    filled = [g for g in groups if g]
    if len(filled) < 2:
        raise ValueError("A sensor needs recordings in at least three folds")
    return filled[0], [c for g in filled[1:] for c in g]


def transfer(clouds, where, sensors, folds=4, seeds=(0,), methods=all_methods, log=print):
    """Cross-validation over sessions: every sequence is tested once, by models that never saw its session."""
    fold_of, tally = session_folds(where, folds), Tally()
    models = {}
    part = defaultdict(list)
    for c in clouds:
        part[c.sensor, fold_of[c.session]].append(c)
    for fold in range(folds):
        tests = [c for s in sensors for c in part[s, fold]]
        for source in sensors:
            tune, train = tuning_and_training([part[source, (fold + step) % folds] for step in range(1, folds)])
            for index, seed in with_seeds(methods, seeds):
                method = methods()[index]
                fit_and_test(tally, method, source, train, tune, tests, seed, fold)
                models[method.name, source, fold, seed] = method
            log(f"transfer: fold {fold + 1} of {folds}, tuned on {source}")
    return tally, models, fold_of


def shared(clouds, where, pair, seeds=(0,), methods=all_methods, log=print):
    """Leave one shared session out. Both models learn from the same other sessions, each from its own sensor."""
    both, tally = shared_sessions(where, pair), Tally()
    for fold, session in enumerate(both):
        tests = [c for c in clouds if c.sensor in pair and c.session == session]
        for source in pair:
            rest = [c for c in clouds if c.sensor == source and c.session in both and c.session != session]
            names = sorted({c.sequence for c in rest})
            order = np.random.default_rng(0).permutation(len(names))
            held = {names[i] for i in order[:max(1, round(0.25 * len(names)))]}
            train, tune = [c for c in rest if c.sequence not in held], [c for c in rest if c.sequence in held]
            for index, seed in with_seeds(methods, seeds):
                fit_and_test(tally, methods()[index], source, train, tune, tests, seed, fold)
        log(f"shared: {' and '.join(pair)}, {session} left out ({len(tests)} test frames)")
    return tally


def controlled(read, where, models, fold_of, sensors, seeds=(0,), names=("boosted trees", "boosted trees, no intensity", "LIDROR", "DROR"),
               log=print):
    """Test each sensor's own models on its own clouds, unchanged and with one property changed."""
    tally = Tally()
    frames, samples = read
    for sensor in sensors:
        changes = {"unchanged": lambda p, i, y, rng: (p, i, y)}
        for other in sensors:
            if other != sensor:
                scale = match_intensity(samples[sensor], samples[other])
                changes[f"intensity scale of {other}"] = lambda p, i, y, rng, scale=scale: (p, scale(i), y)
        def half(p, i, y, rng):
            keep = rng.random(len(p)) < 0.5
            return p[keep], i[keep], y[keep]
        changes["half of the points"] = half
        for number, frame in enumerate(frames[sensor]):
            p, i, y = frame.load()
            session = where[frame.sensor, frame.sequence]
            for change, apply in changes.items():
                cloud = measure(frame, session, *apply(p, i, y, np.random.default_rng(number)))
                for name in names:
                    for seed in seeds:
                        method = models.get((name, sensor, fold_of[session], seed))
                        if method:
                            tally.add(name, "recall", sensor, cloud, method(cloud, method.pick("recall")), tested=change)
        log(f"controlled: {sensor}")
    return tally


def ceiling(clouds, sensors, scales=(0.0001, 0.0002, 0.0005, 0.001, 0.0022, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2)):
    """Try every setting on all clouds of a sensor and keep the best F1. No tuning can beat this within the search."""
    rows = []
    for sensor in sensors:
        own = [c for c in clouds if c.sensor == sensor]
        for method in (Rule("DROR", neighbours=True), Rule("intensity threshold", intensity=True),
                       Rule("LIDROR", intensity=True, neighbours=True)):
            method.scales, method.percentiles = scales, tuple(range(1, 100, 3)) + (100,)
            setting = method.fit([], own).pick("f1")
            rows.append({"method": method.name, "tested_on": sensor, "setting": setting,
                         **{k: float(v) for k, v in scores(method.results[setting]).items()}})
        total = sum(method.results.values()) / len(method.results)
        dust, solid = total[1], sum(len(c.kind) for c in own) - total[1]
        rows.append({"method": "delete every point", "tested_on": sensor, "setting": None, "dust_recall": 1.0,
                     "dust_precision": dust / (dust + solid), "dust_f1": 2 * dust / (2 * dust + solid), "obstacle_loss": 1.0})
    return rows


def differences(tally, base):
    """Compare each row with the row that `base` names for it, on the same test clouds."""
    rows = []
    for key in tally.counts:
        other = base(key)
        if other != key and other in tally.counts:
            rows.append(dict(zip(("method", "goal", "tuned_on", "tested_on"), key), **tally.difference(key, other)))
    return rows


def own_sensor(key):
    return key[0], key[1], key[3], key[3]


def unchanged(key):
    return key[0], key[1], key[2], "unchanged"
