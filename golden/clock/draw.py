"""Match channels by instrument time while preserving gaps."""
from matplotlib.patches import Rectangle


def draw(p, data):
    times = data["seconds"]
    limit = data["threshold_V"]
    alarms = []
    for i, channel in enumerate(("A", "B")):
        base = 68 + 69*i
        p.text(7, base-29, channel, "condition")
        for v in (0, limit, 9):
            p.text(28, base-5*v, str(v), "tick", align="right")
        p.line([(35, base-48), (35, base), (237, base)], "ink", .65)
        p.line([(35, base-5*limit), (237, base-5*limit)], "slate", .8, ls="--")
        for t, v in zip(times, data[channel]):
            x = 42 + 27*t
            if v is None:
                p.ax.add_patch(Rectangle((x-13.5, base-48), 27, 47.5,
                                         fc=p.colors["grid"], ec="none", zorder=3))
                continue
            p.ax.plot(x, base-5*v, "o", ms=4, color=p.colors["ink"], zorder=5)
            if v >= limit and len(alarms) == i:
                alarms.append(t)
                p.ax.plot(x, base-5*v, "o", ms=10, mfc="none", mec=p.colors["ink"], zorder=6)
                p.text(x, base-5*v-12, f"{t} s", "annotation", align="center")
        if i:
            p.text(136.5, base-22, "No record", "annotation", align="center")
    for t in times:
        p.text(42+27*t, 146, str(t), "tick", align="center")
    p.text(7, 9, "Signal (V)")
    p.ax.plot(108, 9, "o", ms=8, mfc="none", mec=p.colors["ink"])
    p.text(117, 9, f"First recorded sample ≥ {limit} V", "condition")
    p.text(136, 158, "Elapsed time (s)", align="center")
    p.text(7, 171, "Synthetic   /   1 Hz sampling", "source")
    return {"first_recorded_s": alarms}
