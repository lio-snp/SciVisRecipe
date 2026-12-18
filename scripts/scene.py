"""Replay a historical synthetic scene. For new artwork use scripts/first_draw.py NEW_FOLDER."""

import argparse
import hashlib
import importlib
import json
import math
import os
from pathlib import Path
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import library
    from .planning import ROOT, select
else:
    import library
    from planning import ROOT, select

# Keep code dispatch closed even if the catalog or submitted brief changes.
FIELDS = {
    "window-collapse": {"x", "starts", "weights", "synthetic"},
    "nested-forecast": {"origin", "signal", "contributions", "pool_widths",
                        "knot_counts", "blocks", "synthetic"},
    "causal-path": {"length", "dilations", "padding", "merge", "channels"},
    "cycle-fold": {"values", "periods", "probe"},
    "crop-join": {"side", "channels", "classes", "merge"},
    "posed-views": {"object_id", "count", "targets"},
}


def explain(key, module, data):
    """Derive the external caption from the same coordinates as the figure."""
    if key in {"window-collapse", "nested-forecast"}:
        return module.describe(**data)
    if key == "causal-path":
        binding = module.trace(**data)
        end = binding["identity"]
        gaps = ("Gray crosses mark skipped observations. " if binding["missed"] else "")
        return (
            f"Synthetic strip indexed from 0 through T = {end}. "
            f"(a) Three individual three-tap filters with spacings {data['dilations']}. "
            f"The nominal span is {binding['nominal_span']} sites. Reachable observations "
            f"are {binding['active'][0]}. Blue ends each row. {gaps}"
            "Gray dotted links stop at left zero padding. "
            "(b) The generic block repeats its operations twice. Only unequal channels "
            "need projection. (c) A separate unit-spacing block adds the unchanged last "
            f"input to a local term from sites {end-4}–{end}. The pale paths repeat at "
            "the preceding site. Paths indicate possible dependence, without measured effect.",
            binding,
        )
    if key == "cycle-fold":
        n, t, periods = len(data["values"]), data["probe"], data["periods"]
        if type(t) is not int or not 0 <= t < n:
            raise ValueError("Expected a zero-based sample index.")
        if any(type(p) is not int or p < 2 for p in periods):
            raise ValueError("Expected integer periods of at least two samples.")
        indices = {str(p): list(range(t % p, n, p)) for p in periods}
        adjacent = [i for i in (t - 1, t + 1) if 0 <= i < n]
        previous = [t - p if t >= p else None for p in periods]
        return (
            f"One synthetic record of {n} samples, indexed from zero. "
            f"Both tints repeat it. The filled dot marks sample {t}, adjacent to {adjacent}. "
            f"Open rings follow the same phase. For assumed lengths {periods}, the "
            f"preceding matches are {', '.join('absent' if i is None else str(i) for i in previous)}, respectively.",
            dict(same_phase=indices, adjacent=adjacent, previous=previous),
        )
    if key == "crop-join":
        encoder, decoder, (size, classes) = module.dimensions(**data)
        edges = [(a[-1][0] - b[0][0]) // 2 for a, b in zip(encoder, decoder)]
        return (
            f"Calculated shapes for a synthetic {data['side']}-pixel square tile. "
            f"From top to bottom, trim {', '.join(map(str, edges))} pixels per edge. "
            f"White and blue halves concatenate copied and upsampled channels. "
            f"The centered output spans {size} pixels per side with {classes} class scores "
            f"per pixel. Its {(data['side'] - size) // 2}-pixel margin includes later convolutions.",
            dict(encoder=encoder, decoder=decoder, trim=edges, output=[size, classes]),
        )
    obj = data["object_id"]
    if obj not in {"biplane", "telescope"}:
        raise ValueError("The synthetic scene needs a supported mesh.")
    count = data["count"]
    if (
        type(count) is not int
        or not 9 <= count <= 144
        or math.isqrt(count) ** 2 != count
    ):
        raise ValueError("Expected a square contact sheet with 3 to 12 views per side.")
    poses = module.sample_poses(count)
    vectors = module.coordinates(poses, data["targets"])
    nearest = [
        round(math.degrees(math.acos(float(max(vectors[:-2] @ d)))), 3)
        for d in vectors[-2:]
    ]
    return (
        f"One synthetic {obj} observed from {data['count']} known orientations. "
        "The two requested views come from the same mesh at distinct, unused poses. "
        f"The closest inputs lie {nearest[0]} and {nearest[1]} degrees away. "
        "The grid is a contact sheet. No model was trained or evaluated.",
        dict(
            azimuth_elevation_deg=poses,
            nearest_input_deg=nearest,
            requested_deg=data["targets"],
        ),
    )


def render(task, data, out, *, replay=False):
    if replay is not True:
        raise ValueError(
            "Use --replay only to reconstruct a study with historical typography. "
            "For new figures reuse the visual logic and run python3 scripts/first_draw.py NEW_FOLDER."
        )
    result = select(task)
    views = result.get("presentation", {}).get("views", [])
    if len(views) != 1 or views[0]["view"] not in FIELDS:
        raise ValueError("Expected a single supported view with complete evidence.")
    library.attach_examples(result["candidates"], result["task"])
    view = views[0]
    key = view["view"]
    if set(data) != FIELDS[key]:
        raise ValueError(f"Expected fields {sorted(FIELDS[key])}")
    os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
    os.environ.setdefault("MPLBACKEND", "Agg")
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    module = importlib.import_module(f"learning.cases.{key}.draw")
    folder = ROOT / "learning/cases" / key
    recipe = json.loads((folder / "recipe.json").read_text())
    params = data.copy()
    if key == "crop-join" and params.pop("merge") != "center_crop_then_concat":
        raise ValueError("This view requires a center crop and channel concatenation.")
    caption, binding = explain(key, module, params)
    module.draw(out, **params)
    (out / "caption.txt").write_text(caption + "\n")
    receipt = dict(
        replay=True,
        reuse="logic_only",
        typography="historical",
        style_default=False,
        version=view["version"],
        via=view["via"],
        reference=view["references"],
        placement=task["presentation"]["placement"],
        binding=binding,
        size_pt=[recipe["width_pt"], recipe["height_pt"]],
        dpi=recipe["dpi"],
        input_sha256=hashlib.sha256(
            json.dumps(data, sort_keys=True).encode()
        ).hexdigest(),
    )
    for name, content in (("selection", result), ("resolved", receipt)):
        (out / f"{name}.json").write_text(
            json.dumps(content, indent=2, ensure_ascii=False) + "\n"
        )
    files = [
        "figure.pdf",
        "figure.svg",
        "figure.png",
        "caption.txt",
        "selection.json",
        "resolved.json",
    ]
    proof = dict(
        version=view["version"],
        evidence="synthetic",
        source={
            p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(folder.glob("*.py"))
        },
        files={
            name: hashlib.sha256((out / name).read_bytes()).hexdigest()
            for name in files
        },
    )
    (out / "proof.json").write_text(json.dumps(proof, indent=2) + "\n")
    return view["version"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--replay", action="store_true",
                        help="Reconstruct the study with its original style and supplied data.")
    parser.add_argument("brief", type=Path)
    parser.add_argument("data", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(
            render(
                json.loads(args.brief.read_text()),
                json.loads(args.data.read_text()),
                args.out,
                replay=args.replay,
            )
        )
    except (ValueError, TypeError, KeyError, OSError) as error:
        parser.error(str(error))
