"""Bind two synthetic examples to actual values after generic composition selection."""
import math
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .library import load
else:
    from library import load


def finite(values):
    if any(type(v) not in (int, float) or not math.isfinite(v) for v in values):
        raise ValueError("Expected finite numeric values.")


def clock(data):
    times, interior, models = data["report_times"], data["interior_times"], data["models"]
    if (data["trajectory"] != "piecewise_linear" or len(models) != 2
            or len(times) < 3 or len(interior) != len(times) - 1):
        raise ValueError("Supply two piecewise linear estimates with an interior sample in every gap.")
    finite(times)
    gaps = [b - a for a, b in zip(times, times[1:])]
    if all(math.isclose(d, gaps[0]) for d in gaps):
        raise ValueError("This comparison requires irregular intervals.")
    for a, b, inside in zip(times, times[1:], interior):
        finite(inside)
        knots = [a, *inside, b]
        if not inside or any(x >= y for x, y in zip(knots, knots[1:])):
            raise ValueError("Each gap needs strictly ordered interior times.")
    labels = [data["time_unit"], data["state_unit"], *(m["name"] for m in models)]
    if (any(not isinstance(s, str) or not s.strip() for s in labels)
            or models[0]["name"] == models[1]["name"]):
        raise ValueError("Supply units and distinct model names.")
    held = []
    for model in models:
        pre, post, inside = model["before"], model["after"], model["inside"]
        if len(pre) != len(times) or len(post) != len(times) or len(inside) != len(interior):
            raise ValueError("Each model needs both sides of every report and all intervals.")
        finite([*pre, *post])
        for xs, ys in zip(interior, inside):
            if len(xs) != len(ys):
                raise ValueError("Missing within-interval state.")
            finite(ys)
        held.append(all(y == post[i] for i, ys in enumerate(inside) for y in [*ys, pre[i+1]]))
    if (sum(held) != 1 or models[0]["after"] != models[1]["after"]
            or len(set(models[0]["after"])) < 2):
        raise ValueError("Compare one hold against one moving estimate with matching, varying reports.")
    return data


def coupling(data):
    pilot, received, x = data["pilot_in"], data["pilot_out"], data["signal_in"]
    a, b = data["gain_slope"], data["offset_slope"]
    finite([pilot, received, x, a, b])
    if pilot != received or data["order"] != ["multiply", "add"]:
        raise ValueError("Require an unchanged pilot and multiplication before addition.")

    def settings(p):
        return 1 + a * p, b * p

    gain, offset = settings(pilot)
    if gain <= 0 or gain == 1 or offset == 0:
        raise ValueError("Require a positive non-unit gain and nonzero offset for this contrast.")
    scaled = gain * x
    y = scaled + offset
    inverse_gain, inverse_offset = settings(received)
    centered = y - inverse_offset
    recovered = centered / inverse_gain
    finite([gain, offset, scaled, y, centered, recovered])
    if not math.isclose(x, recovered, rel_tol=1e-12):
        raise ValueError("The supplied precision cannot preserve the input.")
    return dict(data, gain=gain, offset=offset, scaled=scaled, signal_out=y,
                inverse_gain=inverse_gain, inverse_offset=inverse_offset,
                centered=centered, recovered=recovered)


def bind(task, candidates):
    """Return a compatible placed view or abstain. Do not alter eligibility or scores."""
    spec = task["presentation"]
    if (task["evidence"] != "synthetic" or spec["placement"] != "single"
            or "vector" not in spec["materials"]):
        return None
    ids = {c["id"] for c in candidates}
    if (task["position"] == "introduction" and task["relation"] == "state_change"
            and task["role"] == "compare_alternatives" and "time-alignment" in ids
            and {"event", "state"} <= set(task["objects"]) and "values" in task["inputs"]):
        key, via, compute = "event-clock", "time-alignment", clock
        needed = {"report_times", "pre_report", "post_report", "between_report_states"}
        parts, devices = ["trajectory", "event-train"], ["event-alignment", "states"]
    elif (task["position"] == "method" and task["relation"] == "dependence"
          and task["role"] == "explain_mechanism" and "typed-flow" in ids
          and "representation" in task["objects"] and "id_map" in task["inputs"]):
        key, via, compute = "reverse-coupling", "typed-flow", coupling
        needed = {"channel_identity", "gain_from_pilot", "offset_from_pilot", "operation_order"}
        parts, devices = ["operation", "edges"], ["branch-expansion"]
    else:
        return None
    missing = needed - set(spec.get("observables", []))
    if missing:
        raise ValueError("Missing observables: " + ", ".join(sorted(missing)))
    try:
        bound = compute(spec["samples"])
    except (KeyError, TypeError, OverflowError, IndexError) as error:
        raise ValueError(f"Incomplete or invalid samples ({error}).") from error
    index = load("relationships")
    example, decision = index["examples"][key], index["decisions"][key]
    return dict(view=key, version=key + "@1", via=via, binding=bound,
                expand=decision["problem"], loss=decision["breaks"], checks=[decision["requires"]],
                example=example["image"], references=[example["reference"]],
                layers=dict(L1=["academic"], L2=parts, L3=devices, L4=[via]))
