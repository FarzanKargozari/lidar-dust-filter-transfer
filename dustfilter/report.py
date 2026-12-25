"""Turn results.json into tables and figures: python -m dustfilter.report results"""
import json
import sys
from pathlib import Path

from .metrics import scores


def by_session(tally):
    rows = []
    for key in tally.counts:
        for session, counts in sorted(tally.by_session(key).items()):
            rows.append(dict(zip(("method", "goal", "tuned_on", "tested_on"), key), session=session,
                             **{k: float(v) for k, v in scores(counts).items()}))
    return rows


def cell(x, sign=False):
    if x["value"] is None:
        return "n/a"
    form = "{:+.2f}" if sign else "{:.2f}"
    return f"{form.format(x['value'])} ({form.format(x['interval_95'][0])} to {form.format(x['interval_95'][1])})"


def table(rows, last="tested_on", sign=False, heading="Tested on"):
    lines = [f"| Method | Tuned on | {heading} | Dust recall | Dust F1 | Obstacle points lost |", "|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["method"], r["tuned_on"], r[last])):
        lines.append(f"| {r['method']} | {r['tuned_on']} | {r[last]} | " +
                     " | ".join(cell(r[k], sign) for k in ("dust_recall", "dust_f1", "obstacle_loss")) + " |")
    return "\n".join(lines) + "\n"


def edges(settings):
    lines = ["| Method | Goal | Settings on the border of the search |", "|---|---|---|"]
    for name in ("DROR", "LIDROR", "LIDROR, ranks"):
        for goal in ("recall", "f1"):
            chosen = [s for s in settings if s["method"] == name and s["goal"] == goal]
            lines.append(f"| {name} | {goal} | {sum(s['at_edge'] for s in chosen)} of {len(chosen)} |")
    return "\n".join(lines) + "\n"


NOTE = "Brackets hold 95% intervals from resampling whole sessions.\n"


def write(result, out):
    out = Path(out)
    studies = {"transfer": result["transfer"], **{f"shared-{p.replace(',', '-')}": v for p, v in result["shared"].items()}}
    for name, part in studies.items():
        title = "Transfer" if name == "transfer" else "Shared scenes: " + " and ".join(name.split("-")[1:])
        text = [f"# {title}\n", NOTE]
        for goal, heading in (("recall", "Tuned to remove 90% of dust"), ("f1", "Tuned for the best F1")):
            text += [f"## {heading}\n", table([r for r in part["scores"] if r["goal"] == goal]),
                     "### Change from the same method tuned on the tested sensor\n",
                     table([r for r in part["change"] if r["goal"] == goal], sign=True)]
        text += ["## Neighbour filter search\n", edges(part["settings"])]
        (out / f"{name}.md").write_text("\n".join(text))
    part = result["controlled"]
    (out / "controlled.md").write_text("\n".join([
        "# Controlled study\n", NOTE, table(part["scores"], heading="Change to the clouds"),
        "## Difference from the unchanged clouds\n", table(part["change"], sign=True, heading="Change to the clouds")]))
    lines = ["# Best possible rule-based filters\n", "Each setting was chosen on the test data itself, so real tuning can only do worse.\n",
             "| Tested on | Method | Setting (threshold, scale, neighbours) | Dust recall | Dust precision | Dust F1 | Obstacle points lost |",
             "|---|---|---|---|---|---|---|"]
    for r in result["ceiling"]:
        setting = "none" if r["setting"] is None else ", ".join("any" if v is None else f"{v:g}" for v in r["setting"])
        lines.append(f"| {r['tested_on']} | {r['method']} | {setting} | " +
                     " | ".join(f"{r[k]:.2f}" for k in ("dust_recall", "dust_precision", "dust_f1", "obstacle_loss")) + " |")
    (out / "ceiling.md").write_text("\n".join(lines) + "\n")
    try:
        figures(result, out)
    except ImportError:
        print("Install matplotlib to draw the figures")


def figures(result, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    sensors = result["config"]["sensors"]
    found = {(r["method"], r["goal"], r["tuned_on"], r["tested_on"]): r for r in result["transfer"]["scores"]}
    fig, axes = plt.subplots(1, 2, figsize=(5 + 0.95 * len(sensors), 1.8 + 0.6 * len(sensors)), layout="constrained")
    for ax, key, title, colours in zip(axes, ("dust_f1", "obstacle_loss"), ("Dust F1 (higher is better)", "Obstacle points lost (lower is better)"),
                                       ("Blues", "Oranges")):
        grid = [[found["boosted trees", "recall", a, b][key]["value"] for b in sensors] for a in sensors]
        ax.imshow(grid, vmin=0, vmax=1, cmap=colours)
        for i, row in enumerate(grid):
            for j, v in enumerate(row):
                ax.text(j, i, f"{v:.2f}", ha="center", va="center", color="white" if v > 0.6 else "black",
                        weight="bold" if i == j else "normal")
        ax.set(xticks=range(len(sensors)), yticks=range(len(sensors)), xlabel="Tested on", ylabel="Tuned on", title=title)
        ax.set_xticklabels(sensors)
        ax.set_yticklabels(sensors)
    fig.savefig(Path(out) / "transfer.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    write(json.loads((folder / "results.json").read_text()), folder)
