"""One constructed population, three views. Positions are (e_12, e_6)."""
import numpy as np
from matplotlib.patches import Circle

SCALE = 1.15


def population():
    rng = np.random.default_rng(730)
    # Preassign the two regimes. Space the constructed points for legibility.
    special = [(0.24, 1.04), (1.07, 0.10)]
    tail = [(-.58, .53), (.22, .67), (.56, -.55), (.78, .34), (-.27, -.51),
            (.59, .89), (.86, .65), (1.01, .37)] + special
    common = [(-1.07, .16), (-.84, -.69), (.15, -1.08), (.94, -.54), (-.47, .98)]
    while len(common) < 90:
        point = rng.normal(0, .43, 2)
        if np.linalg.norm(point) < .94 and min(abs(point)) > .035 and min(
                np.linalg.norm(np.array(tail + common) - point, axis=1)) > .082:
            common.insert(0, point)
    return np.array(common + tail)


def traces(points):
    t = np.arange(1, 13)
    forecast = .12 * np.sin(t * .84) + .028 * t
    # Interpolate through both displayed errors, including the small second offset.
    spike, drift = points[-2:]
    residuals = [np.interp(t, [1, 4, 5, 6, 7, 9, 12], [0, .05, .08, spike[1], .02, .01, spike[0]]),
                 np.interp(t, [1, 4, 6, 12], [0, -.03, drift[1], drift[0]])]
    return forecast, forecast + np.array(residuals)


def draw(Page, design):
    p = Page(288)
    c = design["colors"]
    points = population()
    hit = np.linalg.norm(points, axis=1) <= 1
    forecast, actual = traces(points)
    center = np.array([153, 140])
    radius = 96
    xy = center + points * [radius, -radius]
    original = design["text"] == "original"
    label = "panel_title" if original else "object"
    p.text(12, 12, "Forecast errors", label)
    formula_x = 88 if design["mathtext"] == "dejavusans" else 102
    p.text(formula_x, 12, r"$e_t=y_t-\hat{y}_t$", "formula")
    p.text(285, 12, "100 synthetic cases", "annotation" if original else "source", "slate", "right")
    for scale, fill, style in [(SCALE, "added_region", "extension"), (1, "base", "boundary")]:
        f, s = design["fills"][fill], design["strokes"][style]
        p.ax.add_patch(Circle(center, radius*scale, color="white"))
        p.ax.add_patch(Circle(center, radius*scale, color=c[f["color"]], alpha=f["opacity"]))
        p.ax.add_patch(Circle(center, radius*scale, fill=False, edgecolor=c[s["color"]],
                              lw=s["width_pt"], ls=(0, s["dash_pt"]) if s["dash_pt"] else "-"))
    p.connector((29, 140), (278, 140), "axis", "slate", .65)
    p.connector((153, 260), (153, 22), "axis", "slate", .65)
    p.text(282, 139, r"$e_{12}$", "formula")
    p.text(156, 18, r"$e_6$", "formula")

    def marker(i, x, y, size):
        p.marker(x, y, "routine" if i < 90 else "tail", "covered" if hit[i] else "missed", size)

    for i, (x, y) in enumerate(xy):
        marker(i, x, y, 4 if i < 90 else 5.2)
    p.text(9, 48, "Original", color="anchor")
    p.text(9, 61, r"$r=1$", "formula", "anchor")
    p.line([(47, 49), (78, 49), (97, 62)], "anchor")
    p.text(9, 229, "Expanded", color="focal")
    p.text(9, 242, f"$r={SCALE}$", "formula", "focal")
    p.line([(56, 227), (69, 227), (77, 220)], "focal")
    p.line([(217, 221), (245, 256), (245, 264)], "focal")
    area = rf"Added area   ${SCALE}^2-1={(SCALE**2 - 1)*100:.2f}\%$"
    p.text(248, 274, area, "formula", "focal", "right")

    p.line([(316, 12), (333, 12)], width=1.1, ls=(0, (4, 2)))
    p.text(337, 12, "Forecast", "legend")
    p.line([(399, 12), (416, 12)], "focal", 1.4)
    p.text(420, 12, "Realization", "legend")
    times = np.linspace(317, 492, 12)
    for j, (name, top) in enumerate([("Spike", 35), ("Drift", 110)]):
        i = 98 + j
        x, y = xy[i]
        p.connector((x, y), (314, top), "correspondence", "focal", .8, via=[(289, top)])
        marker(i, 318, top, 5.2)
        p.text(327, top, name, label, "focal")
        p.text(492, top, r"$(e_{12},e_6)=$" + f" ({points[i,0]:.2f}, {points[i,1]:.2f})",
               "annotation", align="right")
        base = top + 47
        for k in [5, 11]:
            p.line([(times[k], base-42), (times[k], base+3)], "grid")
            p.text(times[k], base+10, str(k+1), "tick", "slate", "center")
        p.text(times[0], base+10, "Horizon", "annotation", "slate")
        p.ax.fill_between(times, base-28*actual[j], base-28*forecast, color=c["warm_sand"], alpha=design["fills"]["added_region"]["opacity"])
        p.line(zip(times, base-28*actual[j]), "focal", 1.55)
        p.line(zip(times, base-28*forecast), width=1.1, ls=(0, (4, 2)))
        for k in [5, 11]:
            p.ax.plot(times[k], base-28*actual[j,k], "o", ms=3.7, color=c["focal"])
    p.line([(313, 182), (494, 182)], "grid")
    if design["text"] == "standalone":
        p.text(314, 196, "Half the tail falls outside", "conclusion")
        p.text(493, 196, f"{hit.sum()}/100 inside", "annotation", align="right")
    else:
        p.text(314, 196, "Inside original set", label)
        p.text(493, 196, f"{hit.sum()} / 100", label, align="right")
    for i in range(100):
        marker(i, 318+8.8*(i//5)+(6 if i >= 90 else 0), 211+8.2*(i%5), 4.1)
    p.text(314, 258, f"Routine  {hit[:90].sum()}/90 ({hit[:90].mean():.0%})", color="anchor")
    p.text(493, 258, f"Tail  {hit[90:].sum()}/10 ({hit[90:].mean():.0%})", color="focal", align="right")
    p.text(314, 275, "Filled = inside     Open = missed", "annotation", "slate")
    return p
