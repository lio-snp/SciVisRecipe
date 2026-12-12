"""Exact geometric graph on a constructed set of patch centers, in metres."""
from itertools import combinations
from math import sqrt

POINTS = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWX", [
    (0, 330), (140, 330), (180, 440), (275, 470), (360, 400), (260, 348),
    (335, 280), (150, 210), (235, 135), (350, 160), (425, 240), (520, 300),
    (760, 300), (852, 363), (873, 250), (962, 290), (1002, 408), (951, 486),
    (1054, 555), (1144, 465), (1125, 346), (1077, 235), (1195, 200), (1255, 310)
]))


def distance2(a, b):
    return sum((x-y)**2 for x, y in zip(POINTS[a], POINTS[b]))


PAIRS = sorted((distance2(a, b), a, b) for a, b in combinations(POINTS, 2))


def graph(limit2):
    """Include all tied edges at once. Squared distances keep event tests exact."""
    neighbors = {a: set() for a in POINTS}
    edges = []
    for d2, a, b in PAIRS:
        if d2 > limit2:
            break
        edges.append((a, b))
        neighbors[a].add(b)
        neighbors[b].add(a)
    components = []
    unseen = set(POINTS)
    for a in POINTS:
        if a not in unseen:
            continue
        stack, group = [a], set()
        while stack:
            b = stack.pop()
            if b in unseen:
                unseen.remove(b)
                group.add(b)
                stack.extend(neighbors[b])
        components.append(''.join(sorted(group)))
    return edges, components


def sweep():
    """Return only changing counts after checking each distinct event up to connection."""
    events = []
    for d2 in [0] + sorted({p[0] for p in PAIRS}):
        _, groups = graph(d2)
        counts = (sum(len(g) == 1 for g in groups), len(groups))
        if not events or counts != events[-1][1:]:
            events.append((d2, *counts))
        if len(groups) == 1:
            break
    return events


if __name__ == "__main__":
    for d2, isolated, total in sweep():
        print(f"{sqrt(d2):7.2f} m   {isolated:2} isolated   {total:2} components   {graph(d2)[1]}")


def thresholds():
    events = sweep()
    local = next(d for d, i, _ in events if not i)
    global_ = events[-1][0]
    # This specimen has whole-metre events. Never round a new event to a different graph.
    if not all(sqrt(d).is_integer() for d in (local, global_)):
        raise ValueError("Recompose the event labels for non-integer thresholds")
    return int(sqrt(local)), int(sqrt(global_))


def network(page, origin, scale, radius, *, focus=True, draft=False):
    """Use the same isotropic transform for patch centers and half-range disks."""
    from matplotlib.patches import Circle

    local, full = thresholds()
    xy = {k: (origin[0]+scale*x, origin[1]-scale*y) for k, (x, y) in POINTS.items()}
    edges, groups = graph(radius**2)
    for x, y in xy.values():
        page.ax.add_patch(Circle((x, y), radius*scale/2, fc=page.colors["jade"],
                                 ec="none", alpha=.17, zorder=0))
    for a, b in edges:
        page.line([xy[a], xy[b]], "anchor", 1.05 if focus else .62, alpha=.72 if focus else .46)
    if ("A", "B") in edges:
        page.line([xy["A"], xy["B"]], "anchor", 2)
    linked = ("L", "M") in edges
    page.line([xy["L"], xy["M"]], "focal", 1.65, ls="-" if linked else (0, (3, 2)))
    for name, (x, y) in xy.items():
        color = "focal" if name in "LM" else "anchor"
        page.ax.plot(x, y, "o", ms=6 if focus else 4.5, mfc=page.colors[color],
                     mec="white", mew=.75, zorder=5)
        if name in "ABLM":
            # Label B to the left of the outgoing southward edge.
            offset = -7 if name == "B" and not draft else 0
            page.text(x+offset, y+10, name, "symbol", color, "center")
    center = (xy["L"][0]+xy["M"][0])/2
    if focus:
        page.text(center, xy["L"][1]-12, f"{full} m", "formula", "focal", "center")
        if not draft:
            page.text(center, xy["L"][1]+23, "Link absent", "annotation", "focal", "center")
        page.text(sum(xy[n][0] for n in "AB")/2, xy["A"][1]-12,
                  f"{local} m", "annotation", "anchor", "center")
    return len(groups)


def event_plot(page, local, full):
    """Magnify the two final events, including their left and right limits."""
    lo, hi = 128, 264

    def x(r):
        return 337 + (r-lo)*158/(hi-lo)

    def y(n):
        return 151-29*n

    page.ax.axvspan(x(local), x(full), ymin=37/192, ymax=143/192,
                    color=page.colors["warm_sand"], alpha=.21, lw=0)
    for n in range(4):
        page.line([(x(lo), y(n)), (x(hi), y(n))], "grid", .55)
        page.text(328, y(n), str(n), "tick", "slate", "right")
    mid = (local+full)/2
    for r in [local, mid, full]:
        page.line([(x(r), 154), (x(r), 157)], "slate", .6)
        page.text(x(r), 164, f"{r:g}", "axis_label", "ink", "center")

    events = sweep()
    initial = [e for e in events if e[0] <= lo**2][-1]
    visible = [(sqrt(d2), i, k) for d2, i, k in events if lo**2 < d2 <= hi**2]
    rows = [(lo, *initial[1:]), *visible, (hi, *visible[-1][1:])]
    for idx, color in [(2, "ink"), (1, "anchor")]:
        for before, after in zip(rows, rows[1:]):
            page.line([(x(before[0]), y(before[idx])), (x(after[0]), y(before[idx]))],
                      color, 1.45 if idx == 2 else 1.1)
            if before[idx] == after[idx]:
                continue
            at = x(after[0])
            accent = "focal" if after[0] == full else color
            page.line([(at, y(before[idx])), (at, y(after[idx]))], accent, .85)
            for row, filled in [(before, False), (after, True)]:
                page.ax.plot(at, y(row[idx]), "o" if idx == 2 else "s", ms=4.6, mec=page.colors[accent],
                             mew=.95, mfc=page.colors[accent] if filled else "white", zorder=5)
    if page.spec["text"] == "original":
        page.text(x(mid), 28, "Neighbors without connectivity", "annotation", "slate", "center")

    page.text(x(mid), 40, rf"${local}\leq r < {full}$ m", "formula", "ink", "center")
    page.text(x(mid), y(2)-9, "2 components", "axis_label", "ink", "center")
    page.text(x(mid), y(0)-9, "0 isolated patches", "axis_label", "anchor", "center")
    page.text(x(local)+6, y(.72), "A–B", "annotation", "anchor")
    event = "L–M" if page.spec["text"] == "original" else f"L–M connects at {full} m"
    page.text(x(full)-6, y(1.53), event, "annotation", "focal", "right")
    page.text(x(mid), 181, r"Link range $r$ (m)", "axis_label", "ink", "center")


def draw(Page, design):
    page = Page(192)
    local, full = thresholds()
    original = design["text"] == "original"
    if original:
        page.text(10, 12, f"Every patch has a neighbor at {local} m", "panel_title")
        page.text(10, 28, "24 synthetic patches", "annotation", "slate")
    else:
        if design["text"] == "standalone":
            page.text(10, 9, "Every patch has a neighbor, yet two groups remain", "conclusion")
        page.text(10, 23, rf"$r={local}$ m", "condition")
        page.text(64, 23, "24 synthetic patches", "source")
    network(page, (22, 161), .208, local)
    page.line([(10, 147), (51.6, 147)], "ink", 1.25)
    page.text(30.8, 156, "200 m", "tick", "ink", "center")
    page.text(165, 151, "Two groups of 12", "axis_label", "anchor", "center")
    page.text(10, 179, r"Solid links  $d_{ij}\leq r$     ·     disks of radius $r/2$", "axis_label")
    if original:
        page.text(317, 12, f"The network connects at {full} m", "panel_title")
    event_plot(page, local, full)
    return page
