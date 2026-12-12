"""Catalog consistency and search behavior. Visual review is separate."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(filename):
    return json.loads((ROOT / "knowledge" / filename).read_text(encoding="utf-8"))


def run_cli(*args, check=True):
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts/find.py"), *args],
        cwd=ROOT / "tests", capture_output=True, text=True, check=check,
    )


def search(*args):
    return json.loads(run_cli("--json", *args).stdout)


class CatalogSearch(unittest.TestCase):
    def test_vocabulary(self):
        index = read("index.json")
        listing = search("--list")
        vocab = listing["vocabulary"]
        self.assertEqual(set(vocab), {
            "position", "role", "object", "perspective", "composition", "evidence", "profile"
        })
        design = read("design.json")
        for dim in ("position", "profile"):
            self.assertEqual(set(vocab[dim]), set(design[dim + "s"]))
        for dim, aliases in listing["aliases"].items():
            self.assertTrue(set(aliases.values()) <= set(vocab[dim]))
        self.assertEqual(len(listing["families"]), 12)
        perspectives = set()
        for family in listing["families"]:
            self.assertTrue(family["use"] and family["avoid"] and family["tags"])
            perspectives.update(family["tags"])
        self.assertEqual(perspectives, set(vocab["perspective"]))
        for key, tags in index["recipes"].items():
            self.assertEqual(set(tags), set(vocab), key)
            for dim, values in tags.items():
                self.assertTrue(values and set(values) <= set(vocab[dim]), (key, dim))

    def test_catalog_and_feedback_links(self):
        seeds = {record["id"] for record in read("recipes.json")}
        examples = {p.parent.name for p in (ROOT / "examples").glob("*/recipe.json")}
        self.assertTrue({"residual-shell", "spectral-filter", "patch-router"} <= examples)
        rows = search()
        self.assertEqual({row["id"] for row in rows}, seeds | examples)
        feedback = read("feedback.json")["records"]
        for row in rows:
            self.assertTrue((ROOT / row["source"]).is_file())
            self.assertEqual(row["feedback"], [r for r in feedback if row["id"] in r["recipes"]])

    def test_intersection_and_order(self):
        rows = search("--position", "intro", "--role", "expose_failure")
        self.assertEqual(rows[0]["id"], "residual-shell")
        self.assertIn("controlled-contrast", [r["id"] for r in rows])
        self.assertTrue(rows[0]["feedback"])
        self.assertIn(rows[0]["feedback"][0]["lesson"], run_cli("--object", "time-series").stdout)
        self.assertEqual(search("--object", "time_series", "--object", "matrix"), [])
        self.assertEqual(search("--evidence", "heldout_result", "--role", "expose_failure"), [])

    def test_theory_and_method(self):
        theory = search("--position", "theory", "--object", "matrix", "--perspective", "geometric")
        self.assertEqual(theory[0]["id"], "spectral-filter")
        method = search("--profile", "framework", "--composition", "sample-led-trace")
        self.assertEqual(method[0]["id"], "patch-router")

    def test_reference_provenance(self):
        direct = search("--reference", "user-ref-11")["records"][0]
        self.assertFalse(direct["original_raster_viewed_here"])
        self.assertIn("Fig. 1", direct["publication_view"]["locator"])
        audit = search("--reference", "DPCache")["records"][0]
        self.assertIsNone(audit["publication_view"])
        self.assertTrue(search("--reference", "attention")["records"])

    def test_invalid_tag(self):
        result = run_cli("--evidence", "unverified", check=False)
        self.assertEqual(result.returncode, 2)
        self.assertIn("unknown evidence", result.stderr)


if __name__ == "__main__":
    unittest.main()
