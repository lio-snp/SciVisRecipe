"""Measured text groups for a resolved Page, in publication points."""
import json
from pathlib import Path

GROUPS = json.loads((Path(__file__).resolve().parents[1] / "knowledge/groups.json").read_text())


def _frame(p, bounds, appearance, color, spacing):
    from matplotlib.colors import to_rgb
    from matplotlib.patches import Rectangle

    left, top, right, bottom = bounds
    style = GROUPS["appearances"][appearance]
    neutral = color is None and p.spec["marks"] == "academic" and appearance in ("panel", "outline")
    color = color or ("ink" if neutral else "slate")
    edge = p.colors[color]
    stroke = p.spec["strokes"].get("boundary" if neutral else style["stroke"])
    lw = stroke["width_pt"] if stroke else 0
    dash = stroke["dash_pt"] if stroke else []
    face: str | tuple = "none"
    if style["fill"]:
        paper = p.spec["fills"][style["fill"]]
        mix = 0 if neutral else p.spec["fills"][GROUPS["tint_mix"]]["opacity"]
        rgb = zip(to_rgb(p.colors[paper["color"]]), to_rgb(edge))
        face = (*[a + mix*(b-a) for a, b in rgb], paper["opacity"])
    if appearance in ("side", "bracket"):
        rule = [(left, top), (left, bottom)]
        if appearance == "bracket":
            tip = left + spacing["pad_x_pt"]
            rule = [(tip, top), *rule, (tip, bottom)]
        p.line(rule, color, lw, zorder=7)
    elif appearance != "open":
        p.ax.add_patch(Rectangle((left, top), right-left, bottom-top, facecolor=face,
                                 edgecolor=edge if lw else "none", linewidth=lw,
                                 linestyle=(0, dash) if dash else "-", zorder=7))
    return dict(appearance=appearance, color=color, spacing=spacing, stroke_pt=lw,
                dash_pt=dash, fill=face, bounds_pt=[round(float(v), 3) for v in bounds])


def group(p, x, y, rows, *, meaning, appearance, color=None, anchor=None,
          align="center", max_width=None, formula_appearance=None):
    """Place (text, role[, color]) rows. Return left, top, right, bottom in page points.

    Align x to the outer edge or center and y to the vertical center. Rows share
    that alignment. Keep the same padding for open and enclosed alternatives.
    Choose mathematical line breaks explicitly. A module can enclose a run of
    formula rows with formula_appearance. Use the returned bounds for ports.
    """
    if meaning not in GROUPS["meanings"] or appearance not in GROUPS["appearances"]:
        raise ValueError(f"Unknown text group {meaning}/{appearance}")
    page_width = p.spec["width_pt"]
    page_height = p.fig.get_figheight()*72
    if color is not None and color not in p.colors:
        raise ValueError(f"Unknown group color {color}")
    if anchor is not None and (meaning != "callout" or not 0 <= anchor[0] <= page_width
                               or not 0 <= anchor[1] <= page_height):
        raise ValueError("Only a callout takes an object anchor on the page")
    if align not in ("left", "center", "right") or not rows:
        raise ValueError("Expected a nonempty group with left, center or right alignment")
    spacing = GROUPS["placement"][p.spec["publication"]]
    px, py, gap = (spacing[k] for k in ("pad_x_pt", "pad_y_pt", "gap_pt"))
    first = last = -1
    mx = my = 0
    if formula_appearance is not None:
        indices = [i for i, row in enumerate(rows) if row[1] == "formula"]
        if (meaning != "module" or formula_appearance not in GROUPS["appearances"]
                or not indices or indices[-1]-indices[0]+1 != len(indices)):
            raise ValueError("Choose one formula group within a module and a known appearance")
        first, last = indices[0], indices[-1]
        inner = GROUPS["embedded_formula"]
        mx, my = inner["pad_x_pt"], inner["pad_y_pt"]

    # Measure the exact artists used for export, including MathText extents.
    labels: list = []
    prior_roles = len(p.used["roles"])

    def rollback():
        for label in labels:
            label.remove()
        del p.used["roles"][prior_roles:]

    scale = 72/p.fig.dpi
    try:
        for row in rows:
            labels.append(p.text(x, y, *row, align=align))
        renderer = p.fig.canvas.get_renderer()
        boxes = [t.get_window_extent(renderer) for t in labels]
    except (ValueError, TypeError, KeyError):
        rollback()
        raise
    widths = [b.width*scale + (2*mx if first <= i <= last else 0) for i, b in enumerate(boxes)]
    width = 2*px + max(widths)
    height = 2*(py+my) + scale*sum(b.height for b in boxes) + gap*(len(rows)-1)
    fraction = {"left": 0, "center": .5, "right": 1}[align]
    left, top = x-width*fraction, y-height/2
    right, bottom = left+width, top+height
    bounds = (left, top, right, bottom)
    overflow = (max_width is not None and width > max_width or left < 0 or top < 0
                or right > page_width or bottom > page_height)
    if overflow or (anchor is not None and left <= anchor[0] <= right and top <= anchor[1] <= bottom):
        rollback()
        if overflow:
            raise ValueError(f"{meaning} needs {width:.1f} × {height:.1f} pt. Reflow the rows or move the group.")
        raise ValueError("The object anchor must be outside the callout")

    if anchor is not None:
        end = (min(max(anchor[0], left), right), min(max(anchor[1], top), bottom))
        p.connector(anchor, end, GROUPS["anchor"], color=color or "slate")
        p.ax.lines[-1].set_zorder(6)
    record = _frame(p, bounds, appearance, color, spacing)
    cursor = top + py
    start = x + (1-2*fraction)*px
    for i, (label, box) in enumerate(zip(labels, boxes)):
        if i == first:
            inner_top = cursor
            cursor += my
        dx = (1-2*fraction)*mx if first <= i <= last else 0
        label.set_position((start + dx, cursor + scale*box.height/2))
        cursor += scale*box.height
        if i == last:
            cursor += my
            span = max(widths[first:last+1])
            a = start - span*fraction
            nested = _frame(p, (a, inner_top, a+span, cursor), formula_appearance, inner["color"], inner)
            record["embedded"] = dict(meaning="formula", rows=rows[first:last+1], **nested)
        cursor += gap
    p.used.setdefault("groups", []).append(dict(meaning=meaning, align=align, rows=rows,
                                                 anchor_pt=anchor, **record))
    return bounds
