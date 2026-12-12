"""Rehearse the same observation as an opener and a coordinate audit."""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from scripts.render import configure
from scripts.planning import select
from scripts.windows import stabilize_clips
import photo_view
import relief_view
import analysis_view
import ideal_view


def render(task, destination, drafts=False):
    plan = select(task)
    if plan["action"] != "propose":
        raise ValueError(plan["reason"])
    proposal = plan["presentation"]
    artists = {
        "sample-first": ("photo", lambda draft: photo_view.draw(proposal["lettering"], draft)),
        "surface-first": ("relief", lambda draft: relief_view.draw(draft, proposal["lettering"])),
        "ideal-landmark": ("ideal", lambda draft: ideal_view.draw(draft)),
        "coordinate-check": ("analysis", lambda draft: analysis_view.draw()),
    }
    for view in proposal["views"]:
        key = view["view"]
        if key not in artists:
            continue
        name, artist = artists[key]
        for draft in ([True, False] if drafts else [False]):
            page = artist(draft)
            folder = destination / (name + ("-draft" if draft else ""))
            folder.mkdir(exist_ok=True, parents=True)
            page.spec["decision"] = dict(view=key, via=view["via"], section=task["position"])
            page.save(folder)
            stabilize_clips(folder / "figure.svg")
            print(key, view["via"], folder)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--section", choices=["introduction", "analysis", "problem_setup", "all"], default="all")
    args = parser.parse_args()
    configure()
    brief = json.loads((HERE / "brief.json").read_text())
    if args.section in ("introduction", "all"):
        render(brief, args.out, drafts=True)
    if args.section in ("problem_setup", "all"):
        render(json.loads((HERE / "ideal-brief.json").read_text()), args.out, drafts=True)
    if args.section in ("analysis", "all"):
        check = dict(brief, position="analysis", presentation={
            **brief["presentation"], "placement": "single", "background": "plain",
            "entry": "Read the two signed offsets and recover their costs on equal axes."})
        render(check, args.out)


if __name__ == "__main__":
    main()
