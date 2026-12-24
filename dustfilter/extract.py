"""Take an evenly spaced sample of frames out of the dataset archive, without unpacking all of it."""
import argparse
import re
import zipfile
from collections import defaultdict
from pathlib import Path, PurePosixPath

import numpy as np

from .data import SENSORS, sequence_of


def frame_number(path):
    numbers = re.findall(r"\d+", PurePosixPath(path).stem)
    return [int(n) for n in numbers]


def index(names):
    """Group the .bin files that have labels: {sensor: {sequence: [paths in time order]}}."""
    names = set(names)
    found = {s: defaultdict(list) for s in SENSORS}
    for name in names:
        path = PurePosixPath(name)
        sensor = next((p for p in path.parts[:-1] if p in SENSORS), None)
        if path.suffix == ".bin" and sensor and str(path.with_suffix(".label")) in names:
            found[sensor][sequence_of(path.stem)].append(name)
    return {s: {k: sorted(v, key=frame_number) for k, v in sorted(g.items())} for s, g in found.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive")
    parser.add_argument("out")
    parser.add_argument("--sensors", nargs="+", default=["ouster", "ls64"], choices=SENSORS)
    parser.add_argument("--per-sequence", type=int, default=6, help="Frames to take from each sequence")
    parser.add_argument("--list", action="store_true", help="Only show what the archive holds")
    args = parser.parse_args()
    with zipfile.ZipFile(args.archive) as archive:
        groups = index(archive.namelist())
        for sensor in SENSORS:
            sizes = [len(v) for v in groups[sensor].values()]
            print(f"{sensor}: {sum(sizes)} labelled frames in {len(sizes)} sequences, for example {list(groups[sensor])[:3]}")
        if args.list:
            return
        for sensor in args.sensors:
            folder = Path(args.out) / sensor
            folder.mkdir(parents=True, exist_ok=True)
            for paths in groups[sensor].values():
                for i in np.unique(np.linspace(0, len(paths) - 1, min(args.per_sequence, len(paths))).astype(int)):
                    source = PurePosixPath(paths[i])
                    for path in (source, source.with_suffix(".label")):
                        (folder / path.name).write_bytes(archive.read(str(path)))


if __name__ == "__main__":
    main()
