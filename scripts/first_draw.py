"""Resolve author-only defaults separately from the historical example pool."""
import json
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .style import resolve
else:
    from style import resolve

ROOT = Path(__file__).resolve().parents[1]


def packet():
    design = json.loads((ROOT / "knowledge/design.json").read_text())
    policy = json.loads((ROOT / "knowledge/first_draw.json").read_text())
    # Share physical settings and general author checks. Keep precedents and task-specific layouts out.
    spec = resolve(design, dict(id="anonymous", profile="motivation", layout="concept_inset"),
                   family="academic-default")
    marks = spec["strokes"]
    roles = spec["roles"]
    face = roles["module"]
    return dict(version=policy["version"], family=spec["style"],
                regular={k: face[k] for k in ("family", "postscript", "unavailable")},
                math=spec["mathtext"], pt={k: r["size_pt"] for k, r in roles.items()},
                dpi=spec["dpi"], colors={k: spec["colors"][k] for k in
                    ("ink", "paper", "grid", "primary", "auxiliary", "accent")},
                plot_frames=spec["plot_frames"],
                boundary_pt=marks["boundary"]["width_pt"],
                arrow_pt=marks[spec["connectors"]["transform"]["stroke"]]["width_pt"],
                **policy["shared"])


def inputs():
    return {"appearance.json": (json.dumps(packet(), indent=2) + "\n").encode(),
            "paper.py": Path(__file__).with_name("paper.py").read_bytes()}


if __name__ == "__main__":
    import argparse
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("destination", type=Path)
    dest = cli.parse_args().destination
    files = inputs()
    dest.mkdir(parents=True)
    for name, contents in files.items():
        (dest / name).write_bytes(contents)
