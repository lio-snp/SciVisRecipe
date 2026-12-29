"""Render a supported comparison from a fresh selection and normalized observations."""

import argparse
import csv
from hashlib import sha256
import json
from math import ceil, floor, isfinite
from pathlib import Path
from typing import TYPE_CHECKING
from tempfile import TemporaryDirectory
from shutil import copytree

if TYPE_CHECKING or __package__:
    from . import render, ratio_view, traces, stages, band_views, selection_scope, events, nested_rates
    from .planning import select
else:
    import render
    import ratio_view
    import stages
    import traces
    import band_views
    import selection_scope
    import events
    import nested_rates
    from planning import select

from matplotlib.text import Text
from matplotlib.ticker import MaxNLocator

LABEL_BG = dict(facecolor="white", edgecolor="none", pad=0.35)


def changes(rows, operations):
    """Savings telescope only on a common base and an uninterrupted chain."""
    return {facet: savings for facet, (_, savings) in stages.levels(rows, operations).items()}


def signed_steps(plan, rows, spec):
    operations = plan["operations"]
    if plan["direction"] != "lower":
        raise ValueError("Signed savings require a lower-is-better metric.")
    data = changes(rows, operations)
    width = spec["width_pt"]
    height = 54 + 21 * len(data)
    page = render.Page(height, spec)
    page.colors["saving"] = plan["identity"][plan["method"]]
    axis = page.ax
    span = (width - 124) / len(operations)
    low = min(0, min(min(group) for group in data.values()))
    high = max(0, max(max(group) for group in data.values()))
    limit = max(1, high - low)
    scale = (span - 47) / limit
    ticks = [v for v in MaxNLocator(4).tick_values(low, high) if low <= v <= high]

    def fmt(v):
        return f"{v:.{plan['precision']}f}".replace("-", "−")

    for i, title in enumerate(operations):
        start = 71 + i * span
        zero = start + 22 - low * scale
        page.text(start + span / 2, 9, f"{i+1}   {title}", "panel_title", align="center")
        for t in ticks:
            x = zero + t * scale
            page.line([(x, 20), (x, height - 35)], "grid" if t else "slate", width=0.55, zorder=0)
            page.text(x, height - 26, f"{t:g}", "tick", "slate", align="center")
        for j, (facet, vals) in enumerate(data.items()):
            y = 30 + 21 * j
            delta = vals[i]
            color = "saving" if delta > 0 else "focal" if delta < 0 else "slate"
            if delta:
                axis.barh(y, delta * scale, height=8, left=zero, color=page.colors[color])
            else:
                axis.plot(zero, y, "o", ms=3, mfc="white", mec=page.colors[color], mew=0.65)
            page.text(
                zero + delta * scale + (4 if delta >= 0 else -3),
                y,
                fmt(delta),
                "annotation",
                color,
                align="left" if delta >= 0 else "right",
                bbox=LABEL_BG,
            )
            if not i:
                page.text(1, y, facet, "axis_label")
                page.text(width - 4, y, fmt(sum(vals)) + "%", "condition", align="right")
    page.text(width - 4, 9, "Total", "panel_title", align="right")
    page.text(width / 2, height - 7, plan["x"] + "   (positive = saving)", "axis_label", align="center")
    return page


def intervals(plan, rows, spec):
    if plan["uncertainty"] != "SD" or plan.get("repeats", 0) < 2:
        raise ValueError("This adapter requires reported SDs and at least two runs")
    data: dict[str, dict[str, tuple[float, float]]] = {}
    for row in rows:
        method = row["method"]
        series = data.setdefault(row["facet"], {})
        mean, sd = float(row["mean"]), float(row["sd"])
        if method in series or not (isfinite(mean) and isfinite(sd) and sd >= 0):
            raise ValueError("Require one finite mean and nonnegative SD per cell")
        series[method] = mean, sd
    methods = list(next(iter(data.values())))
    if any(set(series) != set(methods) for series in data.values()):
        raise ValueError("Explain missing methods before plotting")
    target = plan["reference"].get("value")
    if (
        not isinstance(target, (int, float))
        or not isfinite(target)
        or plan["reference"]["kind"] != "fixed"
    ):
        raise ValueError("Supply a numeric, fixed comparison target")
    lo = floor(min([target] + [m - s for group in data.values() for m, s in group.values()]))
    hi = ceil(max([target] + [m + s for group in data.values() for m, s in group.values()]))
    width, height = spec["width_pt"], 60 + 15 * len(methods)
    page = render.Page(height, spec)
    step = (width - 64) / len(data)
    for j, (facet, series) in enumerate(data.items()):
        start = 62 + j * step

        def pos(v):
            return start + (v - lo) * (step - 20) / max(1, hi - lo)

        page.text(start + (step - 20) / 2, 9, facet, "panel_title", align="center")
        for v in sorted(
            {target, *(v for v in MaxNLocator(6, integer=True).tick_values(lo, hi) if lo <= v <= hi)}
        ):
            page.text(pos(v), height - 27, f"{v:g}", "tick", "slate", align="center")
            page.line(
                [(pos(v), 18), (pos(v), height - 36)],
                "slate" if v == target else "grid",
                width=0.7,
                ls="--" if v == target else "-",
            )
        for i, method in enumerate(methods):
            color = plan["identity"][method]
            m, s = series[method]
            y = 26 + 15 * i
            if not j:
                page.text(1, y, method, "axis_label")
            page.ax.errorbar(
                pos(m),
                y,
                xerr=pos(m + s) - pos(m),
                fmt="o",
                color=color,
                ms=4,
                elinewidth=1.2,
                capsize=2.5,
                capthick=0.9,
            )
            if m <= target or pos(m + s) - pos(m) < 1:
                label = f"{m:.{plan['precision']}f}"
                if pos(m + s) - pos(m) < 1:
                    label += f" ± {s:g}"
                page.text(pos(m + s) + 5, y, label, "annotation", bbox=LABEL_BG)
    page.text(
        width / 2,
        height - 7,
        f"{plan['x']}     Mean ± 1 SD over {plan['repeats']} trials     Dashed line = {target:g}{plan['unit']} target",
        "axis_label",
        align="center",
    )
    return page


DRAW = {
    "nested-rates": nested_rates.draw,
    "event-response": events.draw,
    "selection-scope": selection_scope.draw,
    "ratio-series": ratio_view.draw,
    "signed-steps": signed_steps,
    "interval-rows": intervals,
    "absolute-series": traces.draw,
    "stage-levels": stages.draw,
    "prediction-bands": band_views.prediction_bands,
    "rolling-pair": band_views.rolling_pair,
}


def companion(plan, rows):
    """Join the exact readout at the same conditions as the plotted methods, before any transform."""
    if plan.get("mark") == "nested-rates":
        yield from nested_rates.counts(plan, rows)
        return
    if plan.get("mark") == "selection-scope":
        yield from selection_scope.summarize(plan, rows)
        return
    ref = plan["reference"]
    names = ref.get("pool", [ref["name"]])
    method = plan["method"]
    grouped: dict[tuple[str, float], dict[str, dict[str, str]]] = {}
    for row in rows:
        key = (row["facet"], float(row["x"]))
        grouped.setdefault(key, {})[row["method"]] = row
    for (facet, x), group in grouped.items():
        if x not in plan["annotations"]:
            continue
        focal = group[method]
        passing = [m for m in names if group[m]["ok"] == "1"]
        if any(float(group[m]["value"]) <= 0 for m in passing):
            raise ValueError("A ratio needs a positive native denominator.")
        if ref["kind"] == "changing" and passing:
            best = min if plan["direction"] == "lower" else max
            value = best(float(group[m]["value"]) for m in passing)
            passing = [m for m in passing if float(group[m]["value"]) == value]
        for name in passing or ([ref["name"]] if ref["kind"] == "fixed" else [""]):
            denom = group[name]["value"] if name else ""
            ratio = float(focal["value"]) / float(denom) if passing and focal["ok"] == "1" else None
            if ratio is not None and not isfinite(ratio):
                raise ValueError("Invalid native ratio")
            yield dict(
                facet=facet,
                x=x,
                method=method,
                value=focal["value"],
                ok=focal["ok"],
                reference=name,
                denominator=denom,
                reference_ok=int(bool(passing)),
                ratio=ratio,
                failed_methods=" | ".join(m for m in plan["methods"] if group[m]["ok"] == "0"),
                unit=plan["unit"],
                d=focal["d"],
                pair_id=focal["pair_id"],
            )


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def save(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def reviewed(path, options, inputs):
    """Recheck eligibility, source binding and the actual inspected exports."""
    record = json.loads(path.read_text())
    choice = record["choice"]
    if choice not in options or not record["why"].strip():
        raise ValueError("Unavailable choice or missing rationale")
    eligible = {key for key, row in options.items() if row["plan"]["mark"] in DRAW}
    inspected = set(record["previews"])
    if choice not in inspected or not inspected <= eligible or len(inspected) < min(2, len(eligible)):
        raise ValueError("Include the selected proof and a viable alternative when available")
    for key, review in record["previews"].items():
        root = path.parent / review["path"]
        proof = json.loads((root / "proof.json").read_text())
        if (
            digest(root / "proof.json") != review["proof_sha256"]
            or proof["inputs"] != inputs
            or proof["option"] != key
            or not review["observation"].strip()
            or proof["files"]["figure.png"] != review["sha256"]
            or any(digest(root / name) != h for name, h in proof["files"].items())
        ):
            raise ValueError(f"Stale or mismatched review for {key}")
    return record


def previews(brief, data, out):
    """Render eligible automatic proposals without a caller-supplied mark or ranking."""
    result = select(json.loads(brief.read_text()))
    if result["action"] != "propose" or "comparison" not in result:
        raise ValueError(f"Do not draw: {result['action']} — {result['reason']}")
    rendered = []
    for candidate in result["candidates"]:
        plan = candidate["plan"]
        if plan.get("renderer") != "automatic":
            print(plan["mark"], "requires a manual handoff or a reading brief")
            continue
        key = plan["option"]
        generate(brief, data, out / key, preview=key)
        rendered.append(key)
    if not rendered:
        raise ValueError("No automatic reading proposals. Follow the selection handoff.")
    return rendered


def generate(brief, data, out, *, preview=None, decision=None):
    result = select(json.loads(brief.read_text()))
    if result["action"] != "propose" or "comparison" not in result:
        raise ValueError(f"Do not draw: {result['action']} — {result['reason']}")
    inputs = {"brief": digest(brief), "data": digest(data)}
    options = {c["plan"].get("option", c["plan"]["mark"]): c for c in result["candidates"]}
    record = reviewed(decision, options, inputs) if decision else None
    choice = record["choice"] if record else preview or result["comparison"]["selected"]
    if choice not in options:
        raise ValueError("Name an eligible --preview or give a reviewed --decision")
    selected = options[choice]
    plan = selected["plan"]
    if plan["mark"] not in DRAW or (
        plan["mark"] in ("stage-levels", "absolute-series") and "variant" not in plan
    ):
        raise ValueError("No automatic renderer for this plan. Follow its explicit handoff.")
    if (out / "proof.json").exists():
        old = json.loads((out / "proof.json").read_text())
        if old["option"] != choice or old["inputs"] != inputs:
            raise ValueError("Use a separate folder for a different proposal or source revision.")
    if (out / "decision.json").exists() and (
        not record or record != json.loads((out / "decision.json").read_text())
    ):
        raise ValueError("Keep the reviewed export. Use a fresh output path for a different decision.")
    render.configure()
    spec = render.resolve(render.DESIGN, selected, **plan.get("style", {}))
    if "lesson" in plan:
        lesson = plan["lesson"]
        spec.update(
            evidence=plan["evidence"],
            visual_lesson=lesson["version"],
            drawing=lesson["drawing"],
            identities=plan["identity"],
            transfer={
                k: lesson[k]
                for k in ("reference", "locator", "url", "hold", "vary", "omit", "location")
            },
            review_checks=plan["review_checks"],
            option=choice,
        )
    spec["width_pt"] = plan.get("width_pt", spec["width_pt"])
    if not isfinite(spec["width_pt"]) or spec["width_pt"] <= 0:
        raise ValueError("Choose a positive publication width.")
    with data.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        if plan["mark"] == "nested-rates" and len(fields) != len(set(fields)):
            raise ValueError("Duplicate columns in the population counts.")
        rows = list(reader)
    if not rows:
        raise ValueError("Empty measurements")
    page = DRAW[plan["mark"]](plan, rows, spec)
    fig = page.fig
    fig.canvas.draw()
    labels = [t for t in fig.findobj(Text) if t.get_visible() and t.get_text()]
    for label in labels:
        bounds = label.get_window_extent()
        if not all(fig.bbox.padded(0.2).contains(*xy) for xy in bounds.get_points()):
            raise ValueError(f"Outside page: {label.get_text()}")
    page.used.update(
        min_text_pt=min(t.get_fontsize() for t in labels), source_sha256=inputs["data"], mark=plan["mark"]
    )
    with TemporaryDirectory() as tmp:
        dest = Path(tmp)
        page.save(dest)
        if "allocation" in plan:
            caption = plan["reading"]["caption"] + " " + plan["support"]
            if plan["mark"] in ("prediction-bands", "rolling-pair"):
                caption = band_views.caption(plan, page.used)
            elif plan["mark"] == "nested-rates":
                caption = nested_rates.caption(plan)
            elif plan["mark"] == "event-response":
                caption = events.caption(plan)
            elif plan["mark"] == "selection-scope":
                caption = selection_scope.caption(plan, page.used)
            elif plan["mark"] == "absolute-series" and plan.get("variant") == "sampled":
                caption = traces.sampled_caption(plan, page.used)
            (dest / "caption.txt").write_text(caption + "\n")
            if plan["allocation"]["table"]:
                table = list(companion(plan, rows))
                with (dest / "table.csv").open("w", newline="") as f:
                    writer = csv.DictWriter(f, fieldnames=list(table[0]), lineterminator="\n")
                    writer.writeheader()
                    writer.writerows(table)
            files = {p.name: digest(p) for p in sorted(dest.iterdir()) if p.is_file()}
            if record:
                preview_path = decision.parent / record["previews"][choice]["path"]
                if files != json.loads((preview_path / "proof.json").read_text())["files"]:
                    raise ValueError("Selected output changed since review. Recheck the preview.")
                save(dest / "decision.json", record)
                result["comparison"].update(action="reviewed", selected=choice, rationale=record["why"])
                result["reason"] = record["why"]
            save(dest / "proof.json", dict(option=choice, inputs=inputs, files=files))
        save(dest / "selection.json", result)
        copytree(dest, out, dirs_exist_ok=True)
    print(selected["id"], choice, out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("data", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--preview")
    group.add_argument("--preview-all", action="store_true")
    group.add_argument("--decision", type=Path)
    args = parser.parse_args()
    if args.preview_all:
        previews(args.brief, args.data, args.out)
    else:
        generate(args.brief, args.data, args.out, preview=args.preview, decision=args.decision)
