"""The bypass persists when a gate is clamped."""


def draw(p, data):
    u = data["u"]
    ys = []
    p.text(126, 12, "Clamping the gate leaves a direct path", "conclusion", align="center")
    for i, g in enumerate((2*u, data["do_g"])):
        ys.append(u+g)
        y = 51 + 46*i
        p.text(8, y, "Rule" if i == 0 else "Clamp", "condition")
        p.text(58, y, rf"$u={u}$", "formula", align="center")
        if i == 0:
            p.connector((77, y), (101, y), "transform", "anchor")
            label = rf"$g=2u={g}$"
        else:
            p.line([(87, y-4), (94, y+4)], "focal", 1.3)
            p.line([(87, y+4), (94, y-4)], "focal", 1.3)
            label = rf"$\mathrm{{do}}(g={g})$"
        p.text(134, y, label, "formula", "focal" if i else "anchor", "center")
        p.connector((167, y), (193, y), "transform", "anchor")
        p.text(217, y, rf"$y={ys[-1]}$", "formula", align="center")
        p.line([(58, y-9), (58, y-20), (217, y-20)], "ink", .95)
        p.connector((217, y-20), (217, y-8), "transform", "ink", .95)
    p.text(8, 122, "Toy structural model", "source")
    p.text(117, 122, "$y=u+g$", "formula", align="center")
    p.text(244, 122, "× removed dependency", "legend", align="right")
    return {"outputs": ys}
