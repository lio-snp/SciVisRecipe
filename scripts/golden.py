"""Replay the recorded briefs and their authored illustrations into a fresh directory."""
import argparse
import json
from pathlib import Path
import runpy
import subprocess
import sys

from render import DESIGN, Page, ROOT, configure
from style import resolve


def main():
    source = ROOT / "golden"
    runs = json.loads((source / "runs.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=[*runs, "all"], nargs="?", default="all")
    parser.add_argument("--out", type=Path, required=True, help="Empty rehearsal directory")
    args = parser.parse_args()
    if args.out.exists() and (not args.out.is_dir() or any(args.out.iterdir())):
        parser.error("Use an empty directory to preserve the reviewed run.")
    configure()
    for name, run in runs.items():
        if args.case not in (name, "all"):
            continue
        folder = args.out / name
        folder.mkdir(parents=True)
        cmd = [sys.executable, str(ROOT / "scripts/find.py"), "--task",
               str(source / name / "brief.json"), "--json"]
        result = subprocess.check_output(cmd)
        (folder / "selection.json").write_bytes(result)
        decision = json.loads(result)
        if decision["action"] != run["action"]:
            raise ValueError(f"{name} changed decision. Inspect the new selection.")
        print(name, decision["action"])
        if run["action"] == "propose":
            options = {item["id"]: item for item in decision["candidates"]}
            chosen = options[run["pattern"]]
            recipe = dict(chosen, id=name)
            spec = resolve(DESIGN, recipe, publication="single", family="previous-auto", **run["appearance"])
            page = Page(run["height_pt"], spec)
            draw = runpy.run_path(str(source / name / "draw.py"))["draw"]
            values = draw(page, decision["task"]["material"]["source"])
            if values != run["expected"]:
                raise ValueError(f"{name} calculation changed: {values}")
            page.save(folder)
            print(" ", values)


if __name__ == "__main__":
    main()
