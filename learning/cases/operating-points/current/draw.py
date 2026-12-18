"""Follow two methods at the original operating settings, preserving both ties."""
import argparse
import csv
import json
from pathlib import Path
import sys

import matplotlib as mpl
from matplotlib.figure import Figure
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from scripts import first_draw, paper


def render(out):
    cfg = paper.apply(first_draw.packet())
    ink, blue = (cfg["colors"][name] for name in ("ink", "auxiliary"))
    mpl.rcParams["svg.hashsalt"] = HERE.parent.name
    lessons = json.loads((ROOT / "knowledge/relationships.json").read_text())["lessons"]
    marks = lessons["sampled-pair@1"]["drawing"]
    with (HERE.parent / "blind/packet/synthetic.csv").open() as src:
        rows = list(csv.DictReader(src))
    assert len(rows) == 12 and all(r["source"] == "synthetic" for r in rows)
    w, h = 440, 190
    fig = Figure(figsize=(w / 72, h / 72))
    for i, case in enumerate(("A", "B")):
        records = [r for r in rows if r["population"] == case]
        x, joint, score = (np.array([float(r[k]) for r in records])
                           for k in ("coverage", "Joint", "Score"))
        np.testing.assert_allclose(x, np.arange(70 + 10 * i, 101, 5) / 100)
        tied = joint == score
        assert x[tied].tolist() == [1.0] and joint[-1] == (6.82, 3.56)[i]
        ax = fig.add_axes(((31 + i * 211) / w, 29 / h, 191 / w, 139 / h))
        ax.set_xticks(x, [f"{v:.2f}" for v in x])
        ax.set_ylim(0, (7.25, 3.85)[i])
        ax.set_yticks(range((8, 4)[i]))
        ax.margins(x=.045)
        ax.tick_params(width=cfg["plot_frames"]["axis_pt"], length=2.5, pad=2.4)
        # Leave an ink gap at the smallest non-tie without moving any x or y.
        gap = np.min(np.abs(score[~tied] - joint[~tied])) * 139 / ax.get_ylim()[1]
        scale = min(.64, (gap - .47) / ((marks["square_pt"] + marks["circle_pt"]) / 2))
        for y, name, color, shape, size in (
            (joint, "Joint selection", blue, "s", marks["square_pt"]),
            (score, "Score threshold", ink, "o", marks["circle_pt"]),
        ):
            ax.plot(x, y, color=color, lw=marks["line_pt"], marker=shape, ms=size * scale, mew=0,
                    label=name, markevery=~tied, zorder=3 if shape == "s" else 2)
        ax.plot(x[tied], joint[tied], "s", color=blue, ms=marks["square_pt"], mew=0, zorder=3)
        ax.plot(x[tied], score[tied], "o", color=ink, ms=marks["tie_pt"],
                mec=cfg["colors"]["paper"], mew=.48, zorder=4)
    fig.text(.52, 6 / h, "Coverage", ha="center", va="center", size=cfg["pt"]["axis_label"])
    fig.text(6 / w, 98.5 / h, "Selective risk (%)", ha="center", va="center", rotation=90,
             size=cfg["pt"]["axis_label"])
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles, labels, ncol=2, loc="center", bbox_to_anchor=(.52, 180 / h),
               markerscale=1.5, handletextpad=.55, columnspacing=1.8)
    out.mkdir(parents=True, exist_ok=True)
    for ext, metadata in (("png", {}), ("pdf", {"CreationDate": None}), ("svg", {"Date": None})):
        fig.savefig(out / f"figure.{ext}", dpi=cfg["dpi"], metadata=metadata)
    svg = out / "figure.svg"
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", nargs="?", type=Path, default=HERE)
    render(parser.parse_args().out)
