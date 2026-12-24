"""Splits that keep each recording session whole.

Many sequences follow each other within seconds at the same site. Splitting by sequence would put
almost the same scene in training and in test, so the unit here is the session.
"""
from collections import defaultdict

import numpy as np

UNKNOWN = "no clock"


def sessions(frames, gap=900):
    """Map (sensor, sequence) to a session: recordings with less than `gap` seconds between them.

    Sessions are shared by all sensors. Recordings without a clock are kept together as one session.
    """
    times = defaultdict(list)
    for f in frames:
        times[f.sensor, f.sequence].append(f.time)
    found = {key: UNKNOWN for key, t in times.items() if None in t}
    spans = sorted((min(t), max(t), key) for key, t in times.items() if None not in t)
    number, end = 0, None
    for start, stop, key in spans:
        if end is None or start - end > gap:
            number, end = number + 1, stop
        found[key], end = f"session {number:02d}", max(end, stop)
    return found


def session_folds(found, folds=4):
    """Give every session to one fold, so that each sensor's sequences are spread as evenly as possible."""
    sensors = sorted({sensor for sensor, _ in found})
    size = defaultdict(lambda: np.zeros(len(sensors)))
    for (sensor, _), session in found.items():
        size[session][sensors.index(sensor)] += 1
    total = sum(size.values())
    load, chosen = np.zeros((folds, len(sensors))), {}
    for session in sorted(size, key=lambda s: (-(size[s] / total).sum(), s)):
        cost = [(((load[f] + size[session]) / total) ** 2 - (load[f] / total) ** 2).sum() for f in range(folds)]
        chosen[session] = int(np.argmin(cost))
        load[chosen[session]] += size[session]
    return chosen


def shared_sessions(found, sensors):
    """Sessions in which all the given sensors were recording."""
    present = defaultdict(set)
    for (sensor, _), session in found.items():
        present[session].add(sensor)
    return sorted(s for s, who in present.items() if set(sensors) <= who and s != UNKNOWN)
