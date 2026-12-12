"""One mark per decoder. No interpolation between observed configurations."""


def draw(p, data):
    rows = data["rows"]
    cap = data["cap_ms"]
    dominated = [name for name, ms, score in rows
                 if any(t <= ms and y >= score and (t < ms or y > score) for _, t, y in rows)]
    winner = max((row for row in rows if row[1] <= cap), key=lambda row: row[2])[0]

    def x(ms):
        return 31 + 20 * ms

    def y(score):
        return 121 - 4 * (score - 68)

    p.ax.axvspan(x(0), x(cap), ymin=47/168, ymax=151/168, fc=p.colors["jade"], alpha=.15)
    for v in (70, 80, 90):
        p.line([(x(0), y(v)), (x(10), y(v))], "grid", .6)
        p.text(24, y(v), str(v), "tick", align="right")
    p.line([(31, 17), (31, 121), (231, 121)], "ink", .75)
    for t in range(0, 11, 2):
        p.text(x(t), 130, str(t), "tick", align="center")
    p.text(131, 143, "Latency (ms)", align="center")
    p.text(31, 9, "Correct / 100")
    p.line([(x(cap), 17), (x(cap), 121)], "anchor", .9, ls="--")
    p.text(x(cap)-5, 26, f"{cap} ms cap", "condition", "anchor", "right")
    for name, ms, score in rows:
        tx, ty = x(ms), y(score)
        shape = "x" if name in dominated else "o"
        color = "focal" if name == winner else "anchor"
        p.ax.plot(tx, ty, shape, color=p.colors[color], ms=5.5, zorder=5)
        if name == winner:
            p.ax.plot(tx, ty, "o", mec=p.colors["ink"], mfc="none", ms=10, mew=.8, zorder=6)
        p.text(tx+8, ty, f"{name} ({score})" if name == winner else name, "object", color)
    p.text(8, 158, "Synthetic", "source")
    p.text(75, 158, "×  Dominated", "legend")
    p.ax.plot(147, 158, "o", ms=8, mfc="none", mec=p.colors["ink"])
    p.text(155, 158, "Best within budget", "legend")
    return {"dominated": dominated, "winner": winner}
