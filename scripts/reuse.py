"""Apply today's author constraints to both live discovery and historical examples.

Only a recorded review can release artwork. A fingerprint detects subsequent drift,
including in an older checkout. It cannot decide whether a new design looks good.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import library, lineage
else:
    import library
    import lineage

ROOT = library.ROOT


def read_bytes(path):
    return (ROOT / path).read_bytes()


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def policy_id():
    design = library.load("design")
    return digest([library.load("first_draw")["shared"], lineage.owner_preferences(),
                   design["type_profiles"]["academic"], design["palettes"]["academic"],
                   design["typography"]["families"]["academic"], design["marks"]["academic"]])


def fingerprint(row, review, read=read_bytes):
    limits = {k: review.get(k) for k in ("use", "transfer", "avoid")}
    images = [row["image"]]
    if control := row["details"].get("control"):
        images.append(control)
    return digest([row, limits, *(sha256(read(path)).hexdigest() for path in images)])


def current():
    if TYPE_CHECKING or __package__:
        from .discovery import collect
    else:
        from discovery import collect
    return collect(lambda path: json.loads(read_bytes(path)))


def screen(rows, read=read_bytes, ledger=None):
    ledger = library.load("reuse") if ledger is None else ledger
    if ledger.get("policy") != policy_id():
        return {}
    result = {}
    for key, row in rows.items():
        review = ledger["cases"].get(key, {})
        if review.get("use") not in ("logic", "visual"):
            continue
        if not all(isinstance(review.get(k), str) and review[k].strip() for k in ("transfer", "avoid")):
            continue
        try:
            if review.get("fingerprint") != fingerprint(row, review, read):
                continue
        except FileNotFoundError:
            continue
        info = {k: review[k] for k in ("use", "transfer", "avoid")}
        entry = dict(row, reuse=info)
        if info["use"] == "logic":
            details = row["details"]
            # No old rendering prescription, paper typography, path or free-form style brief.
            constraints = {k: details[k] for k in ("roles", "role", "invariant", "hold", "vary", "needs")
                           if k in details}
            decision = details.get("decision", {})
            if decision:
                constraints["decision"] = {k: decision[k] for k in ("requires", "breaks", "alternative")}
            entry.update(image=None, details=constraints)
        result[key] = entry
    return result


def by_image():
    rows = current()
    active = screen(rows)
    return {row["image"]: active.get(key, {}).get("reuse", {"use": "pending"})
            for key, row in rows.items()}


def restrict(record, rules):
    """Mask inactive art without changing scientific eligibility or saved receipts."""
    for field in ("image", "example", "figure", "location"):
        value = record.get(field)
        if not isinstance(value, str) or not value.endswith((".svg", ".png")):
            continue
        key = value.rsplit(".", 1)[0] + ".png"
        if key in rules:
            record["reuse"] = rules[key]
            if rules[key]["use"] != "visual":
                record[field] = None
                record.pop("font", None)
                record.pop("style", None)
                if "mark" not in record:
                    record.pop("drawing", None)
    applications = record.get("applications")
    if isinstance(applications, dict):
        for item in applications.values():
            restrict(item, rules)


def guide_task(result):
    """Add an author-facing overlay after selection. Leave the underlying plan reproducible."""
    rules = by_image()
    if result.get("action") == "propose":
        result["reason"] = "Ranked by shared objects, focal inputs, section and reader. Check scoped feedback separately."
    result["drawing_policy"] = dict(command="python3 scripts/first_draw.py NEW_FOLDER",
                                    scope="Use structural examples for bindings only. Only visual review releases artwork.",
                                    **library.load("first_draw")["shared"])
    for view in result.get("presentation", {}).get("views", []):
        restrict(view, rules)
        view["layers"] = dict(view["layers"], L1=["academic"])
    for option in result["candidates"]:
        guidance = option.get("visual_guidance", {})
        if guidance:
            guidance["scope"] = "Use marks and bindings only. Resolve appearance with the current author defaults."
        for item in guidance.get("studies", []):
            restrict(item, rules)
        if "application" in guidance:
            guidance["application"]["reuse"] = {"use": "structure"}
        if "lesson" in option.get("plan", {}):
            restrict(option["plan"]["lesson"], rules)
    return result


def validate(inventory=False):
    rows, ledger = current(), library.load("reuse")
    live = screen(rows, ledger=ledger)
    issues = {}
    for key in rows.keys() | ledger["cases"].keys():
        review = ledger["cases"].get(key, {})
        if key not in rows:
            issues[key] = "orphaned review"
        elif key not in live:
            try:
                issues[key] = fingerprint(rows[key], review)
            except FileNotFoundError:
                issues[key] = "Missing preview"
        elif review["use"] == "visual":
            pdf = (ROOT / rows[key]["image"]).with_suffix(".pdf")
            if pdf.exists() and b"DejaVuSans" in pdf.read_bytes():
                issues[key] = "Check substituted PDF lettering"
    if not ledger["rejections"] or set(ledger["rejections"]) - {r["id"] for r in lineage.owner_preferences()}:
        raise ValueError("Unresolved author rejection")
    summary = dict(policy=policy_id(), counts=dict(Counter(r["reuse"]["use"] for r in live.values())),
                   needs_review=issues)
    if inventory:
        print(json.dumps(summary, indent=2, sort_keys=True))
    if issues or ledger["policy"] != summary["policy"]:
        raise ValueError("Inspect changed cases and policy before release. Run python3 scripts/reuse.py --inventory")
    return summary


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--inventory", action="store_true", help="List unresolved fingerprints without approving them")
    args = cli.parse_args()
    try:
        report = validate(args.inventory)
        if not args.inventory:
            print("Current review coverage", report["counts"])
    except ValueError as exc:
        cli.error(str(exc))
