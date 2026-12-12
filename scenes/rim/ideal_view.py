"""A locally straight rim with an ideal, row-dependent intensity profile."""
from math import sqrt

from sample import IDS
from scripts.render import DESIGN, Page, resolve
from matplotlib.patches import Arc, Circle, Ellipse, PathPatch, Rectangle
from matplotlib.path import Path
from matplotlib.patheffects import withStroke

COFFEE, LIP, GLAZE = "#D9944C", "#FFFBEA", "#974032"
HALF_BAND, SHIFT, WINDOW = 7, 24, 32


def cup(p, draft):
    """Layered ceramic, coffee and saucer. The shading only suggests form."""
    def oval(x, y, w, h, color, z):
        p.ax.add_patch(Ellipse((x, y), w, h, facecolor=color, edgecolor="none", zorder=z))

    def shape(color, start, *points):
        path = Path([start, *points], [Path.MOVETO] + [Path.CURVE4]*len(points))
        p.ax.add_patch(PathPatch(path, facecolor=color, edgecolor="none", zorder=2))

    oval(63, 93, 109, 35, "#EAE6E0", 0)
    oval(60, 88, 111, 38, "#71281F", 1)
    oval(60, 86, 111, 37, "#BC5134", 1)
    oval(60, 86, 106, 33, "#DB7746", 1)
    oval(60, 86, 100, 31, "#AE442C", 1)
    oval(63, 86, 74, 22, "#7A2C21", 1)
    oval(67, 88, 67, 15, "#56251F", 1)
    cx, end = (23, 302) if draft else (29, 398)
    for w, color in [(9, "#783021"), (6, "#C56742"), (2, "#ED9862")]:
        p.ax.add_patch(Arc((cx, 63), 26 if draft else 36, 21, angle=38, theta1=38, theta2=end,
                           edgecolor=color, linewidth=w, zorder=1))
    shape("#6D2C23", (24, 45), (25, 72), (34, 93), (60, 93),
          (84, 93), (97, 75), (98, 45))
    shape(GLAZE, (24, 45), (24, 69), (37, 87), (63, 87),
          (80, 87), (94, 74), (98, 45))
    shape("#B55436", (26, 47), (28, 66), (44, 78), (64, 78),
          (77, 78), (93, 67), (97, 46))
    shape("#EF9362", (32, 56), (32, 63), (41, 72), (46, 72),
          (40, 65), (40, 61), (39, 58))
    oval(61, 46, 74, 34, "#E4BE96", 3)
    oval(61, 45, 74, 34, LIP, 3)
    oval(61, 45, 66, 27, "#DEAF7E", 3)
    oval(62, 46, 63, 25, "#EAC293", 3)
    oval(61, 48, 61, 21, "#874126", 3)
    oval(61, 49, 58, 19, COFFEE, 3)
    oval(62, 49, 52, 16, "#AB5829", 3)
    p.ax.add_patch(Arc((61, 50), 45, 12, theta1=198, theta2=302,
                       color="#F1BC80", lw=1.6, zorder=3))
    for x, y, r in [(79, 46, 1.1), (82, 47, .6), (80, 48, .5)]:
        oval(x, y, 2*r, 2*r, "#F1BC80", 3)


def stripe(p, x, y, size, offset=0, *, lens=False):
    """Clip the same three horizontal bands to each translated window."""
    r = size/2
    clip = Circle((x, y), r) if lens else Rectangle((x-r, y-r), size, size)
    clip.set(facecolor="none", edgecolor=p.colors["slate"], linewidth=.5, zorder=4)
    p.ax.add_patch(clip)
    boundaries = [y-r, y-HALF_BAND-offset, y+HALF_BAND-offset, y+r]
    for top, bottom, color in zip(boundaries, boundaries[1:], (COFFEE, LIP, GLAZE)):
        if bottom <= y-r or top >= y+r:
            continue
        top, bottom = max(y-r, top), min(y+r, bottom)
        band = Rectangle((x-r, top), size, bottom-top, transform=p.ax.transData)
        # Rectangular clips have stable SVG IDs across rendering processes.
        art = Circle((x, y), r) if lens else band
        art.set(facecolor=color, edgecolor="none", zorder=3)
        p.ax.add_patch(art)
        if lens:
            art.set_clip_path(band)


def draw(draft=False):
    spec = resolve(DESIGN, dict(id="rim", profile="motivation", layout="concept_inset"),
                   publication="single", typography="scientific", palette="tide", identities=IDS)
    spec["states"] = {**spec["states"], "probe": dict(face="entity", edge_pt=.7)}
    p = Page(169, spec)
    cup(p, draft)
    halo = [withStroke(linewidth=2.5, foreground=p.colors["white"])]
    p.text(61, 13, "Idealized rim", "panel_label", align="center")
    p.text(187, 13, r"$I(x,y) = g(y)$", "formula", align="center")
    p.ax.add_patch(Rectangle((56, 57), 12, 8, ec=p.colors["ink"], fill=False, lw=.7,
                             zorder=4, path_effects=halo))
    u, v = 184, 70
    for y, end in [(57, 43), (65, 94)]:
        x = 150 if draft else u-sqrt(44**2-(v-end)**2)
        p.connector((68, y), (x, end), "magnification", "slate")
        p.ax.lines[-1].set_path_effects(halo)
        p.ax.lines[-1].set_zorder(2.9 if draft else 3.5)
    stripe(p, u, v, 88, lens=True)
    shift = 19 if draft else SHIFT
    if not draft:
        p.ax.add_patch(Rectangle((u-WINDOW/2, v-WINDOW/2), WINDOW, WINDOW,
                                 edgecolor=p.colors["ink"], facecolor="none",
                                 linewidth=.7, zorder=4, path_effects=halo))
    for name, (dx, dy) in {"A": (shift, 0), "B": (0, shift)}.items():
        color = IDS[name]["color"]
        tx, ty = u+dx, v+dy
        p.line([(u, v), (tx, ty)], color, 1.6, zorder=5, path_effects=halo)
        p.marker(tx, ty, name, "probe", 6)
        p.ax.lines[-1].set_path_effects(halo)
        p.text(tx+9, ty+(2 if dy and not draft else 0), name, "panel_label", color, path_effects=halo)
    p.ax.plot(u, v, "o", ms=4.7, color=p.colors["ink"], mec=p.colors["white"], zorder=6)
    for x, label, offset, cost, color in [
            (24, "Start", 0, "$I$" if draft else "$D_0=0$", "ink"), (99, "A   along", 0, "$D_A=0$", "anchor"),
            (179, "B   across", shift, r"$D_B>0$", "focal")]:
        stripe(p, x, 144, WINDOW, offset)
        p.text(x+21, 137, label, "annotation", color)
        p.text(x+21, 152, cost, "formula")
    return p
