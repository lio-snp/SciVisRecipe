"""Equal axis scales in a first-quadrant comparison of two constraints."""
from matplotlib.patches import Rectangle, Wedge


def draw(p, data):
    r = data["radius"]
    scale = 21
    x0, y0 = 28, 128
    p.ax.add_patch(Rectangle((x0, y0-r*scale), r*scale, r*scale,
                             ec=p.colors["focal"], fc=p.colors["warm_sand"], lw=.85, ls="--"))
    p.ax.add_patch(Wedge((x0, y0), r*scale, -90, 0, ec=p.colors["anchor"],
                         fc="#E1F1F3", lw=1.2))
    p.line([(x0, 12), (x0, y0), (144, y0)], "ink", .8)
    p.text(149, y0, "$x$", "formula")
    p.text(x0-7, 9, "$y$", "formula", align="center")
    for i in range(r+1):
        p.text(x0+i*scale, 137, str(i), "tick", align="center")
        if i:
            p.text(19, y0-i*scale, str(i), "tick", align="right")
    p.line([(153, 20), (164, 20)], "anchor", 1.2)
    p.line([(153, 35), (164, 35)], "focal", .85, ls="--")
    p.text(169, 20, rf"$x^2+y^2\leq {r*r}$", "formula", "anchor")
    p.text(169, 35, rf"$0\leq x,y\leq {r}$", "formula", "focal")
    p.line([(158, 45), (237, 45)], "grid")
    norms, failed = {}, []
    for i, (name, (x, y)) in enumerate(data["points"].items()):
        norms[name] = x*x + y*y
        if norms[name] > r*r and 0 <= x <= r and 0 <= y <= r:
            failed.append(name)
        color = "focal" if name in failed else "anchor"
        tx, ty = x0+scale*x, y0-scale*y
        p.ax.plot(tx, ty, "D" if name in failed else "o", ms=6,
                  mfc=p.colors[color], mec="white", mew=.75, zorder=4)
        p.text(tx+6, ty-7, name, "object", align="center")
        p.text(158, 60+21*i, name, "object", color)
        p.text(174, 60+21*i, rf"${x}^2+{y}^2={norms[name]}$", "formula", color)
    p.text(8, 155, "Constructed example", "source")
    return {"outside_disk_inside_box": failed, "squared_norms": norms}
