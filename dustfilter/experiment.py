"""Tune every method on each sensor, then test it on both sensors."""
import argparse
import json
import platform
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

from .data import SENSORS, find_frames, select
from .features import IntensityScale
from .methods import all_methods
from .metrics import bootstrap, count


def intensity_sample(clouds, seed, per_frame=2000):
    rng = np.random.default_rng(seed)
    return np.concatenate([rng.choice(i, min(per_frame, len(i)), replace=False) for _, i, _ in clouds])


def rescale(clouds, scale):
    return [(p, scale(i), y) for p, i, y in clouds]


def run(root, sensors, limits, target=0.9, seeds=(0,), split_seed=0, log=print):
    clouds, sequences = {}, {}
    for sensor in sensors:
        frames = find_frames(root, sensor)
        for split, limit in limits.items():
            chosen = select(frames, split, limit, split_seed)
            if not chosen:
                raise ValueError(f"No {split} sequences for {sensor}")
            clouds[sensor, split] = [f.load() for f in chosen]
            sequences[sensor, split] = [f.sequence for f in chosen]
            log(f"{sensor:7} {split:5} {len(chosen):5} frames from {len(set(sequences[sensor, split]))} sequences")

    counts, settings, times = {}, {}, defaultdict(list)
    for mode in ("raw", "rank"):
        scale = {s: IntensityScale(mode, intensity_sample(clouds[s, "train"], 0) if mode == "rank" else None)
                 for s in sensors}
        data = {key: rescale(value, scale[key[0]]) for key, value in clouds.items()}
        for source in sensors:
            for blank in all_methods():
                if mode == "rank" and (not blank.uses_intensity or blank.name.startswith("LIDROR, published")):
                    continue  # the scaling changes nothing, or the published threshold has no meaning
                learned = blank.name.startswith("boosted")
                for seed in seeds if learned else seeds[:1]:
                    method = [m for m in all_methods() if m.name == blank.name][0]
                    method.fit(data[source, "train"], data[source, "tune"], target, seed)
                    name = f"{method.name} [{mode}]" if method.uses_intensity else method.name
                    settings[f"{name} | {source} | {seed}"] = getattr(method, "settings", None) or getattr(method, "threshold", None)
                    for test in sensors:
                        total = counts.setdefault((name, source, test), defaultdict(lambda: 0))
                        for sequence, (points, intensity, labels) in zip(sequences[test, "test"], data[test, "test"]):
                            start = time.perf_counter()
                            removed = method(points, intensity)
                            times[name].append(time.perf_counter() - start)
                            total[sequence] = total[sequence] + count(points, labels, removed)
                log(f"done: {blank.name} [{mode}] tuned on {source}")

    results, transfer = [], []
    for (name, source, test), total in counts.items():
        results.append({"method": name, "tuned_on": source, "tested_on": test, "sequences": len(total), **bootstrap(total)})
        if source != test:
            transfer.append({"method": name, "tested_on": test, "tuned_on": source, "minus_tuned_on": test,
                             **bootstrap(total, counts[name, test, test])})
    speed = {n: {"median_ms": 1000 * float(np.median(t)), "p95_ms": 1000 * float(np.percentile(t, 95))} for n, t in times.items()}
    return {"config": {"sensors": list(sensors), "frames": limits, "target_dust_recall": target, "seeds": list(seeds),
                       "split_seed": split_seed, "machine": platform.platform()},
            "results": results, "transfer": transfer, "speed": speed, "settings": settings}


def markdown(report):
    def cell(x):
        if x["value"] is None:
            return "n/a"
        low, high = x["interval_95"]
        return f"{x['value']:.3f} ({low:.3f} to {high:.3f})"

    lines = ["| Method | Tuned on | Tested on | Dust recall | Dust F1 | Obstacle points lost |", "|---|---|---|---|---|---|"]
    for r in sorted(report["results"], key=lambda r: (r["tested_on"], r["method"], r["tuned_on"])):
        lines.append(f"| {r['method']} | {r['tuned_on']} | {r['tested_on']} | {cell(r['dust_recall'])} | "
                     f"{cell(r['dust_f1'])} | {cell(r['obstacle_loss'])} |")
    lines += ["", "Change when a method is tuned on the other sensor:", "",
              "| Method | Tested on | Tuned on | Dust F1 | Obstacle points lost |", "|---|---|---|---|---|"]
    for r in sorted(report["transfer"], key=lambda r: (r["tested_on"], r["method"])):
        lines.append(f"| {r['method']} | {r['tested_on']} | {r['tuned_on']} | {cell(r['dust_f1'])} | {cell(r['obstacle_loss'])} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", help="Folder that holds one folder per sensor")
    parser.add_argument("--sensors", nargs=2, default=["ouster", "ls128"], metavar=("A", "B"), help=f"Two of {SENSORS}")
    parser.add_argument("--train", type=int, default=150)
    parser.add_argument("--tune", type=int, default=60)
    parser.add_argument("--test", type=int, default=150)
    parser.add_argument("--target-recall", type=float, default=0.9)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    parser.add_argument("--out", default="results")
    args = parser.parse_args()
    report = run(args.root, args.sensors, {"train": args.train, "tune": args.tune, "test": args.test},
                 args.target_recall, args.seeds)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.json").write_text(json.dumps(report, indent=2, default=float))
    (out / "report.md").write_text(markdown(report))
    print("\n" + markdown(report))


if __name__ == "__main__":
    main()
