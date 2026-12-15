"""Coordinate blind controls, historical design and a later reveal in private storage."""

import argparse
import hashlib
import json
import subprocess
from pathlib import Path
from typing import TYPE_CHECKING

from PIL import Image

if TYPE_CHECKING or __package__:
    from .history_packet import ROOT, commit, export_history
else:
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


def prepare(root, brief, exclude, at="HEAD", old=None, data=None):
    require(not root.resolve().is_relative_to(ROOT), "Use a private directory outside the repository")
    require(exclude and brief.read_text().strip(), "Provide the problem and withheld families")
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
    save(root / "manifest.json", dict(exclude=exclude, arms=manifest))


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


def search_step(root, arm, stage):
    arms = checked(root)
    require(arm in arms and arm != "A", "Only historical designers use precedents")
    require(not (root / f"{arm}.plan.json").exists(), "Cannot revise a locked search")
    folder = root / arm
    pool = root / f"{arm}.pool"
    require(snapshot(pool) == arms[arm]["history"]["sha256"], "Historical pool changed")
    allowed = set(arms[arm]["inputs"]) | {stage + ".json"}
    require(set(snapshot(folder)) <= allowed, "Lock the plan before producing artwork")
    return folder, pool, json.loads((pool / "index.json").read_text())


def intent(root, arm):
    """Record the inference before showing any candidate, style or example."""
    folder, _, packet = search_step(root, arm, "intent")
    reasoning = json.loads((folder / "intent.json").read_text())
    nonempty(reasoning, ["reader_task", "invariant", "change", "false_reading", "evidence", "secondary"])
    require(reasoning.get("priority") in ("explain", "lookup"), "Name the primary reading before search")
    prompts = {key: item["reading"] for key, item in packet["examples"].items()}
    save(folder / "questions.json", prompts)
    save(root / f"{arm}.step-intent.json", dict(files=snapshot(folder)))


def inspect(root, arm):
    """Resolve only the examples requested by the designer, in as many rounds as needed."""
    require((root / f"{arm}.step-intent.json").exists(), "Lock intent first")
    number = len(list(root.glob(f"{arm}.step-request-*.json"))) + 1
    name = f"request-{number}"
    folder, pool, packet = search_step(root, arm, name)
    requests = json.loads((folder / f"{name}.json").read_text())
    require(
        isinstance(requests, dict) and (requests or not packet["examples"]),
        "Request a candidate or a useful counterexample",
    )
    for key, reason in requests.items():
        require(key in packet["examples"], f"Unknown example {key}")
        require(not (folder / "history" / f"{key}.png").exists(), f"Already opened {key}")
        nonempty(reason, ["correspondence", "test"])
    history = folder / "history"
    if number == 1:
        history.mkdir()
        save(history / "preferences.json", packet["preferences"])
    for key in requests:
        save(history / f"{key}.json", packet["examples"][key])
        (history / f"{key}.png").write_bytes((pool / f"{key}.png").read_bytes())
    save(root / f"{arm}.step-{name}.json", dict(files=snapshot(folder), requested=list(requests)))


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
        "Draw the mapped operation with its actual objects first. Preserve the transition "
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
    preference = design["preference"]
    require(preference is None or preference in packet["preferences"], "Unknown preference")
    consulted = design["consulted"]
    opened = {path.stem for path in (folder / "history").glob("*.png")}
    require(
        isinstance(consulted, dict) and set(consulted) == opened,
        "Account for every requested image and only those images",
    )
    routes = {}
    for key, choice in consulted.items():
        require(choice["decision"] in ("use", "reject"), "Choose use or reject")
        nonempty(choice, ["observation", "principle", "where", "limit", "without"])
        require(choice["scope"] in ("composition", "detail"), "Distinguish layout from local reuse")
        routes[key] = dict(decision=choice["decision"], scope=choice["scope"])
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
            p.suffix in (".py", ".svg", ".tex", ".R", ".drawio", ".blend")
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
    source = dict(locator=locator, original_sha256=digest(original))
    (root / "C").mkdir()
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
    save(
        root / "record.json",
        dict(
            sha256=proof(folder),
            manifest=digest(root / "manifest.json"),
            reveal=digest(root / "reveal.json"),
            status="recorded, no quality or transfer verdict",
        ),
    )


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(required=True)
    for func in (prepare, intent, inspect, plan, freeze, reveal, close):
        cmd = commands.add_parser(func.__name__)
        cmd.set_defaults(func=func)
        cmd.add_argument("root", type=Path)
        if func is prepare:
            cmd.add_argument("--brief", type=Path, required=True)
            cmd.add_argument("--data", type=Path)
            cmd.add_argument("--exclude", action="append", required=True)
            cmd.add_argument("--at", default="HEAD")
            cmd.add_argument("--old")
        elif func in (intent, inspect, plan, freeze):
            cmd.add_argument("arm", choices=["A", "B", "B-old"])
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
