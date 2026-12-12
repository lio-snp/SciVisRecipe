"""A matrix and its bipartite view share labels but have different index orders."""
from matplotlib.patches import Rectangle


def draw(p, data):
    senders, receivers = data["columns_send"], data["rows_receive"]
    receive, send = data["selected"]
    p.text(66, 11, "Sender", "condition", align="center")
    p.text(11, 66, "Receiver", "condition", align="center", rotation=90)
    p.text(143, 11, "Input", "condition", align="center")
    p.text(222, 11, "Receiver", "condition", align="center")
    for j, label in enumerate(senders):
        p.text(46+20*j, 25, label, "object", align="center")
        p.text(156, 39+27*j, f"{label} = {data['input'][label]}", "object", align="right")
    terms = {}
    for i, dest in enumerate(receivers):
        p.text(26, 45+20*i, dest, "object", align="center")
        p.text(222, 39+27*i, dest, "object", align="center")
        for j, origin in enumerate(senders):
            x, y = 46+20*j, 45+20*i
            weight = data["weights"][i][j]
            selected = (dest, origin) == (receive, send)
            fill = "focal" if selected else "paper" if weight else "white"
            p.ax.add_patch(Rectangle((x-10, y-10), 20, 20, fc=p.colors[fill],
                                     ec=p.colors["grid"], lw=.7))
            p.text(x, y, str(weight), "object", "white" if selected else "ink", "center")
            if weight:
                offset = (4 if selected else -4) if dest == receive else 0
                p.connector((161, 39+27*j), (213, 39+27*i+offset), "transform",
                            "focal" if selected else "anchor", 1.9 if selected else .85)
                terms[dest, origin] = weight*data["input"][origin]
    selected_w = data["weights"][receivers.index(receive)][senders.index(send)]
    value = terms[receive, send]
    total = sum(v for (target, _), v in terms.items() if target == receive)
    expr = rf"$W_{{{receive}{send}}} x_{send} = {selected_w} \times {data['input'][send]} = {value}$"
    p.text(66, 116, expr, "formula", "focal", "center")
    p.text(185, 116, rf"$y_{receive}={total-value}+{value}={total}$", "formula", align="center")
    p.text(8, 135, "Synthetic weights", "source")
    p.text(240, 135, "Arrows carry weighted inputs", "annotation", align="right")
    return {"message": value, "sum_at_A": total}
