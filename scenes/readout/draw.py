"""Use one synthetic input and an analytic counterfactual to compare text groupings."""
import argparse
import json
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from scripts.render import DESIGN, Page, configure, resolve
from scripts.groups import group
from scripts.presentation import lettering
import numpy as np


HEADS = runpy.run_path(str(ROOT / "studies/dual-head-loss/draw.py"))
TARGET = HEADS["D"]
IDS = {"predicted": {"color": "focal", "shape": "circle"},
       "reflected": {"color": "blue", "shape": "diamond"}}


def loss(depth, ce):
    return ce + (depth - TARGET)**2  # Depth values are numerical magnitudes in metres.


def inputs():
    mask, _, _, logits, predicted, ce, squared = HEADS["compute"]()
    reflected = 2*TARGET - predicted
    assert predicted < TARGET < reflected
    assert np.allclose(loss(np.array([predicted, reflected]), ce), ce + squared)
    return mask, logits, predicted, reflected, ce


def operation(p, values, styles, *, compact=False, draft=False):
    mask, logits, predicted, reflected, ce = values
    # The narrow rendering keeps the operation and its two test inputs.
    mx, x = (49, 177) if compact else (42, 154)
    p.text(mx, 13, "Synthetic mask", "module", align="center")
    HEADS["pixels"](p, mx-32, 25, mask, 4)
    p.text(mx, 70, rf"Falling bar  $y={HEADS['Y']}$", "object", align="center")
    row = 41 if draft else 30
    p.connector((mx+36, row), (x-(53 if draft else 59), row), "transform", "anchor")
    p.text(x, 13, "Orientation logits", "module", align="center")
    scores = ", ".join(f"{s:g}" for s in logits)
    p.text(x, 30, rf"$s=({scores})$", "formula", align="center")
    p.text(x, 49, r"$C=-\log\,\mathrm{softmax}(s)_y$", "formula", align="center")
    p.text(x, 68, rf"$C \approx {ce:.3f}$", "formula", "anchor", align="center")

    rows = [("Training loss", "panel_title"),
            (r"$L(u) = C + \left(\frac{u-d}{1\,\mathrm{m}}\right)^2$", "formula")]
    if compact:
        rows[1:] = [(r"$\delta = \frac{u-d}{1\,\mathrm{m}}$", "formula"),
                    (r"$L(u) = C + \delta^2$", "formula")]
    left, top, _, bottom = group(p, x, 119, rows, meaning="module",
                                 appearance=styles["module"], formula_appearance=styles["formula"])
    p.connector((x, 79), (x, top-2), "transform", "anchor")
    conditions = [(rf"Target  $d={TARGET:g}\,\mathrm{{m}}$", "object"),
                  (rf"A   $u={predicted:g}\,\mathrm{{m}}$", "object", "focal"),
                  (rf"B   $u={reflected:g}\,\mathrm{{m}}$", "object", "blue")]
    if compact:
        conditions = conditions[:1]
        for label, u, color in [("A   Predicted", predicted, "focal"),
                                ("B   Reflected", reflected, "blue")]:
            conditions.extend([(label, "module", color),
                               (rf"$u={u:g}\,\mathrm{{m}}\quad\delta={u-TARGET:+g}$", "formula")])
    _, _, right, _ = group(p, mx-36, 133 if compact else 119, conditions, meaning="explanation",
                           appearance=styles["explanation"], color="blue", align="left")
    # Keep the case list beside the two operands without giving it an output port.
    if draft:
        p.connector((right+2, 119), (left-2, 119), "transform")
    p.connector((x, bottom+2), (x, 160), "transform")
    p.text(x, 173, rf"$L_A=L_B \approx {loss(predicted, ce):.3f}$", "formula", align="center")


def plot(p, values, styles, *, draft=False):
    _, _, predicted, reflected, ce = values
    left, right, top, bottom = 250, 490, 22, 157

    def X(depth):
        return left + (depth-1.5)*(right-left)/1.5

    def Y(value):
        return bottom - value*(bottom-top)/.65

    p.text(left, 10, r"Training loss  $L(u)$", "axis_label")
    p.text((left+right)/2, 183, r"Trial depth  $u$  (m)", "axis_label", align="center")
    for val in np.arange(0, .61, .15 if draft else .20):
        y = Y(val)
        if val and draft:
            p.line([(left, y), (right, y)], "grid", p.spec["strokes"]["grid"]["width_pt"])
        if not draft:
            p.line([(left-2, y), (left, y)], "ink", .65)
        p.text(left-6, y, f"{val:.2f}" if draft else f"{val:.1f}", "tick", align="right")
    axis = p.spec["strokes"]["axis"]
    p.line([(left, top), (left, bottom), (right, bottom)], axis["color"], axis["width_pt"])
    for depth in np.arange(1.5, 3.01, .25):
        x = X(depth)
        p.line([(x, bottom), (x, bottom+3)], axis["color"], axis["width_pt"])
        p.text(x, bottom+10, f"{depth:g}", "tick", align="center")

    xs = np.linspace(1.5, 3, 301)
    p.line(list(zip(X(xs), Y(loss(xs, ce)))), "anchor", p.spec["strokes"]["primary"]["width_pt"])
    mid = X(TARGET)
    level = Y(loss(predicted, ce))
    p.connector((X(predicted), level), (X(reflected), level), "correspondence")
    for i, (depth, entity) in enumerate([(predicted, "predicted"), (reflected, "reflected")]):
        x = X(depth)
        color = IDS[entity]["color"]
        p.line([(x, level), (x, bottom)], color, .55, ls=(0, (2, 2)))
        p.marker(x, level, entity, "model" if i == 0 else "counterfactual", 6.5)
        side = 1 if i else -1
        label = "B   Reflected" if i else "A   Predicted"
        delta = f"{depth-TARGET:+g}"
        if draft:
            rows = [(label, "object", color), (rf"$ {delta}\,\mathrm{{m}}$", "formula")]
            group(p, x + side*10, level+31, rows, meaning="callout", appearance=styles["callout"],
                  anchor=(x+side*3, level+3), color=color)
        else:
            rows = [(label, "module", color), (rf"$u-d={delta}\,\mathrm{{m}}$", "formula")]
            group(p, x - side*28, level-43, rows, meaning="callout", appearance=styles["callout"],
                  anchor=(x-side*2, level-4), color=color)
    if draft:
        p.text(mid, level-12, rf"$L_A=L_B \approx {loss(predicted, ce):.3f}$",
               "formula", align="center")
    else:
        p.text(mid, level-9, "Equal loss", "object", align="center")
    group(p, mid, Y(ce)-20, [(r"Target  $u=d$", "object")],
          meaning="callout", appearance="open", color="anchor", anchor=(mid, Y(ce)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    configure()
    recipe = json.loads((HERE / "recipe.json").read_text())
    brief = json.loads((HERE / "brief.json").read_text())
    choice = lettering(brief["presentation"])
    values = inputs()
    control = None
    for name in ("draft", "open", "grouped", "light", "detail"):
        compact = name == "detail"
        variant = {key: "open" for key in choice} if name == "open" else choice
        if name == "light":
            variant = dict(choice, formula="open")
        spec = resolve(DESIGN, recipe, publication="single" if compact else "double",
                       identities=IDS, typography="serif" if compact else None)
        spec["states"] = dict(spec["states"], model=spec["states"]["active"],
                              counterfactual=spec["states"]["frozen"])
        p = Page(194, spec)
        operation(p, values, variant, compact=compact, draft=name == "draft")
        if not compact:
            plot(p, values, variant, draft=name == "draft")
        if name in ("open", "grouped", "light"):
            labels = [(t.get_text(), t.get_position(), t.get_fontsize()) for t in p.ax.texts]
            if name == "open":
                control = labels
            elif control != labels:
                raise ValueError("The lettering controls must keep every label at its original size and position.")
        target = args.out / name
        target.mkdir(parents=True, exist_ok=True)
        p.save(target)


if __name__ == "__main__":
    main()
