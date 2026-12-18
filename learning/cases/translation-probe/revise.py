"""Four matched displacement sweeps with the original glyph inside each plot."""
from pathlib import Path
import json

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import paper

BASE = Path(__file__).resolve().parent
OUT = BASE / "selected"
OUT.mkdir(exist_ok=True)
cfg = paper.apply()
mpl.rcParams.update({"svg.hashsalt":"pixel-test-18", "axes.linewidth":.48,
                     "lines.solid_joinstyle":"round", "lines.solid_capstyle":"round"})
W, H = 504, 150
BLACK, BLUE = (cfg["colors"][k] for k in ("ink","auxiliary"))
data = json.loads((BASE / "data.json").read_text())
X = np.array(data["shifts"])
R = data["samples"]
R3 = R[2]
ST, FI = "standard", "filtered"
RULES = ((ST, BLACK), (FI, BLUE))
assert R3["digit"] == "3" and np.array_equal(X, np.arange(32))
assert R3[ST][3] == R3[FI][3] == .978
assert R3[ST][5] == .018 and R3[FI][5] == .845
for r in R:
    assert all(len(r[k]) == 32 and 0 <= min(r[k]) <= max(r[k]) <= 1 for k, _ in RULES)
    assert max(r[FI]) - min(r[FI]) < max(r[ST]) - min(r[ST])


def sweep():
    # At manuscript width the four data rectangles are 110 by 99 pt.
    left, bottom, width, height, gap = 31, 28, 110, 99, 10
    for i, sample in enumerate(R):
        x = left + i * (width + gap)
        ax = f.add_axes((x/W, bottom/H, width/W, height/H))
        for key, color in RULES:
            ax.plot(X, sample[key], color=color, label=key.title(), lw=.74,
                    marker="o", ms=2.25, mfc="white", mew=.57)
        ax.set(xlim=(-.7, 34.4), ylim=(-.025, 1.025))
        ax.set_xticks([0, 8, 16, 24, 31])
        ax.set_yticks([0, .2, .4, .6, .8, 1], ["0", "0.2", "0.4", "0.6", "0.8", "1"])
        ax.tick_params(width=.48, length=2.5, pad=2, labelleft=(i == 0))
        if i == 0:
            ax.set_ylabel("Correct-class probability", labelpad=3)
        # Keep every digit at the same scale without masking the last trough.
        side, pad = 14.5, 1.3
        tile = ax.inset_axes([1-(side+pad)/width, pad/height, side/width, side/height])
        pixels = np.ma.masked_equal(sample["pixels"], 255)
        tile.imshow(pixels, interpolation="nearest", cmap="gray", vmin=0, vmax=255)
        # Test the entire line path against the ink bounds, including marker clearance.
        rows, cols = np.nonzero(~pixels.mask)
        scale = side / len(pixels)
        ink = mpl.transforms.Bbox.from_extents(
            width-pad-side + cols.min()*scale, pad+side - (rows.max()+1)*scale,
            width-pad-side + (cols.max()+1)*scale, pad+side - rows.min()*scale,
        ).padded(2)
        to_points = ax.transLimits + mpl.transforms.Affine2D().scale(width, height)
        for line in ax.lines:
            if line.get_path().transformed(to_points).intersects_bbox(ink, filled=False):
                raise ValueError(f"Digit {sample['digit']} would obscure the {line.get_label()} trace")
        tile.set_axis_off()

    center = (left + 2*width + 1.5*gap)/W
    f.text(center, 5.5/H, "Diagonal shift (px per axis)", va="center",
           ha="center", size=cfg["pt"]["axis_label"])
    handles, names = ax.get_legend_handles_labels()
    f.legend(handles, names, loc="center", bbox_to_anchor=(center, 140/H),
             ncol=2, fontsize=cfg["pt"]["axis_label"], markerscale=1.35,
             handlelength=2.5, handletextpad=.6, columnspacing=2.3)


if __name__ == "__main__":
    f = plt.figure(figsize=(W/72, H/72), dpi=300)
    sweep()
    for ext in ("png", "pdf", "svg"):
        meta = {"CreationDate": None} if ext == "pdf" else {"Date": None} if ext == "svg" else {}
        f.savefig(OUT / ("sweep." + ext), dpi=300, metadata=meta)
    plt.close(f)
