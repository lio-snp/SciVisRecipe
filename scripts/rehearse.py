"""Coordinate blind controls, historical design and a later reveal in private storage."""

import argparse
import hashlib
import json
import random
import re
import subprocess
from pathlib import Path
from typing import TYPE_CHECKING

from PIL import Image

if TYPE_CHECKING or __package__:
    from . import first_draw
    from .history_packet import ROOT, commit, export_history
else:
    import first_draw
    from history_packet import ROOT, commit, export_history


def require(condition, message):
    if not condition:
        raise ValueError(message)


def save(path, data):
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def digest(path):
    require(path.is_file() and not path.is_symlink() and path.stat().st_size, f"Missing or empty {path}")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot(folder):
    files = {}
    for path in sorted(folder.rglob("*")):
        require(not path.is_symlink(), "Use standalone files, no symlinks")
        if path.is_file():
            files[str(path.relative_to(folder))] = digest(path)
    return files


def prepare(root, brief, exclude, at="HEAD", old=None, data=None, *, competition=True, transfer=False):
    require(not root.resolve().is_relative_to(ROOT), "Use a private directory outside the repository")
    require(exclude and brief.read_text().strip(), "Provide the problem and withheld families")
    require(not transfer or competition, "A transfer trial needs actual alternatives")
    current = commit(at)
    arms = {"A": None, "B": current}
    if old:
        previous = commit(old)
        require(current != previous, "Choose two distinct snapshots")
        subprocess.run(["git", "merge-base", "--is-ancestor", previous, current], cwd=ROOT, check=True)
        arms["B-old"] = previous
    root.mkdir(mode=0o700, parents=True)
    inputs = {"problem.md": brief.read_bytes()}
    if data:
        require(data.suffix in (".json", ".csv"), "Use neutral JSON or CSV")
        inputs["data" + data.suffix] = data.read_bytes()
    if competition:
        inputs.update(first_draw.inputs())
    manifest = {}
    for arm, revision in arms.items():
        folder = root / arm
        folder.mkdir()
        for name, payload in inputs.items():
            (folder / name).write_bytes(payload)
        history = None
        if revision:
            pool = root / f"{arm}.pool"
            history = export_history(pool, revision, exclude)
            history["sha256"] = snapshot(pool)
        manifest[arm] = dict(inputs=snapshot(folder), history=history)
    save(root / "manifest.json", dict(exclude=exclude, arms=manifest, competition=competition, transfer=transfer))


def checked(root):
    arms = json.loads((root / "manifest.json").read_text())["arms"]
    for arm, spec in arms.items():
        folder = root / arm
        if (root / "reveal.json").exists():
            require((root / f"{arm}.frozen.json").exists(), f"Missing freeze for {arm}")
        if arm != "A" and (root / f"{arm}.frozen.json").exists():
            require((root / f"{arm}.plan.json").exists(), f"Missing history plan for {arm}")
        expected = spec["inputs"]
        for receipt in root.glob(f"{arm}.step-*.json"):
            expected.update(json.loads(receipt.read_text())["files"])
        for path, sha in expected.items():
            require(digest(folder / path) == sha, f"Changed input in {arm}: {path}")
        for label in ("plan", "frozen"):
            lock = root / f"{arm}.{label}.json"
            if lock.exists():
                record = json.loads(lock.read_text())
                current = digest(folder / "plan.json") if label == "plan" else snapshot(folder)
                require(current == record["sha256"], f"Changed {label} in {arm}")
                if "focus" in record:
                    require(digest(root / f"{arm}.focus.png") == record["focus"], "Changed focus proof")
    return arms


def nonempty(row, keys):
    for key in keys:
        require(isinstance(row.get(key), str) and row[key].strip(), f"Explain {key}")


def transfer_trial(root, arm):
    return arm == "B" and json.loads((root / "manifest.json").read_text()).get("transfer", False)


def search_step(root, arm, stage):
    arms = checked(root)
    require(arm in arms and arm != "A", "Only historical designers use precedents")
    require(not (root / f"{arm}.plan.json").exists() and not (root / f"{arm}.step-diverge.json").exists(),
            "Cannot revise a locked search")
    folder = root / arm
    pool = root / f"{arm}.pool"
    require(snapshot(pool) == arms[arm]["history"]["sha256"], "Historical pool changed")
    allowed = set(arms[arm]["inputs"]) | {stage + ".json"}
    if stage == "intent" and transfer_trial(root, arm):
        # The first render precedes even the anonymous index. Later steps inherit its hashes.
        initial = {"options/one.png", "options/one.pdf", "initial.py", "initial-review.md"}
        require(initial <= snapshot(folder).keys(), "Render option one before discovery")
        with Image.open(folder / "options/one.png") as image:
            image.verify()
        require((folder / "options/one.pdf").read_bytes().startswith(b"%PDF-"),
                "Supply the initial PDF")
        allowed.update(initial)
    if stage == "request-1" and "reading-check.json" in arms[arm]["inputs"]:
        allowed.add("primary.json")
    require(set(snapshot(folder)) <= allowed, "Lock the plan before producing artwork")
    return folder, pool, json.loads((pool / "index.json").read_text())


def intent(root, arm):
    """Record the inference before releasing historical styles or examples."""
    folder, _, packet = search_step(root, arm, "intent")
    reasoning = json.loads((folder / "intent.json").read_text())
    nonempty(reasoning, ["reader_task", "invariant", "change", "false_reading", "evidence", "secondary"])
    require(reasoning.get("priority") in ("explain", "lookup"), "Name the primary reading before search")
    if competing(root):
        nonempty(reasoning, ["unaided"])
    prompts = {key: item["reading"] for key, item in packet["examples"].items()}
    if competing(root) and "reading_checks" in packet:
        save(folder / "reading-check.json", packet["reading_checks"])
    save(folder / "questions.json", prompts)
    save(root / f"{arm}.step-intent.json", dict(files=snapshot(folder)))


def inspect(root, arm):
    """Resolve only the examples requested by the designer, in as many rounds as needed."""
    require((root / f"{arm}.step-intent.json").exists(), "Lock intent first")
    number = len(list(root.glob(f"{arm}.step-request-*.json"))) + 1
    name = f"request-{number}"
    folder, pool, packet = search_step(root, arm, name)
    if number == 1 and (folder / "reading-check.json").exists():
        path = folder / "primary.json"
        require(path.is_file(), "Commit the primary reading in primary.json before inspection")
        primary = json.loads(path.read_text())
        nonempty(primary, ["witness", "answer", "failure"])
        require(primary.get("test") in packet["reading_checks"]["tests"], "Select a reading test")
    requests = json.loads((folder / f"{name}.json").read_text())
    require(
        isinstance(requests, dict) and (requests or not packet["examples"]),
        "Request a candidate or a useful counterexample",
    )
    for key, reason in requests.items():
        require(key in packet["examples"], f"Unknown example {key}")
        require(not (folder / "history" / f"{key}.json").exists(), f"Already opened {key}")
        nonempty(reason, ["correspondence", "test"])
    history = folder / "history"
    if number == 1:
        history.mkdir()
        save(history / "preferences.json", packet["preferences"])
        save(history / "style.json", packet["style"])
    for key in requests:
        save(history / f"{key}.json", packet["examples"][key])
        if packet["examples"][key]["reuse"]["use"] == "visual":
            (history / f"{key}.png").write_bytes((pool / f"{key}.png").read_bytes())
            if packet["examples"][key].get("control"):
                control = f"{key}-without.png"
                (history / control).write_bytes((pool / control).read_bytes())
    save(root / f"{arm}.step-{name}.json", dict(files=snapshot(folder), requested=list(requests)))


def requested(root, arm):
    return {key for receipt in root.glob(f"{arm}.step-request-*.json")
            for key in json.loads(receipt.read_text())["requested"]}


def adapt(root, arm):
    """Lock the proposed change and its counterexample before drawing options two and three."""
    require(transfer_trial(root, arm) and (root / f"{arm}.step-request-1.json").is_file(),
            "Use prepare --transfer and inspect at least one precedent first")
    folder, _, _ = search_step(root, arm, "adapt")
    row = json.loads((folder / "adapt.json").read_text())
    nonempty(row, ["check_data", "preserve", "counterexample"])
    variants = row["variants"]
    require(set(variants) == {"two", "three"}, "Describe both history trials")
    opened = requested(root, arm)
    for proposal in variants.values():
        nonempty(proposal, ["change", "prediction", "undo"])
        refs = proposal["sources"]
        require(isinstance(refs, list) and set(refs) <= opened, "Use only inspected sources")
        if not refs:
            nonempty(proposal, ["no_fit"])
    require(variants["two"]["change"] != variants["three"]["change"],
            "Try a second operation or combination")
    save(root / f"{arm}.step-adapt.json", dict(files={"adapt.json": digest(folder / "adapt.json")}))


def diverge(root, seed, from_source=False):
    """After inspection, fork one reference into isolated jobs and optionally withhold the draft."""
    require(transfer_trial(root, "B") and (root / "B.step-request-1.json").exists(),
            "Use --transfer and inspect before splitting")
    source, _, packet = search_step(root, "B", "route")
    plan = json.loads((source / "route.json").read_text())
    common = ("source", "source_read", "invariant", "exception", "already", "limit")
    nonempty(plan, common)
    key = plan["source"]
    require(key in requested(root, "B") and packet["examples"][key]["reuse"]["use"] == "visual",
            "Use an opened visual precedent for both jobs")
    for role in ("whole", "detail"):
        nonempty(plan[role], ("change", "prediction", "undo"))
    require(plan["whole"]["change"].strip() != plan["detail"]["change"].strip(),
            "Separate layout from local treatment")
    jobs = ["north", "south"]
    require(not any((root / job).exists() for job in jobs), "Do not reroll the jobs")
    random.Random(seed).shuffle(jobs)
    roles = dict(zip(("whole", "detail"), jobs))
    # checked() includes prior stage receipts. Only the original task belongs in both packets.
    inputs = json.loads((root / "manifest.json").read_text())["arms"]["B"]["inputs"]
    files = {name: name for name in inputs}
    files.update({"initial.py": "initial.py", "initial.png": "options/one.png",
                  "reference.png": f"history/{key}.png", "reference.json": f"history/{key}.json"})
    if control := packet["examples"][key].get("control"):
        files["reference-control.png"] = f"history/{control}"
    for role, job in roles.items():
        folder = root / job
        folder.mkdir()
        blank = from_source and role == "whole"
        for name, src in files.items():
            if blank and name in {"initial.py", "initial.png"}:
                continue
            (folder / name).write_bytes((source / src).read_bytes())
        assignment = {k: plan[k] for k in common if not blank or k != "already"}
        save(folder / "assignment.json", {**assignment, **plan[role]})
    save(root / "B.step-diverge.json", dict(files=snapshot(source), seed=seed, roles=roles,
                                           from_source=from_source, inputs={j: snapshot(root / j) for j in jobs}))


def seal(root):
    """Lock all drawings before reading. There is no designer-selected history finalist."""
    checked(root)
    split = json.loads((root / "B.step-diverge.json").read_text())
    for job, files in split["inputs"].items():
        for name, sha in files.items():
            require(digest(root / job / name) == sha, f"Changed branch input: {job}/{name}")
    require((root / "A.frozen.json").exists(), "Freeze the independent comparator")
    baseline = json.loads((root / "A.frozen.json").read_text())
    ref = baseline["candidates"][baseline["selected"]]
    stems = {"initial": root / "B/options/one"}
    locked = {}
    for role, name in split["roles"].items():
        folder = root / name
        digest(folder / "draw.py")
        locked[role] = proof(folder)
        stems[role] = folder / "figure"
        stems[role + "-undo"] = folder / "without"
    proofs = candidate_proofs(root / "B", stems)
    require(all(list(p["points"]) == ref["points"] and list(p["size"]) == ref["size"]
                for p in proofs.values()), "Match A's placement")
    save(root / "branches.json", dict(roles=split["roles"], sha256=locked, proofs=proofs,
                                      seed=split["seed"], status="sealed, no preference inferred"))



def region(box):
    require(
        isinstance(box, list) and len(box) == 4
        and all(type(v) in (int, float) for v in box)
        and 0 <= box[0] < box[2] <= 1 and 0 <= box[1] < box[3] <= 1,
        "Use a positive [left, top, right, bottom] region in unit coordinates",
    )
    return box


def crop(source, box, destination):
    """Keep the original pixels of the declared region for local review."""
    with Image.open(source) as image:
        left, top, right, bottom = region(box)
        bounds = (left * image.width, top * image.height, right * image.width, bottom * image.height)
        proof_image = image.crop(bounds)
        require(min(proof_image.size) > 0, "Focus is smaller than one pixel")
        with destination.open("xb") as out:
            proof_image.save(out, format="PNG")


OPTIONS = ("one", "two", "three")


def competing(root):
    """Earlier frozen studies never had a candidate round."""
    return json.loads((root / "manifest.json").read_text()).get("competition", False)


def reviewed_wordless_art(folder, name, pdf):
    """Accept a documented text-free reconstruction with an empty Matplotlib font map."""
    receipt = folder / "wordless.json"
    if folder.name != "C" or not receipt.is_file():
        return False
    row = json.loads(receipt.read_text()).get(name, {})
    if row.get("sha256") != hashlib.sha256(pdf).hexdigest():
        return False
    nonempty(row, ["source_boundary", "render_check"])
    refs = re.findall(rb"/Font\s+(\d+) 0 R", pdf)
    return (len(refs) == 1 and pdf.rstrip().endswith(b"%%EOF")
            and re.search(rb"(?m)^" + refs[0] + rb" 0 obj\s*<<\s*>>\s*endobj", pdf) is not None)


def candidate_proofs(folder, stems=None):
    """Audit simple PDF exports as in render.py. Do not infer a font from its appearance."""
    proofs: dict[str, dict] = {}
    if stems is None:
        stems = {name: folder / "options" / name for name in OPTIONS}
    for name, stem in stems.items():
        with Image.open(stem.with_suffix(".png")) as image:
            require(image.format == "PNG", "Supply a rendered option")
            pixels = hashlib.sha256(image.convert("RGB").tobytes()).hexdigest()
            size = image.size
        pdf = stem.with_suffix(".pdf").read_bytes()
        faces = sorted(set(re.findall(rb"/BaseFont\s*/(?:[A-Z]+\+)?([^\s/<>()\[\]]+)", pdf)))
        names = [face.decode("ascii") for face in faces]
        wordless = not names and reviewed_wordless_art(folder, name, pdf)
        require(pdf.startswith(b"%PDF-") and (names or wordless),
                "Export a PDF with inspectable font resources or document text-free C art")
        if any("dejavusans" in face.lower() for face in names):
            require(folder.name == "C" and (folder / "font-exception.md").is_file()
                    and (folder / "font-exception.md").read_text().strip(),
                    "Unexplained DejaVu Sans. Resolve substitution before selection. Only C may document source fidelity")
        appearance = folder / "appearance.json"
        if appearance.exists() and not wordless:
            face = json.loads(appearance.read_text())["regular"]["postscript"]
            unexpected = [n for n in names if n != face and not n.startswith(("STIX", face + "-"))]
            if unexpected or face not in names:
                note = folder / "font-exception.md"
                reasons = note.read_text().strip() if note.is_file() else ""
                require(reasons and all(n in reasons for n in unexpected),
                        f"{name}: expected {face}, explain actual PDF faces {names} in font-exception.md")
        boxes = re.findall(rb"/MediaBox\s*\[([^\]]+)\]", pdf)
        require(len(boxes) == 1, "Use individual single-page PDF exports with a direct MediaBox")
        x0, y0, x1, y1 = map(float, boxes[0].split())
        points = (round(x1 - x0, 3), round(y1 - y0, 3))
        require(min(points) > 0, "Invalid PDF extent")
        proofs[name] = dict(pixels=pixels, size=size, points=points, pdf_faces=names)
    # A faithful reversal can legitimately reproduce the initial rendering.
    main = [v["pixels"] for k, v in proofs.items() if not k.endswith("-undo")]
    require(len(set(main)) == len(main), "Duplicate candidate pixels")
    for key, item in proofs.items():
        if key.endswith("-undo"):
            require(item["pixels"] != proofs[key[:-5]]["pixels"], "Unchanged counterfactual")
    require(len({entry["size"] for entry in proofs.values()}) == 1, "Match all candidate sizes")
    require(len({entry["points"] for entry in proofs.values()}) == 1, "Match PDF placement")
    return proofs


def compare(root, arm):
    """Freeze the rendered alternatives before showing any isolation tests."""
    require(competing(root) and arm != "A", "Only a new historical arm uses compare")
    require((root / f"{arm}.step-request-1.json").exists(), "Inspect examples before rendering")
    arms = checked(root)
    require(arm in arms and not (root / f"{arm}.plan.json").exists(), "Unknown or locked arm")
    folder = root / arm
    require(not any((folder / f).exists() for f in ("plan.json", "figure.png", "figure.pdf")),
            "Compare options before selecting a representative")
    rows = json.loads((folder / "options.json").read_text())
    require(set(rows) == set(OPTIONS), "Supply three alternatives")
    require(not (root / f"{arm}.step-compare.json").exists(), "Comparison already locked")
    if transfer_trial(root, arm):
        require((root / f"{arm}.step-adapt.json").is_file(), "Lock adaptations before rendering")
        variants = json.loads((folder / "adapt.json").read_text())["variants"]
        for name, spec in variants.items():
            require(set(rows[name]["sources"]) == set(spec["sources"]),
                    "Record the inspected move that produced this alternative")
    proofs = candidate_proofs(folder)
    opened = requested(root, arm)
    for name, row in rows.items():
        nonempty(row, ["idea", "style", "cost"])
        refs = row["sources"]
        require(isinstance(refs, list) and set(refs) <= opened, "Unknown example in candidate")
        require(name != "one" or not refs, "Keep the initial idea independent")
        if name == "two" and not refs:
            nonempty(row, ["no_fit"])
        left, top, right, bottom = region(row["focus"])
        x, y = row["result"]
        require(left <= x <= right and top <= y <= bottom, "Outcome outside main region")
        width, height = proofs[name]["size"]
        require(round(right * width) > round(left * width) and round(bottom * height) > round(top * height),
                "Focus smaller than one pixel")
        require((right - left) * (bottom - top) < 1, "Select a focus smaller than the canvas")
    require(len({r["idea"].strip() for r in rows.values()}) == 3, "Explain three different readings")
    directory = folder / "checks"
    directory.mkdir()
    for name, row in rows.items():
        source = folder / "options" / (name + ".png")
        crop(source, row["focus"], directory / (name + "-only.png"))
        with Image.open(source) as image:
            masked = image.convert("RGB")
            bounds = tuple(round(v * image.size[i % 2]) for i, v in enumerate(row["focus"]))
            masked.paste("white", bounds)
            masked.save(directory / (name + "-removed.png"))
    if (folder / "reading-check.json").exists():
        placed_options(folder, proofs, directory / "placed.png")
    save(directory / "proofs.json", proofs)
    save(root / f"{arm}.step-compare.json", dict(files=snapshot(folder)))


def placed_image(folder, name, proofs):
    """Return a screen proof at 108 px per inch of PDF extent, never a physical print claim."""
    w, h = (max(1, round(x * 1.5)) for x in proofs[name]["points"])
    with Image.open(folder / "options" / (name + ".png")) as source:
        rgba = source.convert("RGBA")
        flat = Image.new("RGB", rgba.size, "white")
        flat.paste(rgba, mask=rgba.getchannel("A"))
        require(abs(flat.width*h - flat.height*w) <= 2*(w+h), "PNG and PDF shapes disagree")
        return flat.resize((w, h), Image.Resampling.LANCZOS)


def placed_options(folder, proofs, destination):
    """Compare full fields and keys at identical scale before judging local crops."""
    images = [placed_image(folder, name, proofs) for name in OPTIONS]
    w, h = images[0].size
    sheet = Image.new("RGB", (2*w + 12, 3*h + 24), "white")
    for i, image in enumerate(images):
        sheet.paste(image, (0, i*(h+12)))
        sheet.paste(image.convert("L"), (w+12, i*(h+12)))
    sheet.save(destination)


def blind(root, arm, pick):
    """Send a second reader only the unchanged brief and three shuffled, placed views."""
    checked(root)
    lock = root / f"{arm}.step-compare.json"
    require(lock.is_file() and not (root / f"{arm}.plan.json").exists(),
            "Request an independent reading after comparison and before planning")
    folder = root / arm
    require(not (folder / "plan.json").exists(), "Record a provisional pick, not a final plan")
    proofs = json.loads((folder / "checks/proofs.json").read_text())
    issue_views(root, arm, pick, {n: placed_image(folder, n, proofs) for n in OPTIONS})


def challenge(root):
    """Use a precommitted borrowing in transfer trials, even if the designer kept option one."""
    choice = json.loads((root / "B/plan.json").read_text())["challenge"]
    require(choice in ("two", "three"), "No nominated history challenge")
    return choice


def finalists(root):
    """Never count a retained starting point as a learned finalist."""
    arms = checked(root)
    views = {}
    sizes = set()
    for arm in ("A", "B"):
        lock = root / f"{arm}.frozen.json"
        require(arm in arms and lock.is_file() and competing(root), "Freeze A and B first")
        record = json.loads(lock.read_text())
        name = challenge(root) if transfer_trial(root, arm) else record["selected"]
        sizes.add(tuple(record["candidates"][name]["points"]))
        views[arm] = placed_image(root / arm, name, record["candidates"])
    require(len(sizes) == 1, "Use the same physical extent for both finalists")
    issue_views(root, "final", None, views)


def effects(root):
    """Compare the learned challenge to its real starting point and a matched omission."""
    checked(root)
    require(transfer_trial(root, "B") and (root / "B.frozen.json").is_file(),
            "Freeze the history trial before the omission test")
    folder = root / "B"
    choice = challenge(root)
    proofs = json.loads((root / "B.frozen.json").read_text())["candidates"]
    omission = folder / "omission"
    files = snapshot(omission)
    require({"without.png", "draw.py", "change.md"} <= files.keys(), "Supply an editable omission")
    with Image.open(omission / "without.png") as image:
        require(list(image.size) == proofs[choice]["size"], "Keep the same extent")
        removed = image.convert("RGBA")
    views = {"initial": placed_image(folder, "one", proofs),
             "learned": placed_image(folder, choice, proofs)}
    flat = Image.new("RGB", removed.size, "white")
    flat.paste(removed, mask=removed.getchannel("A"))
    views["without"] = flat.resize(views["learned"].size, Image.Resampling.LANCZOS)
    require(views["without"].tobytes() != views["learned"].tobytes(),
            "No visible change at placement")
    if views["without"].tobytes() == views["initial"].tobytes():
        del views["without"]
    issue_views(root, "effects", choice, views, omission=files)


def issue_views(root, arm, pick, views, **extra):
    private = root / f"{arm}.reader"
    private.mkdir(mode=0o700)
    (private / "problem.md").write_bytes((root / "A/problem.md").read_bytes())
    options = list(views)
    random.SystemRandom().shuffle(options)
    key = dict(zip("JKL", options))
    for code, name in key.items():
        views[name].save(private / (code + ".png"))
    save(root / f"{arm}.blind.json", dict(pick=pick, key=key, files=snapshot(private), **extra))


def readback(root, arm):
    """Preserve dissent without converting a reader preference into a quality score."""
    checked(root)
    receipt = json.loads((root / f"{arm}.blind.json").read_text())
    private = root / f"{arm}.reader"
    images = snapshot(private)
    require(images.pop("verdict.json", None) and images == receipt["files"],
            "Return only verdict.json alongside the unchanged anonymous views")
    report = json.loads((private / "verdict.json").read_text())
    nonempty(report, ["exposure", "reason"])
    key, preferred = receipt["key"], report["preferred"]
    require(isinstance(preferred, list) and all(isinstance(c, str) and c in key for c in preferred)
            and len(set(preferred)) == len(preferred), "Unknown or repeated reader choice")
    require(set(report["readings"]) == key.keys(), "Read every anonymous view")
    readings = {}
    for code, row in report["readings"].items():
        nonempty(row, ["answer", "cost"])
        readings[key[code]] = row
    result = dict(provisional=receipt["pick"], readings=readings, exposure=report["exposure"],
                  preferred=[key[c] for c in preferred], reason=report["reason"], key=key)
    if arm in ("final", "effects"):
        if arm == "effects":
            require(snapshot(root / "B/omission") == receipt["omission"], "Changed omission")
        save(root / f"{arm}.readback.json", result)
        return
    rel = "checks/independent.json"
    path = root / arm / rel
    save(path, result)
    save(root / f"{arm}.step-readback.json", dict(files={rel: digest(path)}))


def check_reading(primary, observations, selected):
    """Check consistency of the designer's evidence, never infer quality from pixels."""
    require(set(observations) == set(OPTIONS), "Test the original reading on all three options")
    for key, item in observations.items():
        nonempty(item, ["seen", "cost"])
        require(type(item.get("visible")) is bool, "State whether the distinction is visible")
        require(item.get("vs_one") in ("better", "same", "worse"), "Compare with the initial idea")
        if key == "one":
            require(item["vs_one"] == "same", "Use the initial design as the reference")
    incumbent, pick = observations["one"], observations[selected]
    require(pick["visible"] and pick["vs_one"] != "worse",
            "Primary reading lost: " + primary["witness"])
    if selected != "one":
        if not incumbent["visible"]:
            require(pick["vs_one"] == "better", "Explain the recovered primary reading")
        if pick["vs_one"] == "same":
            nonempty(pick, ["lower_reading_cost"])
    require(pick["vs_one"] == "better" or not any(
        item["visible"] and item["vs_one"] == "better" for item in observations.values()
    ), "Resolve the stronger primary reading before selection")


def decision(folder, design, routes):
    rows = json.loads((folder / "options.json").read_text())
    checks = design["reverse"]
    require(set(checks) == set(rows), "Review every pair of focus images")
    for row in checks.values():
        nonempty(row, ["alone", "removed", "verdict"])
        require(type(row.get("answers")) is bool, "State whether the main reading survived")
    name = design["selected"]
    require(name in rows and checks[name]["answers"], "The selected focus must answer the original task")
    if (folder / "reading-check.json").exists():
        primary = json.loads((folder / "primary.json").read_text())
        check_reading(primary, design.get("reading", {}), name)
    nonempty(design, ["style_evidence", "history_delta"])
    require({k for k, r in routes.items() if r["decision"] == "use"} <= set(rows[name]["sources"]),
            "Only claim sources used by this alternative")
    if design.get("scene"):
        require(rows[name]["focus"] == design["scene"]["target_box"], "Do not move the reviewed focus")
    return name


def representative(folder, selected=None):
    proofs = candidate_proofs(folder)
    matches = [n for n in OPTIONS if all(
        digest(folder / ("figure." + ext)) == digest(folder / "options" / (n + "." + ext))
        for ext in ("png", "pdf"))]
    require(len(matches) == 1 and (not selected or matches[0] == selected),
            "Freeze the selected candidate unchanged, both PNG and PDF")
    return dict(selected=matches[0], candidates=proofs)


def compose(folder, design, routes):
    """Give the designer one visual starting point before any new drawing."""
    leads = {key for key, route in routes.items()
             if route["scope"] == "composition" and route["decision"] == "use"}
    scene = design.get("scene")
    if not leads:
        require(scene is None, "A detail or rejected case cannot lead a scene")
        nonempty(design, ["no_scene_reason"])
        return {}
    require(isinstance(scene, dict) and isinstance(scene.get("lead"), str) and scene["lead"] in leads,
            "Map a used composition to the scene")
    nonempty(scene, ["without_labels", "secondary_home"])
    for role in ("entry", "operation", "consequence"):
        require(isinstance(scene.get(role), dict), f"Map the {role} in both drawings")
        nonempty(scene[role], ["source", "target"])
    region(scene.get("target_box"))
    lead = scene["lead"]
    crop(folder / "history" / f"{lead}.png", scene.get("source_box"), folder / "source-focus.png")
    intent_record = json.loads((folder / "intent.json").read_text())
    action = (
        "Check the selected operation and its actual consequence. Verify the transition "
        "from the source, then add secondary readings without displacing it."
        if intent_record["priority"] == "explain"
        else "Start with the exact lookup and its key. Retain only the context needed to check it."
    )
    save(folder / "compose.json", dict(
        action=action, reference=f"history/{lead}.png", focus="source-focus.png",
        goal=intent_record["reader_task"], secondary=intent_record["secondary"], scene=scene,
        check_before_drawing=dict(
            trace="Follow one actual example through every arrow. Apply only the operation shown. "
                  "Check identities, units, scale and origin against the destination. "
                  "Show any extra change of reference explicitly or keep the original scale.",
            preserve=intent_record["invariant"],
            guard_against=intent_record["false_reading"],
        ),
    ))
    return {name: digest(folder / name) for name in ("source-focus.png", "compose.json")}


def plan(root, arm):
    require((root / f"{arm}.step-request-1.json").exists(), "Inspect the requested examples first")
    folder, _, packet = search_step(root, arm, "plan")
    path = folder / "plan.json"
    design = json.loads(path.read_text())
    nonempty(design, ["first_read", "alternative", "preference_reason", "tradeoff"])
    if (root / f"{arm}.blind.json").exists():
        require((root / f"{arm}.step-readback.json").exists(), "Finish the independent reading")
        nonempty(design, ["reader_response"])
    preference = design["preference"]
    require(preference is None or preference in packet["preferences"], "Unknown preference")
    consulted = design["consulted"]
    opened = requested(root, arm)
    require(
        isinstance(consulted, dict) and set(consulted) == opened,
        "Account for every requested record and only those records",
    )
    routes = {}
    for key, choice in consulted.items():
        require(choice["decision"] in ("use", "reject"), "Choose use or reject")
        nonempty(choice, ["observation", "principle", "where", "limit", "without"])
        require(choice["scope"] in ("composition", "detail"), "Distinguish layout from local reuse")
        if packet["examples"][key]["reuse"]["use"] == "logic" and choice["decision"] == "use":
            require(choice["scope"] == "detail", "Logic only. Do not use withheld artwork for composition")
        routes[key] = dict(decision=choice["decision"], scope=choice["scope"])
    if competing(root):
        require((root / f"{arm}.step-compare.json").exists(), "Compare candidates before selection")
        decision(folder, design, routes)
    if transfer_trial(root, arm):
        candidates = json.loads((folder / "options.json").read_text())
        eligible = {k for k, row in candidates.items() if row["sources"]}
        nominee = design["challenge"]
        require(nominee in eligible if eligible else nominee is None,
                "Nominate an actual borrowed variant, or null if none was possible")
        if design["selected"] in eligible:
            require(nominee == design["selected"], "Test the selected borrowing")
        nonempty(design, ["challenge_reason"])
    files = compose(folder, design, routes)
    if files:
        save(root / f"{arm}.step-scene.json", dict(files=files))
    save(root / f"{arm}.plan.json", dict(sha256=digest(path), routes=routes))


def proof(folder):
    require((folder / "choice.md").read_text().strip(), "Describe the decision and limitations")
    with Image.open(folder / "figure.png") as image:
        require(image.format == "PNG", "Supply the rendered PNG")
        image.verify()
    require(
        any(
            p.name != "paper.py" and p.suffix in (".py", ".svg", ".tex", ".R", ".drawio", ".blend")
            for p in folder.iterdir()
            if p.is_file()
        ),
        "Supply editable artwork or code",
    )
    return snapshot(folder)


def freeze(root, arm):
    arms = checked(root)
    require(arm in arms, "Unknown design arm")
    require(arm == "A" or (root / f"{arm}.plan.json").exists(), "Lock history choices first")
    folder = root / arm
    if arm == "A":
        require(not (folder / "history").exists(), "The baseline cannot take a history packet")
    record: dict = {"sha256": proof(folder)}
    if competing(root):
        chosen = None if arm == "A" else json.loads((folder / "plan.json").read_text())["selected"]
        record.update(representative(folder, chosen))
    if (root / f"{arm}.step-scene.json").exists():
        scene = json.loads((folder / "compose.json").read_text())["scene"]
        focus = root / f"{arm}.focus.png"
        crop(folder / "figure.png", scene["target_box"], focus)
        record["focus"] = digest(focus)
    save(root / f"{arm}.frozen.json", record)


def reveal(root, original, locator):
    arms = checked(root)
    require(all((root / f"{arm}.frozen.json").exists() for arm in arms), "Freeze every design first")
    require(
        locator.strip() and original.suffix.lower() in (".png", ".pdf", ".jpg", ".jpeg"),
        "Identify the original image or paper page",
    )
    if competing(root):
        sizes = {tuple(json.loads((root / f"{arm}.frozen.json").read_text())
                       ["candidates"]["one"]["points"]) for arm in arms}
        require(len(sizes) == 1, "Match physical placement across arms")
    source = dict(locator=locator, original_sha256=digest(original))
    (root / "C").mkdir()
    if "appearance.json" in arms["A"]["inputs"]:
        for key in ("paper.py", "appearance.json"):
            (root / "C" / key).write_bytes((root / "A" / key).read_bytes())
    save(root / "reveal.json", source)


def close(root):
    arms = checked(root)
    require((root / "reveal.json").exists(), "Record the reveal first")
    folder = root / "C"
    review = json.loads((folder / "review.json").read_text())
    nonempty(
        review,
        [
            "exposure",
            "first_read",
            "scientific_check",
            "gap_to_original",
            "writeback",
            "new_task_probe",
            "limits",
            *arms,
        ],
    )
    selection = {}
    if "appearance.json" in arms["A"]["inputs"]:
        for key in ("paper.py", "appearance.json"):
            require(digest(folder/key) == arms["A"]["inputs"][key], "Changed C defaults")
        choices = review["choices"]
        require(set(choices) == set(OPTIONS), "Explain all three post-reveal alternatives")
        for option in choices.values():
            nonempty(option, ["change", "cost"])
        require(review["selected"] in OPTIONS, "Choose the post-reveal representative")
        selection = representative(folder, review["selected"])
        prior = json.loads((root / "A.frozen.json").read_text())["candidates"]["one"]
        require(selection["candidates"]["one"]["points"] == tuple(prior["points"]),
                "Match C to the original placement")
    save(
        root / "record.json",
        dict(
            **selection,
            sha256=proof(folder),
            manifest=digest(root / "manifest.json"),
            reveal=digest(root / "reveal.json"),
            status="recorded, no quality or transfer verdict",
        ),
    )


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(required=True)
    for func in (prepare, intent, inspect, adapt, diverge, seal, compare, blind, finalists, effects,
                 readback, plan, freeze, reveal, close):
        cmd = commands.add_parser(func.__name__)
        cmd.set_defaults(func=func)
        cmd.add_argument("root", type=Path)
        if func is prepare:
            cmd.add_argument("--brief", type=Path, required=True)
            cmd.add_argument("--data", type=Path)
            cmd.add_argument("--exclude", action="append", required=True)
            cmd.add_argument("--at", default="HEAD")
            cmd.add_argument("--old")
            cmd.add_argument("--transfer", action="store_true")
        elif func is diverge:
            cmd.add_argument("--from-source", action="store_true",
                             help="Withhold the initial art, code and layout notes from the whole designer")
            cmd.add_argument("--seed", type=int, required=True)
        elif func in (intent, inspect, adapt, compare, blind, readback, plan, freeze):
            choices = ["B", "B-old"]
            if func is freeze:
                choices.append("A")
            if func is readback:
                choices.extend(("final", "effects"))
            cmd.add_argument("arm", choices=choices)
            if func is blind:
                cmd.add_argument("--pick", choices=OPTIONS, required=True)
        elif func is reveal:
            cmd.add_argument("--original", type=Path, required=True)
            cmd.add_argument("--locator", required=True)
    args = vars(cli.parse_args())
    try:
        args.pop("func")(**args)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
