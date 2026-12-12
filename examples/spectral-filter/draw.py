"""The unit circle and its image in a rotated orthonormal basis."""
import numpy as np


def example():
    u, v = np.array([[.8, .6], [-.6, .8]])
    operator = np.outer(u, u) + .25*np.outer(v, v)
    x = .8*u + .6*v
    return u, v, operator, x, operator @ x


def draw(Page, design):
    p = Page(252)
    c = design["colors"]
    u, v, operator, x, y = example()
    origin = np.array([131, 127])

    def project(z):
        return origin + z * [95, -95]

    t = np.linspace(0, 2*np.pi, 241)
    unit = np.column_stack([np.cos(t), np.sin(t)])
    circle = project(unit)
    ellipse = project(unit @ operator.T)
    p.line(circle, "slate", 1, ls=(0, (4, 2)))
    p.ax.fill(*ellipse.T, color=c["jade"], alpha=.19)
    p.line(ellipse, "anchor", 1.35)
    for vector, name in ((u, "u"), (v, "v")):
        p.connector(project(-1.1*vector), project(1.18*vector), "axis", "slate", .75)
        p.text(*project(1.27*vector), f"${name}$", "formula", align="center")

    foot = project(.8*u)
    p.line([project(x), foot], "focal", 1.25, ls=(0, (3, 2)))
    p.line([project(y), foot], "focal", 2.2)
    p.connector(origin, project(x), "vector", "ink", 1.45)
    p.connector(origin, project(y), "vector", "focal", 1.8)
    p.ax.plot(*foot, "o", ms=3, color=c["anchor"], zorder=5)
    p.text(146, 25, r"$x$", "formula")
    p.text(193, 30, r"$Ax$", "formula", "focal")
    p.line([(193, 36), project(y)], "focal")
    p.text(228, 94, r"$0.8u$", "formula", "anchor")
    p.line([foot, (220, 94), (225, 94)], "anchor")
    p.text(9, 64, "Unit circle", color="slate")
    p.line([(30, 72), (42, 83), (47, 83)])
    p.text(21, 220, "Image under A", color="anchor")
    p.line([(87, 220), (96, 220), (111, 170)], "anchor")

    if design["text"] != "local":
        standalone = design["text"] == "standalone"
        p.text(265, 15 if standalone else 21, "One direction contracts",
               "conclusion" if standalone else "panel_title")
    p.text(265, 45, r"$A=uu^{\mathsf{T}}+\frac{1}{4}vv^{\mathsf{T}}$", "formula")
    p.text(383, 42, r"$[A]_{(u,v)}=$", "formula")
    for x0, dx in ((432, 3), (486, -3)):
        p.line([(x0+dx, 26), (x0, 26), (x0, 58), (x0+dx, 58)], "ink", .85)
    for row, values in enumerate(((1, 0), (0, .25))):
        for column, value in enumerate(values):
            color = ("anchor" if row == 0 else "focal") if value else "slate"
            p.text(445+26*column, 35+14*row, f"${value}$", "formula", color, "center")
    p.text(265, 70, r"$u=(0.8,\,0.6)^{\mathsf{T}}$     $v=(-0.6,\,0.8)^{\mathsf{T}}$", "formula")
    p.line([(265, 87), (490, 87)], "grid")
    p.text(265, 102, "Component", "annotation", "slate")
    p.text(348, 102, "Input", "annotation", "slate")
    p.text(433, 102, "Output", "annotation", "slate")
    for k, (vector, label, color) in enumerate(((u, "u", "anchor"), (v, "v", "focal"))):
        row = 125 + 38*k
        p.text(265, row, f"${label}$", "formula", color)
        p.text(282, row, "preserved" if not k else "scaled × ¼", "annotation")
        for start, z in ((348, x), (433, y)):
            length = vector @ z
            p.line([(start, row+8), (start+55, row+8)], "grid", .9)
            p.line([(start, row+8), (start+55*length, row+8)], color, 3)
            p.text(start, row-4, f"{length:g}", color=color)
        p.connector((409, row), (424, row), "transform", "slate", .8)
    p.line([(265, 188), (490, 188)], "grid")
    p.text(265, 207, r"$x=0.8u+0.6v$", "formula")
    p.text(265, 229, r"$Ax=0.8u+0.15v$", "formula", "focal")
    return p
