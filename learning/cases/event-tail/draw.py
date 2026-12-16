"""Reconstruct the single-clock event comparison with an external caption."""
import argparse
import json
from pathlib import Path

import matplotlib as mpl
from matplotlib.figure import Figure
import numpy as np

STYLE = {"font.family": ["Arial", "Liberation Sans", "DejaVu Sans"],
         "pdf.fonttype": 42, "svg.hashsalt": "event-figure"}


def draw(out, start, stop, observed, full, ablated, seed, synthetic):
    series = np.array([observed, full, ablated])
    assert synthetic and series.shape == (3, 400) and 0 < start < stop < 399
    with mpl.rc_context(STYLE):
        fig = Figure(figsize=(312/72, 194/72))
        a = fig.add_axes([.061, .114, .929, .867])
        for y, col, style, name in zip(series, ("red", "blue", "green"),
                                       ("-", "--", "-."),
                                       ("Reference", "Full", "Without temporal decoder")):
            a.plot(y, color=col, ls=style, lw=.88, label=name)
        a.plot([0, 399], [.14, .14], lw=.45, color="blue", ls="--")
        a.plot([start, stop], [.14, .14], lw=1.55, color="red", solid_capstyle="butt")
        a.set(xlim=(-20, 419), ylim=(-.16, 6.35), yticks=[1, 2, 3, 4, 5, 6])
        a.set_xlabel("Time", fontsize=7.7, labelpad=1.2)
        for s in a.spines.values():
            s.set(color=".8", linewidth=.5)
        a.tick_params(length=0, pad=4, labelsize=7.4)
        a.grid(color=".79", linewidth=.49)
        a.set_axisbelow(True)
        legend = a.legend(loc="upper right", fontsize=7.55, borderpad=.37,
                          framealpha=.81, handlelength=1.92, handletextpad=.62)
        legend.get_frame().set_linewidth(.46)

        out = Path(out)
        out.mkdir(exist_ok=True, parents=True)
        for ext, meta in [("png", {}), ("pdf", {"CreationDate": None}), ("svg", {"Date": None})]:
            fig.savefig(out / f"figure.{ext}", dpi=216, metadata=meta)
        svg = out / "figure.svg"
        svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    draw(parser.parse_args().out, **json.loads(Path(__file__).with_name("data.json").read_text()))
