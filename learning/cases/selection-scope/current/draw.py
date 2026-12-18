"""Compare family envelopes, within-scale envelopes and fixed configurations."""
import argparse
from pathlib import Path
from runpy import run_path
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
    mpl.rcParams["path.simplify"] = False
    study = run_path(str(HERE.parent / "draw.py"))
    xs, runs = study["series"]()
    scales = study["SCALES"]
    assert set(runs) == {(name, s, kind) for s in scales for name, kind in
                         (("A", "fixed"), ("A", "alt"), ("B", "fixed"))}
    w, h = 504, 156
    fig = Figure(figsize=(w / 72, h / 72))
    for i in range(3):
        ax = fig.add_axes(((33 + 158 * i) / w, 29 / h, 145 / w, 105 / h))
        ax.set(xlim=(-.08, 4.1), ylim=(-.023, .728), xticks=range(5))
        ax.set_yticks([0, .2, .4, .6], ["0", "0.2", "0.4", "0.6"])
        ax.tick_params(width=cfg["plot_frames"]["axis_pt"], length=2.5, pad=2, labelleft=(i == 0))
        for s in (scales if i else [None]):
            for name, color, ls in (("A", blue, "-"), ("B", ink, (0, (3, 1.8)))):
                eligible = [v for (m, scale, cfg_id), v in runs.items()
                            if name == m and (s is None or scale == s)
                            and (i != 2 or cfg_id == "fixed")]
                best = np.max(eligible, axis=0)
                assert best[-1] == 0
                if s == "0.50":
                    expected = .498 if name == "B" else (.544 if i == 1 else .478)
                    assert best[25] == expected
                ax.plot(xs, best, color=color, lw=.91, ls=ls, label=f"Family {name}")
                if s and name == "A":
                    j = np.flatnonzero(best > 0)[-1]
                    ax.annotate(r"$\sigma=" + s + "$", xy=(xs[j], best[j]),
                                xytext=(3 if s == "1.00" else -5, 10),
                                ha="right" if s == "1.00" else "left", textcoords="offset points",
                                size=cfg["pt"]["annotation"], color=ink)
        if not i:
            handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles, labels, ncol=2, loc="center", bbox_to_anchor=(.52, 146 / h),
               handlelength=2.8, handletextpad=.55, columnspacing=1.8)
    fig.text(.52, 6 / h, r"$\ell_2$ radius", ha="center", va="center", size=cfg["pt"]["axis_label"])
    fig.text(6 / w, 81.5 / h, "Certified accuracy", ha="center", va="center", rotation=90,
             size=cfg["pt"]["axis_label"])
    out.mkdir(parents=True, exist_ok=True)
    for ext, metadata in (("png", {}), ("pdf", {"CreationDate": None}), ("svg", {"Date": None})):
        fig.savefig(out / f"figure.{ext}", dpi=cfg["dpi"], metadata=metadata)
    svg = out / "figure.svg"
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", nargs="?", type=Path, default=HERE)
    render(parser.parse_args().out)
