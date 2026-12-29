"""Packet integrity and order balance do not establish reader independence."""

import itertools
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, PngImagePlugin

from scripts import ordered_read


class OrderedReadTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        self.out = base / "trial"
        self.question = base / "question.md"
        self.question.write_text("Which trace changes first?\n")
        self.images = []
        tags = PngImagePlugin.PngInfo()
        tags.add_text("Author", "private")
        for key in ["red", "green", "blue", "orange"]:
            path = base / f"{key}.png"
            Image.new("RGBA", (64, 32), key).save(path, pnginfo=tags, dpi=(288, 288))
            self.images.append(f"{key}={path}")

    def test_williams_balance_and_replay(self):
        for keys in ("AB", "ABCD"):
            rows = ordered_read.orders(keys, 81)
            self.assertEqual(rows, ordered_read.orders(reversed(keys), 81))
            for row in rows.values():
                self.assertCountEqual(row, keys)
            for column in zip(*rows.values()):
                self.assertCountEqual(column, keys)
            pairs = [pair for row in rows.values() for pair in zip(row, row[1:])]
            self.assertCountEqual(pairs, itertools.permutations(keys, 2))

    def test_cli_blinding_and_lossless_decoding(self):
        cli = [sys.executable, "-B", ordered_read.__file__]
        args = [part for value in self.images for part in ("--image", value)]
        subprocess.run([*cli, "issue", self.out, "--question", self.question,
                        *args, "--seed", "17", "--ppi", "144"], check=True)
        rows = json.loads((self.out / "key.json").read_text())["orders"]
        expected = {}
        for reader, row in rows.items():
            folder = self.out / reader
            self.assertCountEqual([path.name for path in folder.iterdir()],
                                  ["problem.md", "1.png", "2.png", "3.png", "4.png"])
            self.assertEqual((folder / "problem.md").read_bytes(), self.question.read_bytes())
            answers = {}
            for i, key in enumerate(row, 1):
                with Image.open(folder / f"{i}.png") as image:
                    self.assertEqual((image.mode, image.size, image.info), ("RGB", (32, 16), {}))
                    self.assertEqual(image.getpixel((0, 0)), Image.new("RGB", (1, 1), key).getpixel((0, 0)))
                answers[str(i)] = f"Reading {i}"
            prefs = {"r1": [], "r2": ["2", "1"]}.get(reader, ["3"])
            verdict = dict(answers=answers, preferred=prefs, reason="The crossing is visible")
            (folder / "verdict.json").write_text(json.dumps(verdict))
            expected[reader] = dict(answers=dict(zip(row, answers.values())),
                                    preferred=[row[int(i) - 1] for i in prefs], reason=verdict["reason"])
        subprocess.run([*cli, "read", self.out], check=True)
        with self.assertRaises(FileExistsError):
            ordered_read.read(self.out)
        with self.assertRaises(FileExistsError):
            ordered_read.issue(self.out, self.question, self.images, 81, 144)
        self.assertEqual(json.loads((self.out / "decoded.json").read_text()), expected)

    def test_tampering_and_invalid_verdicts_do_not_decode(self):
        ordered_read.issue(self.out, self.question, self.images[:2], 13, 144)
        verdict = dict(answers={"1": "left", "2": "right"}, preferred=[], reason="Neither")
        (self.out / "r1/verdict.json").write_text(json.dumps(verdict))
        path = self.out / "r2/verdict.json"
        with self.assertRaises(ValueError):
            ordered_read.read(self.out)
        for patch in [dict(answers={"1": "left"}), dict(answers={"1": " ", "2": "ok"}),
                      dict(preferred=["3"]), dict(preferred=["1", "1"]), dict(reason=" ")]:
            path.write_text(json.dumps(verdict | patch))
            with self.assertRaises(ValueError):
                ordered_read.read(self.out)
        path.write_text(json.dumps(verdict))
        for name in ["r2/problem.md", "r2/1.png", "key.json"]:
            target = self.out / name
            original = target.read_bytes()
            if name == "key.json":
                receipt = json.loads(original)
                receipt["orders"]["r2"].reverse()
                target.write_text(json.dumps(receipt))
            else:
                target.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                ordered_read.read(self.out)
            target.write_bytes(original)
        self.assertFalse((self.out / "decoded.json").exists())

    def test_reject_invalid_inputs_before_issuing(self):
        first = self.images[0]
        for specs in [self.images[:3], [first, first], [first, first.replace("red=", "alias=")]]:
            with self.assertRaises(ValueError):
                ordered_read.issue(self.out, self.question, specs, 13, 144)
        for size, dpi in [((32, 32), 288), ((64, 32), 144)]:
            Image.new("RGB", size).save(self.out.parent / "green.png", dpi=(dpi, dpi))
            with self.assertRaises(ValueError):
                ordered_read.issue(self.out, self.question, self.images[:2], 13, 144)
        self.assertFalse(self.out.exists())
