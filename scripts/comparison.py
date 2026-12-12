"""Evidence and reading gates for structured body comparisons, after ordinary eligibility."""

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .library import load
    from .lineage import feedback_for
else:
    from library import load
    from lineage import feedback_for

VIEWS = load("comparisons")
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


def required(c):
    if not isinstance(c, dict):
        raise ValueError("Supply a structured comparison")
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
    needs = READS[q] | set(must)
    if c["measure"] == "absolute":
        needs.add("absolute")
    if c["measure"] == "status":
        needs.add("eligibility")
    if c["measure"] in ("ratio", "difference", "contribution"):
        needs |= {c["measure"], "magnitude"}
    if c["eligibility"] != "none":
        needs.add("eligibility")
    if c["uncertainty"] != "none":
        needs.add("spread")
    if ref["kind"] == "changing":
        needs.add("reference")
    return needs


def recipe(c, mark, row):
    """A concrete drawing handoff. The associated pattern still supplies layout and type."""
    x, y = c["axis"], c["metric"] + " (" + c["unit"] + ")"
    if mark in ("signed-steps", "stage-levels"):
        x, y = (
            ("Savings (% of initial " + c["metric"].lower() + ")", c["facets"])
            if mark == "signed-steps"
            else (x, y)
        )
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


def decide(task, candidates, blocked, use_feedback):
    c = task["comparison"]
    needed = required(c)
    context = {**task, **c}
    patterns = {o["id"]: o for o in candidates}
    unavailable = {o["id"]: o for o in blocked}
    records, options = [], []
    prior = c.get("current")
    for mark, row in VIEWS.items():
        if c["question"] not in row["questions"] and mark != prior:
            continue
        pattern = row["pattern"]
        avail = patterns.get(pattern)
        gate = unavailable.get(pattern, {})
        issues = list(gate.get("reasons", []))
        if not avail and not gate:
            issues.append("Pattern cannot serve this relation")
        needs = set(row["requires"])
        shown = set(row["shows"])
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
        if mark == "signed-steps" and c["direction"] != "lower":
            issues.append("Savings require a lower-is-better quantity")
        if c["variable"] in ("category", "fixed") and "order" in needed:
            issues.append("No measured ordering for this reading")
        if c["measure"] in ("ratio", "difference", "contribution") and c["pairing"] == "none":
            issues.append("Missing comparison unit")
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
        lost = sorted(needed - shown)
        ok = not (lost or missing or veto or issues)
        records.append(
            dict(
                mark=mark,
                pattern=pattern,
                eligible=ok,
                direct=sorted(shown),
                lost=lost,
                missing=missing,
                issues=issues,
                veto=veto,
                feedback=feedback,
                **{k: row[k] for k in ("loss", "gain", "legend_lookups", "calculation", "placement")},
            )
        )
        if ok:
            plan = recipe(c, mark, row)
            plan["review_checks"] = [f["lesson"] for f in feedback]
            options.append(
                dict(avail, plan=plan, focus=row["graphic"], feedback=avail["feedback"] + feedback)
            )
    # Retain a sufficient incumbent. Selection failures override any aesthetic preference.
    options.sort(key=lambda o: o["plan"]["mark"] != prior)
    chosen = options[0]["plan"]["mark"] if options else None
    change = (
        "expand" if not chosen else "select" if not prior else "retain" if prior == chosen else "replace"
    )
    decision = dict(
        required=sorted(needed),
        question=task["gap"],
        prior=prior,
        action=change,
        selected=chosen,
        assessments=records,
        references=examples(c),
        rationale=(
            "Retain an adequate incumbent, then use the first sufficient reading in the catalog."
            if chosen
            else "No eligible primary. Find more evidence or register a different composition."
        ),
    )
    return options, decision


def summary(decision):
    yield f"{decision['action']} · {decision['prior'] or 'no incumbent'} → {decision['selected'] or 'expand search'}"
    for row in decision["assessments"]:
        if not row["eligible"]:
            causes = row["lost"] + row["missing"] + row["issues"] + row["veto"]
            yield f"Withhold {row['mark']} — {', '.join(causes)}"
        elif row["mark"] == decision["selected"]:
            yield f"Gain — {row['gain']} Limit — {row['loss']}"
            for f in row["feedback"]:
                yield f"Review — {f['lesson']}"
    for row in decision["references"][:3]:
        yield f"{row['paper']} · {row['locator']} ({row['scope']}) — {row['adaptation']}"


def validate(patterns, inputs):
    """Validate cross-links without awarding a visual rating."""
    for mark, row in VIEWS.items():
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
