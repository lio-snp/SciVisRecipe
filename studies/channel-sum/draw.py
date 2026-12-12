"""A synthetic moving spot and two placed views of one signed channel reduction."""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from scripts.render import DESIGN, Page, configure, resolve
from matplotlib.patches import Rectangle
import numpy as np

ROW, COL = 3, 6
WEIGHTS = np.array([-1, 1])
BIAS = 0


def trace():
    """Frames in channel, row, column order. The fixed stripe belongs to both."""
    row, col = np.indices((7, 9))
    background = np.where(col == 4, 4, 1)
    planes = []
    for center in (2, 6):
        squared = (row - ROW)**2 + (col - center)**2
        spot = np.rint(6 * np.exp(-squared / 2)).astype(int)
        planes.append(background + spot)
    x = np.stack(planes)
    y = np.einsum('c,cij->ij', WEIGHTS, x) + BIAS
    return x, y


def rect(p, x, y, width, height, color, alpha=1, stroke=0):
    p.ax.add_patch(Rectangle((x, y), width, height, alpha=alpha,
                             fc="none" if stroke else p.colors[color],
                             ec=p.colors[color] if stroke else "none",
                             lw=stroke, zorder=5 if stroke else 1))


def outline(p, x, y, width, height, color, stroke):
    for ink, weight in (("white", stroke+1.1), (color, stroke)):
        rect(p, x, y, width, height, ink, stroke=weight)


def signed(n):
    return f"${n:+d}$" if n else "$0$"


def fill(p, x, y, size, n, difference=False):
    if difference:
        ink = "focal" if n > 0 else "anchor"
        strength = (abs(n) / 6)**1.6
    else:
        ink, strength = "ink", n / 7
    rect(p, x, y, size-.25, size-.25, ink, strength)


def intensity_key(p, x, y):
    p.text(x, y, "1", "legend")
    for n in range(1, 8):
        fill(p, x+6+6*(n-1), y-3, 6, n)
    p.text(x+51, y, "7", "legend")


def plane(p, data, x, y, size, *, difference=False, expand=False):
    for (i, j), n in np.ndenumerate(data):
        left, top = x+j*size, y+i*size
        fill(p, left, top, size, n, difference)
        if difference and (n or i == ROW):
            color = "white" if abs(n) >= 5 else "ink"
            p.text(left+size/2, top+size/2, signed(n), "symbol", color, "center")
        if not difference and (i == ROW if expand else (i, j) == (ROW, COL)):
            color = "white" if n >= 5 else "ink"
            p.text(left+size/2, top+size/2, str(n), "symbol", color, "center")
    rect(p, x, y, 9*size, 7*size, "grid", stroke=.5)
    if expand:
        outline(p, x, y+ROW*size, 9*size, size, "ink", .7)
    outline(p, x+COL*size, y+ROW*size, size, size, "focal", 1.25)


def brackets(p, x, y, width, height):
    for left, tick in ((x, 3), (x+width, -3)):
        p.line([(left+tick, y), (left, y), (left, y+height), (left+tick, y+height)], "ink", .8)


def context(spec, x):
    p = Page(114, spec)
    for c, left in enumerate((8, 99)):
        p.text(left, 12, f"$X_{c}$   " + ("Earlier" if c == 0 else "Later"), "object")
        plane(p, x[c], left, 23, 9)
    p.text(217, 23, r"$X_{:,3,6}$", "formula", "focal", "center")
    brackets(p, 221, 36, 20, 37)
    for c in range(2):
        p.text(215, 46+17*c, f"$c={c}$", "symbol", align="right")
        p.text(231, 46+17*c, f"${x[c, ROW, COL]}$", "formula", "ink", "center")
    p.text(8, 101, "Synthetic frames   ·   Zero-based indices", "source")
    intensity_key(p, 185, 101)
    return p


def full(spec, x, y):
    p = Page(236, spec)
    p.text(10, 12, r"Synthetic $X$   ·   $2\times7\times9$", "source")
    for c, top in enumerate((37, 135)):
        p.text(10, top-10, f"$X_{c}$   " + ("Earlier" if c == 0 else "Later"), "object")
        plane(p, x[c], 10, top, 11, expand=True)
        p.connector((112, top+38.5), (131, 91+15*c), "correspondence")
    p.text(10, 224, "Intensity", "legend")
    intensity_key(p, 54, 224)
    p.text(229, 12, r"Shared $1\times 1$ filter", "module", align="center")
    p.text(229, 34, rf"$Y_{{ij}}=\sum_{{c=0}}^1 w_c X_{{cij}}+b, \quad b={BIAS}$",
           "formula", align="center")
    p.text(139, 58, r"Row $i=3$", "condition")
    p.text(187, 58, "Zero-based indices", "annotation", "slate")
    left, top, step = 174, 84, 15
    # Unfold the chosen row into a channel-by-column matrix.
    for c, w in enumerate(WEIGHTS):
        p.text(150, top+step*(c+.5), rf"$({w:+d})\times$", "formula", align="center")
    p.text(150, 75, "$w_c$", "symbol", align="center")
    for j in range(x.shape[2]):
        mid = left+step*(j+.5)
        p.text(mid, 75, str(j), "tick", "focal" if j == COL else "slate", "center")
        for c in range(2):
            p.text(mid, top+step*(c+.5), f"${x[c, ROW, j]}$", "formula", align="center")
        n = y[ROW, j]
        fill(p, mid-step/2, 126.5, step, n, True)
        p.text(mid, 134, signed(n), "symbol", "white" if abs(n) >= 5 else "ink", "center")
    p.text(167, 75, "$j$", "symbol", align="center")
    p.text(150, 134, "$Y_{3,:}$", "formula", align="center")
    p.line([(138, 120), (313, 120)], "ink", .7)
    brackets(p, left-2, top, 9*step+4, 2*step)
    outline(p, left+COL*step, top, step, 2*step, "focal", 1.25)
    outline(p, left, 126.5, 9*step, step, "ink", .7)
    outline(p, left+COL*step, 126.5, step, step, "focal", 1.25)
    p.connector((316, 134), (347, 134), "correspondence")
    for j, mid, name, color in ((4, 186, "Fixed stripe", "ink"), (6, 281, "New peak", "focal")):
        col_x = left+(j+.5)*step
        p.connector((col_x, 145), (mid, 170), "correspondence", via=((col_x, 150), (mid, 164)))
        p.text(mid, 180, name, "object", color, "center")
        a, b = x[:, ROW, j]
        p.text(mid, 197, rf"$Y_{{3,{j}}}={b}-{a}={y[ROW, j]}$", "formula", color, "center")
    p.text(424, 12, r"Signed change   $Y$   ·   $7\times9$", "object", align="center")
    p.text(424, 34, r"$Y_{ij}=X_{1ij}-X_{0ij}$", "formula", align="center")
    p.text(352, 53, r"Column $j$", "annotation")
    plane(p, y, 352, 78, 16, difference=True, expand=True)
    for j in range(9):
        p.text(360+16*j, 69, str(j), "tick", "focal" if j == COL else "slate", "center")
    for k in range(-6, 7):
        fill(p, 420+8*k, 202, 8, k, True)
    p.text(352, 218, "Decrease", "legend", "anchor")
    p.text(352, 206, signed(-6), "symbol", "anchor")
    p.text(424, 218, "0", "legend", align="center")
    p.text(496, 206, signed(6), "symbol", "focal", "right")
    p.text(496, 218, "Increase", "legend", "focal", "right")
    return p


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--typography", choices=("scientific", "manuscript", "serif", "mixed"))
    args = parser.parse_args()
    recipe = json.loads((HERE / "recipe.json").read_text())
    configure()
    x, y = trace()
    # The labels and the two selected examples describe this particular construction.
    if (not np.array_equal(y, x[1] - x[0]) or y[ROW, 4] != 0
            or list(x[:, ROW, COL]) != [1, 7] or not np.array_equal(y[:, 4], np.zeros(7))):
        raise ValueError("Check the signed formula, registration and witness addresses.")
    for name, publication in (("context", "single"), ("full", "double")):
        spec = resolve(DESIGN, recipe, publication=publication, typography=args.typography)
        page = context(spec, x) if name == "context" else full(spec, x, y)
        folder = args.out / name
        folder.mkdir(parents=True, exist_ok=True)
        page.save(folder)


if __name__ == "__main__":
    main()
