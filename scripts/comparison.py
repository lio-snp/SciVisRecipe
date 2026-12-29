"""Evidence and reading gates for structured body comparisons, after ordinary eligibility."""

import re
from math import isclose, isfinite
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import reuse
    from .library import applied_studies, load
    from .lineage import feedback_for
else:
    import reuse
    from library import applied_studies, load
    from lineage import feedback_for

VIEWS = load("comparisons")
AUTOMATIC = {"absolute-series", "stage-levels", "signed-steps", "ratio-series", "interval-rows",
             "prediction-bands", "rolling-pair", "selection-scope", "event-response", "nested-rates"}
INPUTS = {"eligibility_flags", "reference_ids", "native_values"}
READS = {
    "fixed": {"identity", "absolute", "magnitude"},
    "ordered": {"order", "identity", "trend"},
    "paired": {"identity", "sign", "magnitude"},
    "contribution": {"order", "identity", "sign", "contribution", "denominator"},
    "uncertainty": {"identity", "spread", "absolute"},
    "eligibility": {"order", "identity", "eligibility"},
    "local": {"order", "identity", "trend", "local"},
    "exact": {"identity", "exact"},
    "distribution": {"identity", "distribution", "absolute"},
}
DUTIES = {"overview", "main_results", "ablation", "robustness", "diagnostics", "case", "theory"}


def examples(c):
    """Retrieve neighboring paper roles. Cross-duty matches are explicitly partial."""
    rows = []
    for paper, record in load("paper_roles").items():
        for item in record["items"]:
            if c["question"] not in item["questions"] and item["duty"] != c["duty"]:
                continue
            matches = [
                dim
                for dim in ("subfield", "duty", "structure")
                if c.get(dim) == (record if dim == "subfield" else item).get(dim)
            ]
            if c["question"] in item["questions"]:
                matches.append("question")
            rows.append(
                dict(
                    paper=paper,
                    url=record["url"],
                    matches=matches,
                    scope="question match" if "question" in matches else "duty only",
                    **item,
                )
            )
    return sorted(rows, key=lambda row: ("question" not in row["matches"], -len(row["matches"])))


def predictive(c):
    """A set of possible observations at a time is distinct from dispersion over runs."""
    label = " ".join(c["uncertainty"].casefold().replace("-", " ").replace("_", " ").split())
    return label in {"预测带", "预测区间"} or bool(
        re.fullmatch(r"(prediction|predictive|forecast) (band|interval)s?", label)
    )


def required(c):
    if not isinstance(c, dict):
        raise ValueError("Supply a structured comparison")
    if "lesson" in c:
        raise ValueError("The library binds a lesson after checking the comparison.")
    for name in (
        "duty question variable axis pairing metric unit direction measure transform "
        "method eligibility uncertainty missing facets structure subfield"
    ).split():
        if not isinstance(c.get(name), str) or not c[name].strip():
            raise ValueError(f"Specify comparison.{name}")
    q = c["question"]
    if q not in READS or c["duty"] not in DUTIES:
        raise ValueError("Unknown reading question or paper duty")
    if c["measure"] not in ("ratio", "difference", "absolute", "contribution", "status"):
        raise ValueError("Identify the scale used for reading")
    if c["transform"] not in ("native", "root") or c["direction"] not in ("lower", "higher", "target"):
        raise ValueError("Declare transform and better direction")
    ref = c.get("reference")
    if (
        not isinstance(ref, dict)
        or ref.get("kind") not in ("fixed", "changing", "none")
        or not isinstance(ref.get("name"), str)
        or not ref["name"].strip()
    ):
        raise ValueError("Declare the reference and whether its identity changes")
    if c["measure"] in ("ratio", "difference", "contribution") and ref["kind"] == "none":
        raise ValueError("Effects need an explicit reference")
    if not isinstance(c.get("precision"), int) or not 0 <= c["precision"] <= 12:
        raise ValueError("Declare reported decimal precision")
    ids = c.get("identity")
    if (
        not isinstance(ids, dict)
        or c["method"] not in ids
        or not all(isinstance(v, str) and re.fullmatch("#[0-9a-fA-F]{6}", v) for v in ids.values())
    ):
        raise ValueError("Supply paper-wide method colors including the focal method")
    must = c.get("must")
    if not isinstance(must, list) or not must or not all(isinstance(m, str) for m in must):
        raise ValueError("List the information a reader must recover")
    if c.get("current") and c["current"] not in VIEWS:
        raise ValueError("Unknown prior encoding")
    base = READS[q]
    if q == "uncertainty" and predictive(c):
        base = base - {"spread"}
    needs = base | set(must)
    if "reading" in c:
        r = c["reading"]
        if not isinstance(r, dict) or any(
            not isinstance(r.get(k), str) or not r[k].strip() for k in ("first", "caption", "verify")
        ):
            raise ValueError("State the first reading, neighboring caption and verification duty")
        if not isinstance(r.get("panel_header", False), bool):
            raise ValueError("Set reading.panel_header to true or false.")
        if not isinstance(r.get("observed_support", False), bool):
            raise ValueError("Set reading.observed_support to true or false.")
        if not isinstance(r.get("own_best", False), bool):
            raise ValueError("Set reading.own_best to true or false.")
        if r.get("own_best"):
            needs.add("own_best")
        if r.get("observed_support"):
            needs.add("observed_support")
        for channel in ("primary", "local", "table"):
            if not isinstance(r.get(channel, []), list) or not all(
                isinstance(v, str) for v in r.get(channel, [])
            ):
                raise ValueError(f"List reading.{channel} requirements")
        if not r.get("primary"):
            raise ValueError("Specify what must be directly visible")
        needs |= set(r["primary"] + r.get("local", []) + r.get("table", []))
    if c["measure"] == "absolute" and "reading" not in c:
        needs.add("absolute")
    if c["measure"] == "status":
        needs.add("eligibility")
    if c["measure"] in ("ratio", "difference", "contribution"):
        needs.add("magnitude")
        if "reading" not in c or c["measure"] == "contribution":
            needs.add(c["measure"])
    if c["eligibility"] != "none":
        needs.add("eligibility")
    if predictive(c):
        needs.add("prediction")
        if "window" in c:
            needs.update({"rolling_coverage", "rolling_width"})
    elif c["uncertainty"] != "none":
        needs.add("spread")
    if ref["kind"] == "changing":
        needs.add("reference")
    return needs


def recipe(c, mark, row):
    """A concrete drawing handoff. The associated pattern still supplies layout and type."""
    x, y = c["axis"], c["metric"] + " (" + c["unit"] + ")"
    if mark == "signed-steps":
        x, y = "Savings (% of initial " + c["metric"].lower() + ")", c["facets"]
    elif mark == "stage-levels":
        y = "Remaining " + c["metric"].lower() + " (% of initial)"
    elif mark == "absolute-series" and c["transform"] == "root":
        y = c.get("ylabel", "Root scale of " + c["metric"].lower())
    elif mark == "ratio-series":
        y = c["metric"] + " ratio"
    elif mark in ("paired-change", "difference-series"):
        ref = c["reference"]["name"]
        effect = (
            f"{c['method']} / {ref} (parity = 1)"
            if c["measure"] == "ratio"
            else f"{c['method']} − {ref} ({c['unit']}, parity = 0)"
        )
        x, y = (effect, c["pairing"]) if mark == "paired-change" else (x, effect)
    elif mark == "empirical-cdf":
        x, y = y, "Fraction at or below threshold"
    elif mark == "lookup":
        x, y = f"{c['metric']} ({c['unit']}) by {x}", f"Method within {c['facets']}"
    elif mark == "nested-rates":
        x, y = y, c["facets"]
    elif mark in ("interval-rows", "aligned-dots"):
        x, y = y, "Method"
    elif mark in ("support-map", "direction-grid", "winner-grid"):
        y = c["facets"]
    if mark in ("ratio-series", "difference-series"):
        support = "Align support to x. Mark each comparator and break at switches and gaps."
    elif c["eligibility"] != "none":
        support = "Separate pass, fail and missing at each condition. Exclude unsupported effects."
    else:
        support = "No qualification filter."
    return dict(
        c,
        mark=mark,
        graphic=row["graphic"],
        x=x,
        y=y,
        support=support,
        annotations=c.get("annotations", []),
        table="Keep unrounded operands, units, method IDs, "
        "eligibility and missing reasons in the companion table.",
        binding="Native operands only. Never divide plotted roots. Facet incompatible units.",
    )


def valid_settings(settings):
    """Check each population's declared measurements before accepting a complete grid."""
    return isinstance(settings, dict) and bool(settings) and all(
        isinstance(facet, str) and facet.strip()
        and isinstance(xs, list) and len(xs) >= 2
        and all(type(x) in (float, int) and isfinite(x) for x in xs)
        and all(a < b for a, b in zip(xs, xs[1:]))
        for facet, xs in settings.items()
    )


def checkpoint_issues(c, methods):
    """An iteration indexes the same saved state on both sample groups."""
    settings = c.get("settings")
    if (not valid_settings(settings) or set(settings) != {"held_out", "fitting"}
            or settings["held_out"] != settings["fitting"]
            or len(settings["held_out"]) < 3 or settings["held_out"][0] <= 0):
        return ["Match both groups on at least three positive, increasing checkpoints."]
    if (len(methods) != 2 or len({c["identity"][m].lower() for m in methods}) != 2
            or c["variable"] != "iteration" or c["question"] != "ordered"
            or c["measure"] != "absolute" or c["transform"] != "native" or c["direction"] != "lower"
            or c["reference"]["kind"] != "none" or c["pairing"] == "none"
            or c["eligibility"] != "none" or c["uncertainty"] != "none" or c.get("annotations")
            or not {"held_out", "fitting"} <= set(c["reading"]["primary"])):
        return ["Compare two distinct conditions using native errors on fitting and held-out samples."]
    return []


def reference_issues(c, methods, settings):
    """Each predeclared setting belongs to a method, independent of its measured response."""
    ref = c.get("reference_settings")
    if (not isinstance(ref, dict) or ref.get("predeclared") is not True
            or not isinstance(ref.get("source"), str)
            or ref["source"].strip().casefold() in {"", "unknown", "none", "n/a"}):
        return ["Provide predeclared settings and their independent source."]
    values = ref.get("values")
    if (not isinstance(values, dict) or set(values) != set(methods)
            or any(type(x) not in (float, int) or not isfinite(x)
                   or any(x not in grid for grid in settings.values()) for x in values.values())):
        return ["Supply one measured reference setting per method in every population."]
    if c["direction"] not in ("higher", "lower"):
        return ["State whether higher or lower values are better within each method."]
    return []


def event_issues(c):
    """A response cannot supply its own stimulus clock."""
    event = c.get("event")
    if (not isinstance(event, dict) or event.get("independent") is not True
            or not all(isinstance(event.get(k), str) and event[k].strip().casefold()
                       not in {"", "unknown", "none", "n/a"} for k in ("source", "unit"))):
        return ["Supply the independent event schedule, provenance and time unit."]
    start, stop = event.get("onset"), event.get("stop")
    settings = c.get("settings")
    if (not valid_settings(settings) or len(settings) != 1
            or start is None or stop is None
            or not all(type(t) in (int, float) and isfinite(t) for t in (start, stop))):
        return ["Declare one sample schedule, onset and exclusive stop."]
    xs = next(iter(settings.values()))
    if not (start in xs and stop in xs and xs[0] < start < stop < xs[-1]):
        return ["Align both event boundaries with samples and retain pre-event and recovery observations."]
    if not all(isclose(b - a, xs[1] - xs[0], rel_tol=1e-8) for a, b in zip(xs, xs[1:])):
        return ["Use a regular sampling grid."]
    methods = c.get("methods")
    if (not isinstance(methods, list) or len(methods) != 2
            or not all(isinstance(m, str) and m.strip() and m.casefold() != "observed" for m in methods)
            or len(set(methods)) != 2 or set(methods) != c["identity"].keys()):
        return ["Name two predictions separately from the observed response."]
    if (c["duty"] != "ablation" or c["variable"] != "time" or c["pairing"] == "none"
            or c["measure"] != "absolute" or c["transform"] != "native" or c["direction"] != "target"
            or c["reference"]["kind"] != "none" or c["eligibility"] != "none"
            or c["uncertainty"] != "none" or c.get("annotations")
            or not {"tracking", "event_timing", "recovery"} <= set(c["reading"]["primary"])):
        return ["Use a paired native ablation with observed tracking, event timing and recovery."]
    return []


def scope_issues(c):
    """Bind every fixed run to a declared pool before looking at its scores."""
    methods, pools, fixed = c.get("methods"), c.get("configurations"), c.get("fixed")
    if (not isinstance(methods, list) or len(methods) != 2
            or not all(isinstance(m, str) and m.strip() for m in methods)
            or len(set(methods)) != 2 or c["method"] not in methods
            or not set(methods) <= c["identity"].keys()
            or not isinstance(pools, dict) or not isinstance(fixed, dict)
            or set(methods) != pools.keys() or pools.keys() != fixed.keys()):
        return ["Declare two named families with their pools and preselected members."]
    if any(not isinstance(group, list) or not 1 <= len(group) <= 3
           or not all(isinstance(k, str) and k.strip() and "|" not in k for k in group)
           or len(group) != len(set(group)) or fixed[m] not in group
           for m, group in pools.items()) or all(len(group) == 1 for group in pools.values()):
        return ["List one to three distinct choices per family, including the fixed member and at least one alternative overall."]
    settings = c.get("settings")
    if (not valid_settings(settings) or len(settings) != 1
            or not 3 <= len(next(iter(settings.values()))) <= 10):
        return ["Declare one matched schedule of three to ten measured settings."]
    if (c["measure"] != "absolute" or c["direction"] == "target" or c["transform"] != "native"
            or c["reference"]["kind"] != "none" or c["pairing"] == "none"
            or c["uncertainty"] != "none" or c.get("annotations")):
        return ["Use paired native values with an explicit higher or lower direction."]
    reading = c["reading"]
    if not ({"pointwise_best", "fixed_runs"} <= set(reading["primary"])
            and "winner_ids" in reading.get("table", []) and reading.get("locator")):
        return ["Specify both choice rules and a keyed lookup of the winning configurations."]
    return []


def nested_issues(c):
    """A joint event is a subset on one population, never a conditional rate."""
    methods, groups, outcomes = c.get("methods"), c.get("populations"), c.get("outcomes")
    if (not isinstance(methods, list) or not 2 <= len(methods) <= 4
            or not all(isinstance(m, str) and m.strip() for m in methods)
            or len(set(methods)) != len(methods) or set(methods) != c["identity"].keys()):
        return ["Name two to four methods in the shared identity key."]
    if (not isinstance(groups, dict) or not groups
            or not all(isinstance(name, str) and name.strip() and isinstance(group, dict)
                       and set(group) == {"id", "total"} and isinstance(group["id"], str)
                       and group["id"].strip().casefold() not in {"", "none", "unknown", "n/a"}
                       and type(group["total"]) is int and group["total"] > 0
                       for name, group in groups.items())
            or len({group["id"].strip() for group in groups.values()}) != len(groups)):
        return ["Declare a distinct sample ID and a positive population size per group."]
    if (not isinstance(outcomes, dict) or set(outcomes) != {"inclusive", "qualified"}
            or not all(isinstance(v, str) and v.strip() for v in outcomes.values())
            or len({v.strip().casefold() for v in outcomes.values()}) != 2):
        return ["Define the inclusive event and the separate qualification."]
    reading = c["reading"]
    if (c["question"] != "fixed" or c["variable"] not in ("category", "fixed")
            or c["pairing"].strip().casefold() in {"none", "unknown", "n/a"}
            or c["unit"] != "%" or c["measure"] != "absolute"
            or c["transform"] != "native" or c["reference"]["kind"] != "none"
            or c["uncertainty"] != "none" or c["eligibility"] != "none" or c.get("annotations")
            or not {"inclusive_rate", "joint_rate"} <= set(reading["primary"])):
        return ["Use complete paired populations for both absolute percentages without filters or intervals."]
    if reading.get("table") and not reading.get("locator"):
        return ["Provide the keyed count table location."]
    return []


def allocate(c, mark, variant, view, shown, needed, issues):
    """Assign readings only to implemented components with a specific join."""
    r = c["reading"]
    local = set(view.get("local", []))
    table = set()
    support = view.get("support", "")
    if mark == "nested-rates":
        issues.extend(nested_issues(c))
        table = {"exact"}
    if mark == "selection-scope":
        issues.extend(scope_issues(c))
        table = {"winner_ids", "exact"}
    if mark == "absolute-series":
        methods = c.get("methods", [])
        if (
            not isinstance(methods, list)
            or not 2 <= len(methods) <= 6
            or not all(isinstance(m, str) and m.strip() for m in methods)
            or len(set(methods)) != len(methods)
            or c["method"] not in methods
            or not set(methods) <= set(c["identity"])
        ):
            issues.append("Declare the complete ordered method key")
            methods = []
        shown |= {"trajectories", "crossings"}
        if view.get("extension") == "paired-error@1":
            issues.extend(checkpoint_issues(c, methods))
            shown.difference_update({"eligibility", "reference"})
            shown.update(local)
            if variant == "by-condition":
                shown.discard("crossings")
        elif "settings" in c or variant == "sampled":
            settings = c.get("settings")
            if not valid_settings(settings):
                issues.append("Declare increasing measured settings for each population.")
            elif variant == "sampled":
                if not all(3 <= len(xs) <= 9 for xs in settings.values()):
                    issues.append("Use a short sweep of three to nine settings per population.")
                if (len(methods) != 2 or c["measure"] != "absolute" or c["transform"] != "native"
                        or c["reference"]["kind"] != "none" or c["eligibility"] != "none"
                        or c["uncertainty"] != "none" or c["pairing"] == "none"
                        or c["question"] != "ordered" or c.get("annotations")):
                    issues.append("Use two matched native series without a filter or reference.")
                if "own_best" in needed:
                    issues.extend(reference_issues(c, methods, settings))
                    shown.add("own_best")
                shown.update(local)
            elif len({tuple(xs) for xs in settings.values()}) > 1:
                issues.append("This arrangement needs the same settings in every population.")
        if (
            c["measure"] in ("ratio", "difference")
            and c["reference"]["kind"] == "fixed"
            and c["reference"]["name"] not in methods
        ):
            issues.append("Include the fixed comparator in the method key")
        if c["transform"] == "root":
            shown.discard("absolute")
            shown.add("root_scale")
        if c["reference"]["kind"] == "changing":
            shown.discard("reference")
        if c["eligibility"] == "none":
            local.clear()
            shown.discard("eligibility")
            support = "No qualification filter."
            if variant == "aligned":
                view = dict(
                    view,
                    first="Follow each method on a separate, aligned row with shared scales.",
                    compress="Share ticks and the method key. Trade direct crossings for separation.",
                )
                shown.discard("crossings")
        elif not c.get("annotations"):
            issues.append("Specify the marked qualification anchors")
        if r.get("table"):
            # The renderer derives a keyed table from the very same native observations.
            if not r.get("locator") or not c.get("annotations"):
                issues.append("A companion lookup needs a locator and measured conditions")
            if c["measure"] == "ratio":
                table = {"ratio", "exact", "reference"}
                names = c["reference"].get("pool", [c["reference"]["name"]])
                if (
                    not isinstance(names, list)
                    or not names
                    or not all(isinstance(m, str) for m in names)
                    or len(set(names)) != len(names)
                    or c["method"] in names
                    or not set(names) <= set(methods)
                    or (c["reference"]["kind"] == "changing" and c["direction"] == "target")
                    or (c["reference"]["kind"] == "fixed" and names != [c["reference"]["name"]])
                    or (c["reference"]["kind"] == "changing" and "pool" not in c["reference"])
                ):
                    issues.append("Invalid comparator set")
    if mark == "stage-levels":
        if c["transform"] != "native":
            issues.append("Normalize original levels before comparing contributions")
        shown.clear()
        shown.update({"identity", "order", "levels", "terminal", "magnitude"})
    if (mark == "ratio-series" and c.get("annotations")
            and (c["reference"]["kind"] == "fixed" or "anchor_ratio" in needed)):
        # A numeric label at a specified measured condition is stronger than a ratio axis.
        shown.add("anchor_ratio")
    if mark == "ratio-series":
        shown.add("full_support")
        if c["measure"] != "ratio":
            issues.append("Specify a native ratio before requesting a ratio scale")
    direct = set(r["primary"])
    close = set(r.get("local", []))
    lookup = set(r.get("table", []))
    lost = (
        (needed - shown - local - (table & lookup))
        | (direct - shown)
        | (close - local - shown)
        | (lookup - table)
    )
    if "eligibility" in needed and "eligibility" not in shown:
        lost.add("eligibility")
    allocation = dict(
        main=sorted(shown),
        local=sorted(local),
        table=sorted(table & lookup),
        caption=r["caption"],
        validate=r["verify"],
        first=view.get("first", r["first"]),
        binding=(
            "Match facet, condition, method, native unit and paired observations."
            if mark != "stage-levels"
            else "Match by facet and consecutive stage ID on one base."
        ),
        compress=view.get("compress", "Use one explanation per distinct reading."),
    )
    if mark == "prediction-bands":
        allocation["panel_header"] = r.get("panel_header", False)
        allocation["summary_location"] = "panel" if allocation["panel_header"] else "caption"
    return lost, allocation, support


def landmark_issues(c):
    """Require one shared set of actual samples, independent of the evaluation CSV."""
    record = c.get("landmarks")
    if (not isinstance(record, dict) or set(record) != {"role", "source", "facet", "unit", "samples"}
            or record.get("role") not in ("training", "calibration")
            or record.get("unit") != c["unit"]
            or not all(isinstance(record.get(k), str) and record[k].strip().casefold()
                       not in {"", "none", "unknown", "n/a"} for k in ("source", "facet"))):
        return ["Specify the training or calibration source, facet and matching unit."]
    samples = record.get("samples")
    if not isinstance(samples, list) or not samples:
        return ["Supply observed support samples."]
    ids, points = set(), set()
    for p in samples:
        if (not isinstance(p, dict) or set(p) != {"id", "x", "value"}
                or not isinstance(p["id"], str) or not p["id"].strip()
                or not all(type(p[k]) in (int, float) and isfinite(p[k]) for k in ("x", "value"))):
            return ["Each support sample needs an ID, a finite time and a finite value."]
        ids.add(p["id"].strip())
        points.add((p["x"], p["value"]))
    if len(ids) != len(samples) or len(points) != len(samples):
        return ["Use distinct support IDs and coordinates."]
    return []


def prediction_issues(c, mark, needed):
    issues = []
    if c["variable"] != "time" or c["pairing"] == "none":
        issues.append("Match one event, clock and lead across methods.")
    if (c["transform"] != "native" or c["measure"] != "absolute"
            or c["reference"]["kind"] != "none" or c["eligibility"] != "none"):
        issues.append("Use native prediction endpoints without a comparator or support filter.")
    methods = c.get("methods", list(c["identity"]))
    if (not isinstance(methods, list) or not all(isinstance(m, str) and m.strip() for m in methods)
            or not 2 <= len(methods) <= 4 or len(methods) != len(set(methods))
            or set(methods) != set(c["identity"])):
        issues.append("Name two to four methods in the shared identity key.")
    if "reading" not in c:
        issues.append("Provide the primary reading, external caption and verification duty.")
    if mark == "rolling-pair":
        if not needed.intersection({"rolling_coverage", "rolling_width"}):
            issues.append("A local summary needs an explicit moving-window question.")
        if type(c.get("window")) is not int or c["window"] < 2:
            issues.append("Supply the trailing window in samples.")
        if type(c.get("target")) not in (int, float) or not 0 < c["target"] < 1:
            issues.append("Supply the nominal coverage as a fraction in (0, 1).")
    return issues


def decide(task, candidates, blocked, use_feedback):
    c = task["comparison"]
    needed = required(c)
    context = {**task, **c}
    patterns = {o["id"]: o for o in candidates}
    unavailable = {o["id"]: o for o in blocked}
    records, options = [], []
    prior = c.get("current")
    layouts = "reading" in c
    studies = applied_studies()
    reviewed = reuse.screen(reuse.current())
    for mark, row in VIEWS.items():
        if mark == "nested-rates" and (not layouts or "joint_rate" not in needed):
            continue
        if mark == "event-response" and (not layouts or "event_timing" not in needed):
            continue
        if mark == "selection-scope" and (not layouts or "pointwise_best" not in needed):
            continue
        if c["question"] not in row["questions"] and mark != prior:
            continue
        if row.get("uncertainty_kind") == "prediction" and not predictive(c):
            continue
        pattern = row["pattern"]
        avail = patterns.get(pattern)
        gate = unavailable.get(pattern, {})
        issues = list(gate.get("reasons", []))
        if mark == "nested-rates" and reviewed.get(mark, {}).get("reuse", {}).get("use") != "visual":
            issues.append("Review the nested rate example before reusing its bar arrangements.")
        if "configurations" in c and mark != "selection-scope":
            issues.append("Separate repeated configurations before tracing a method.")
        if row.get("uncertainty_kind") == "prediction":
            issues.extend(prediction_issues(c, mark, needed))
        if not avail and not gate:
            issues.append("Pattern cannot serve this relation")
        needs = set(row["requires"])
        shown = set(row["shows"])
        if mark == "prediction-bands" and "observed_support" in needed:
            issues.extend(landmark_issues(c))
            shown.add("observed_support")
        if mark == "lookup":
            if c["uncertainty"] == "none":
                shown.discard("spread")
            if c["measure"] in ("difference", "ratio"):
                shown |= {c["measure"], "sign"}
        if mark == "paired-change":
            shown -= {"ratio", "difference"} - {c["measure"]}
        if c["question"] == "local" and c["measure"] == "ratio" and mark == "ratio-series":
            shown.add("local")
        if c["measure"] in ("ratio", "difference"):
            needs.add("paired_ids")
        if c["measure"] == "ratio":
            needs.add("denominators")
        if "spread" in needed:
            needs |= {"replicate_count", "interval_method"}
            if c["uncertainty"] == "none" or not isinstance(c.get("repeats"), int) or c["repeats"] < 2:
                issues.append("Specify repeat count and dispersion")
        if mark == "interval-rows" and c["uncertainty"] == "none":
            issues.append("No reported uncertainty")
        if c["question"] == "contribution":
            operations = c.get("operations")
            if (
                not isinstance(operations, list)
                or not operations
                or not all(isinstance(v, str) and v.strip() for v in operations)
                or c["reference"]["kind"] != "fixed"
                or c["measure"] != "contribution"
            ):
                issues.append("Specify ordered joint operations and a fixed initial base")
        if "eligibility" in needed:
            needs.add("eligibility_flags")
        if c["reference"]["kind"] == "changing":
            needs.add("reference_ids")
        if c["transform"] == "root" and c["measure"] != "status":
            needs.add("native_values")
        if (
            layouts
            and mark == "absolute-series"
            and c["measure"] in ("ratio", "difference")
            and c["reference"]["name"] == c["method"]
        ):
            issues.append("A comparison needs a distinct reference")
        if mark in ("signed-steps", "stage-levels") and c["direction"] != "lower":
            issues.append("Savings require a lower-is-better quantity")
        if c["variable"] in ("category", "fixed") and "order" in needed:
            issues.append("No measured ordering for this reading")
        if c["measure"] in ("ratio", "difference", "contribution") and c["pairing"] == "none":
            issues.append("Missing comparison unit")
        if mark == "event-response":
            issues.extend(event_issues(c))
        if mark == "event-window" and c["variable"] != "time":
            issues.append("No observed event clock")
        if c["question"] not in row["questions"]:
            issues.append("Different reading question")
        missing = sorted((needs - set(task["inputs"])) | set(gate.get("missing", [])))
        feedback = (
            [f for f in feedback_for(pattern, context) if mark in f.get("encodings", [])]
            if use_feedback
            else []
        )
        veto = [f["id"] for f in feedback if f["decision"] == "reselect"]
        variants = row.get("variants", {}) if layouts else {}
        for variant, view in (variants or {"": {}}).items():
            extension = view.get("extension")
            if extension and not needed.intersection(view["local"]):
                continue
            faults = list(issues)
            version = view.get("lesson", row.get("lesson"))
            lesson = studies.get(version)
            if lesson and mark not in reviewed:
                faults.append("Review the changed lesson before using its rendering settings")
            observed = mark == "prediction-bands" and "observed_support" in needed
            own_best = mark == "absolute-series" and variant == "sampled" and "own_best" in needed
            if lesson and extension:
                extra_rule = load("relationships")["extensions"][extension]
                if extra_rule["parent"] != version:
                    faults.append("Incompatible checkpoint extension.")
                if reviewed.get(extra_rule["reference"], {}).get("reuse", {}).get("use") != "visual":
                    faults.append("Review the paired response example before using its arrangement.")
                extra_rule = dict(extra_rule, location=view.get("location", extra_rule["location"]))
                lesson = dict(lesson, **extra_rule)
                lesson.update(
                    version=extension, extension=dict(extra_rule, version=extension),
                    references=[*lesson["references"], extra_rule["reference"]],
                    inputs=sorted(set(lesson["inputs"]) | set(extra_rule["requires"])),
                    requires=sorted(set(studies[version]["requires"]) | set(extra_rule["requires"])),
                    graphic=view["first"],
                    inspection=extra_rule["source"], figure=extra_rule["image"],
                    purpose=extra_rule["lesson"], limit=extra_rule["condition"],
                )
            if lesson and (observed or own_best):
                key = "matched-peak@1" if own_best else "observed-support@1"
                ext = load("relationships")["extensions"][key]
                if ext["parent"] != version:
                    faults.append("Incompatible lesson extension.")
                lesson = dict(
                    lesson, extension=dict(ext, version=key),
                    references=[*lesson["references"], ext["reference"]],
                    inputs=sorted(set(lesson["inputs"]) | set(ext["requires"])),
                    requires=[*lesson.get("requires", []), *ext["requires"]],
                    readings=[*lesson["readings"], "own_best" if own_best else "observed_support"],
                    hold=lesson["hold"] + " " + ext["hold"],
                    check=lesson["check"] + " " + ext["check"],
                    drawing=dict(lesson["drawing"], landmarks=ext["drawing"]),
                )
                if own_best:
                    if reviewed.get(ext["reference"], {}).get("reuse", {}).get("use") != "visual":
                        faults.append("Review the reference and best-setting marks before use.")
                    lesson.update(lesson=ext["lesson"], location=ext["location"], omit=ext["omit"])
                    view = dict(view, first=ext["lesson"],
                                compress="Share the response scale and one key for method and marker roles.")
            extra = set(lesson.get("requires", [])) if lesson else set()
            missing_here = sorted(set(missing) | (extra - set(task["inputs"])))
            if (version or row.get("uncertainty_kind") == "prediction") and (
                not lesson or lesson["mark"] != mark
            ):
                faults.append("Missing executable visual lesson")
            if mark == "prediction-bands" and variant == "columns":
                placement = c.get("style", {}).get("publication", "double")
                default_width = load("design")["publication_profiles"][placement]["width_pt"]
                if c.get("width_pt", default_width) < 420:
                    faults.append("Use stacked intervals at a narrow placement.")
            primary = set(shown)
            name = f"{mark}.{variant}" if variant else mark
            loss = needed - primary
            if layouts:
                loss, allocation, support = allocate(c, mark, variant, view, primary, needed, faults)
            ok = avail is not None and not (loss or missing_here or veto or faults)
            assessment = dict(
                mark=mark,
                pattern=pattern,
                eligible=ok,
                direct=sorted(primary),
                lost=sorted(loss),
                missing=missing_here,
                issues=faults,
                veto=veto,
                feedback=feedback,
                **{k: row[k] for k in ("loss", "gain", "legend_lookups", "calculation", "placement")},
            )
            if layouts:
                assessment.update(option=name, allocation=allocation)
            if extension:
                assessment.update(gain=view["first"], loss=view["loss"], calculation="None")
            records.append(assessment)
            if ok and avail is not None:
                plan = recipe(c, mark, row)
                if mark == "nested-rates":
                    plan["precedent"] = row["precedent"]
                    plan["binding"] = allocation["binding"] = row["binding"]
                if mark in ("event-response", "nested-rates"):
                    plan["evidence"] = task["evidence"]
                plan["review_checks"] = [f["lesson"] for f in feedback]
                if lesson:
                    if extension:
                        lesson["readings"] = sorted(primary)
                        plan["table"] = "Use the native records for exact errors at each saved state."
                    plan["lesson"] = lesson
                    plan["review_checks"].append(lesson["check"])
                    plan["evidence"] = task["evidence"]
                    plan["binding"] = lesson["hold"]
                if layouts:
                    plan.update(
                        option=name,
                        variant=variant,
                        allocation=allocation,
                        renderer="automatic" if mark in AUTOMATIC else "manual handoff",
                    )
                    if support:
                        plan["support"] = support
                    if allocation["table"]:
                        description = {
                            "selection-scope": "eligible optimum, tied IDs and fixed member at each setting",
                            "nested-rates": "four disjoint counts, margins and both percentages by population and method",
                        }.get(mark, "native ratio and named comparator at marked conditions")
                        plan["table"] = f"{c['reading']['locator']} — {description}."
                    if variant:
                        plan["graphic"] = view["first"]
                    if lesson:
                        allocation["binding"] = lesson["hold"]
                        allocation["compress"] = " ".join(
                            part for part in (view.get("compress"), lesson["omit"]) if part
                        )
                        plan["support"] = view.get("support", lesson["condition"])
                options.append(
                    dict(avail, plan=plan, focus=plan["graphic"], feedback=avail["feedback"] + feedback)
                )
    # A provisional legacy recommendation never resolves a comparison of rendered proposals.
    names = {o["plan"]["mark"] for o in options}
    if layouts:
        chosen = "lookup" if names == {"lookup"} else None
    elif prior in names:
        chosen = prior
    elif len(names) == 1:
        chosen = next(iter(names))
    else:
        default = {
            "eligibility": "support-map",
            "uncertainty": "interval-rows",
            "fixed": "aligned-dots",
        }.get(c["question"])
        chosen = default if default in names else None
    options.sort(key=lambda o: (o["plan"]["mark"] != chosen, o["plan"].get("option", o["plan"]["mark"])))
    change = (
        "expand"
        if not options
        else (
            "compare"
            if not chosen
            else "select" if not prior else "retain" if prior == chosen else "replace"
        )
    )
    rationale = (
        "No eligible primary. Find more evidence or register a different composition."
        if not options
        else (
            "Compare the named proposals at placement size. Supply an explicit reviewed decision."
            if not chosen
            else "Provisional reading match. Inspect the visual hierarchy before drawing."
        )
    )
    decision = dict(
        required=sorted(needed),
        question=task["gap"],
        prior=prior,
        action=change,
        selected=chosen,
        assessments=records,
        references=examples(c),
        rationale=rationale,
    )
    return options, decision


def summary(decision):
    if decision["action"] == "compare":
        yield decision["rationale"]
    else:
        yield f"{decision['action']} · {decision['prior'] or 'no incumbent'} → {decision['selected'] or 'expand search'}"
    for row in decision["assessments"]:
        if not row["eligible"]:
            causes = row["lost"] + row["missing"] + row["issues"] + row["veto"]
            yield f"Withhold {row.get('option',row['mark'])} — {', '.join(causes)}"
        elif "allocation" in row:
            a = row["allocation"]
            yield f"Preview {row['option']} — {a['first']} {a['compress']}"
        elif row["mark"] == decision["selected"]:
            yield f"Gain — {row['gain']} Limit — {row['loss']}"
            for f in row["feedback"]:
                yield f"Review — {f['lesson']}"
    for row in decision["references"][:3]:
        yield f"{row['paper']} · {row['locator']} ({row['scope']}) — {row['adaptation']}"


def validate(patterns, inputs):
    """Validate cross-links without awarding a visual rating."""
    for mark, row in VIEWS.items():
        for view in row.get("variants", {}).values():
            if not all(view.get(k) for k in ("first", "compress", "support", "local")):
                raise ValueError(f"Incomplete comparison proposal for {mark}")
        if (
            row["pattern"] not in patterns
            or not row["questions"]
            or set(row["questions"]) - READS.keys()
            or set(row["requires"]) - set(inputs)
            or not all(
                row.get(k) for k in ("graphic", "shows", "placement", "loss", "gain", "calculation")
            )
            or row["legend_lookups"] < 0
        ):
            raise ValueError(f"Incomplete comparison contract for {mark}")
    for record in load("feedback")["records"]:
        if record["decision"] == "reselect" and (
            not record.get("encodings")
            or record["dimension"] != "selection"
            or not {"question", "duty"} <= set(record["applies"])
        ):
            raise ValueError("A veto needs an encoding, duty and reading question")
        for mark in record.get("encodings", []):
            if mark not in VIEWS or VIEWS[mark]["pattern"] not in record["targets"]:
                raise ValueError(f"Unresolved feedback encoding {mark}")
    for paper, info in load("paper_roles").items():
        inspection = info["inspection"]
        if (
            not inspection["viewed_pages"]
            or not re.fullmatch("[a-f0-9]{64}", inspection["sha256"])
            or not all(
                info.get(k)
                for k in ("url", "community", "subfield", "division", "paper_type", "rights", "items")
            )
        ):
            raise ValueError(f"Incomplete source for {paper}")
        seen = set()
        for item in info["items"]:
            if (
                item["id"] in seen
                or item["duty"] not in DUTIES
                or set(item["questions"]) - READS.keys() - {"mechanism"}
                or not all(
                    item.get(k)
                    for k in (
                        "locator",
                        "section",
                        "questions",
                        "structure",
                        "variable",
                        "metric",
                        "identity",
                        "uncertainty",
                        "observation",
                        "interpretation",
                        "adaptation",
                        "limits",
                    )
                )
            ):
                raise ValueError(f"Incomplete or duplicate role {paper} {item['id']}")
            seen.add(item["id"])
