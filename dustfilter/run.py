"""Run the studies and write the results: python -m dustfilter.run DATA --out results"""
import argparse
import json
import platform
from pathlib import Path

from . import report, studies
from .data import SENSORS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", help="Folder that holds one folder per sensor")
    parser.add_argument("--sensors", nargs="+", default=list(SENSORS), choices=SENSORS)
    parser.add_argument("--pairs", nargs="+", default=["ouster,m1", "ouster,ly150", "m1,ly150"], help="Sensors that recorded together")
    parser.add_argument("--folds", type=int, default=4)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    parser.add_argument("--out", default="results")
    args = parser.parse_args()

    def log(text):
        print(text, flush=True)

    clouds, read, where = studies.load(args.root, args.sensors, log)
    moved, models, fold_of = studies.transfer(clouds, where, args.sensors, args.folds, args.seeds, log=log)
    same = {pair: studies.shared(clouds, where, pair.split(","), args.seeds, log=log) for pair in args.pairs}
    changed = studies.controlled(read, where, models, fold_of, args.sensors, args.seeds[:1], log=log)
    result = {
        "config": {**vars(args), "machine": platform.platform(),
                   "sessions": {" ".join(k): v for k, v in where.items()}, "folds_of_sessions": fold_of},
        "transfer": {"scores": moved.rows(), "change": studies.differences(moved, studies.own_sensor), "settings": moved.settings},
        "shared": {pair: {"scores": t.rows(), "change": studies.differences(t, studies.own_sensor), "settings": t.settings,
                          "by_session": report.by_session(t)} for pair, t in same.items()},
        "controlled": {"scores": changed.rows(), "change": studies.differences(changed, studies.unchanged)},
        "ceiling": studies.ceiling(clouds, args.sensors),
    }
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "results.json").write_text(json.dumps(result, indent=1, default=float))
    report.write(result, out)


if __name__ == "__main__":
    main()
