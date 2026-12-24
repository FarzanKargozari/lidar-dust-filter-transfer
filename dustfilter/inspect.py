"""Check a downloaded dataset before using it: files, sequences, labels and intensity."""
import argparse
from collections import Counter

import numpy as np

from .data import DUST, SENSORS, find_frames


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--frames", type=int, default=50, help="Frames to read per sensor")
    args = parser.parse_args()
    for sensor in SENSORS:
        try:
            frames = find_frames(args.root, sensor)
        except FileNotFoundError as error:
            print(error)
            continue
        if not frames:
            print(f"{sensor}: no .bin files with a .label file")
            continue
        labels, dust, solid, points = Counter(), [], [], []
        for i in np.unique(np.linspace(0, len(frames) - 1, args.frames).astype(int)):
            p, intensity, y = frames[i].load()
            labels.update(y.tolist())
            points.append(len(p))
            dust.append(intensity[y == DUST])
            solid.append(intensity[y != DUST])
        sequences = Counter(f.sequence for f in frames)
        print(f"\n{sensor}: {len(frames)} frames, {len(sequences)} sequences, for example {list(sequences)[:3]}")
        print(f"  points per frame: median {np.median(points):.0f}")
        print(f"  share of dust points: {labels[DUST] / max(1, sum(labels.values())):.1%}")
        for name, values in (("dust", np.concatenate(dust)), ("other", np.concatenate(solid))):
            if len(values):
                print(f"  intensity of {name}: 5%, 50%, 95% = {np.percentile(values, [5, 50, 95]).round(2).tolist()}")
        print(f"  labels: {dict(labels.most_common())}")


if __name__ == "__main__":
    main()
