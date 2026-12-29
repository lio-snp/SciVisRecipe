"""Issue counterbalanced private packets and decode individual readings without scoring."""

import argparse
import hashlib
import io
import json
import random
from pathlib import Path
from typing import TYPE_CHECKING

from PIL import Image

if TYPE_CHECKING or __package__:
    from .rehearse import ROOT, digest, nonempty, require, save, snapshot
else:
    from rehearse import ROOT, digest, nonempty, require, save, snapshot


def orders(keys, seed):
    """Williams rows balance position and every directed pair of neighbors."""
    names = sorted(keys)
    n = len(names)
    require(n in (2, 4), "Use two or four views")
    first = [0, 1] if n == 2 else [0, 1, 3, 2]
    shifts = list(range(n))
    rng = random.Random(seed)
    rng.shuffle(names)
    rng.shuffle(shifts)
    return {f"r{i}": [names[(j + shift) % n] for j in first]
            for i, shift in enumerate(shifts, 1)}


def issue(out, question, image, seed, ppi):
    require(not out.resolve().is_relative_to(ROOT), "Use private storage outside the repository")
    require(0 < ppi <= 288, "Choose a display resolution from 1 to 288 ppi")
    require(len(image) in (2, 4), "Use two or four views")
    question_hash = digest(question)
    prompt = question.read_bytes()
    require(prompt.decode().strip(), "Supply a question")
    views, sources = {}, {}
    size = None
    for spec in image:
        key, _, path = spec.partition("=")
        require(key and key == key.strip() and path and key not in views, "Use distinct KEY=path.png entries")
        sources[key] = digest(Path(path))
        with Image.open(path) as source:
            require(source.format == "PNG" and source.n_frames == 1, "Use single-frame PNGs")
            require(all(round(v) == 288 for v in source.info.get("dpi", (288, 288))),
                    "Supply proofs rendered at 288 dpi")
            size = size or source.size
            require(source.size == size, "Match the source dimensions")
            rgba = source.convert("RGBA")
        # Composite onto a fresh white canvas to avoid carrying source metadata.
        flat = Image.new("RGB", size, "white")
        flat.paste(rgba, mask=rgba.getchannel("A"))
        placed = tuple(max(1, round(v * ppi / 288)) for v in size)
        buffer = io.BytesIO()
        flat.resize(placed, Image.Resampling.LANCZOS).save(buffer, format="PNG")
        views[key] = buffer.getvalue()
    hashes = {key: hashlib.sha256(data).hexdigest() for key, data in views.items()}
    require(len(set(hashes.values())) == len(views), "Duplicate views at display size")
    rows = orders(views, seed)
    out.mkdir(mode=0o700, parents=True)
    for reader, row in rows.items():
        folder = out / reader
        folder.mkdir(mode=0o700)
        (folder / "problem.md").write_bytes(prompt)
        for i, key in enumerate(row, 1):
            (folder / f"{i}.png").write_bytes(views[key])
    save(out / "key.json", dict(seed=seed, ppi=ppi, orders=rows, source_sha256=sources,
                                question_sha256=question_hash, sha256=hashes))


def unique_fields(pairs):
    fields = dict(pairs)
    require(len(fields) == len(pairs), "Repeated JSON field")
    return fields


def read(out):
    require(not out.resolve().is_relative_to(ROOT), "Use private storage outside the repository")
    receipt = json.loads((out / "key.json").read_text(), object_pairs_hook=unique_fields)
    require(receipt["source_sha256"].keys() == receipt["sha256"].keys(), "Changed candidate list")
    rows = orders(receipt["sha256"], receipt["seed"])
    require(rows == receipt["orders"], "Changed reader order")
    decoded = {}
    for reader, row in rows.items():
        folder = out / reader
        require(not folder.is_symlink(), "Use standalone reader folders")
        labels = {str(i): key for i, key in enumerate(row, 1)}
        expected = {f"{i}.png": receipt["sha256"][key] for i, key in labels.items()}
        expected["problem.md"] = receipt["question_sha256"]
        files = snapshot(folder)
        require(files.pop("verdict.json", None) and files == expected,
                f"{reader} must return only verdict.json alongside the unchanged packet")
        report = json.loads((folder / "verdict.json").read_text(), object_pairs_hook=unique_fields)
        require(isinstance(report, dict) and set(report) == {"answers", "preferred", "reason"},
                f"{reader} must supply answers, preferred and reason")
        answers, preferred = report["answers"], report["preferred"]
        require(isinstance(answers, dict) and answers.keys() == labels.keys(), "Answer every view")
        nonempty(answers, labels)
        nonempty(report, ["reason"])
        require(isinstance(preferred, list) and all(isinstance(i, str) and i in labels for i in preferred)
                and len(set(preferred)) == len(preferred), "Unknown or repeated preference")
        decoded[reader] = dict(answers={key: answers[i] for i, key in labels.items()},
                               preferred=[labels[i] for i in preferred], reason=report["reason"])
    save(out / "decoded.json", decoded)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(required=True)
    create = commands.add_parser("issue")
    create.set_defaults(func=issue)
    create.add_argument("out", type=Path)
    create.add_argument("--question", required=True, type=Path)
    create.add_argument("--image", required=True, action="append", metavar="KEY=FILE",
                        help="Repeat for two or four equal-size PNGs. Untagged images assume 288 dpi")
    create.add_argument("--seed", required=True, type=int)
    create.add_argument("--ppi", default=144, type=int)
    decode = commands.add_parser("read", description=(
        'Each verdict.json needs "answers" by visible number, a "preferred" list '
        '(multiple numbers for a tie, [] for no preference) and a "reason". Use strings throughout.'
    ))
    decode.set_defaults(func=read)
    decode.add_argument("out", type=Path)
    args = vars(cli.parse_args())
    try:
        args.pop("func")(**args)
    except (OSError, ValueError, KeyError, TypeError) as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
