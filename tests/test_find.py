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

    def test_catalog_separates_origins(self):
        seeds = {row["id"] for row in read("recipes.json")}
        examples = set(read("reviews.json")["examples"])
        patterns = set(read("patterns.json"))
        rows = search()
        self.assertEqual({row["id"] for row in rows}, seeds | examples | patterns)
        for row in rows:
            self.assertTrue((ROOT / row["source"]).is_file())
        measured = search("--object", "time-series", "--evidence", "observed_data")
        self.assertTrue(measured)
        self.assertTrue(all(r["evidence_meaning"] == "admissible" for r in measured))
        self.assertTrue(all(r["kind"] != "illustration" for r in measured))
        demo = search("--object", "time_series", "--evidence", "synthetic")
        self.assertIn("origin", {r["evidence_meaning"] for r in demo})

    def test_intersection_and_scope(self):
        rows = search("--position", "intro", "--role", "expose_failure")
        self.assertEqual({r["kind"] for r in rows}, {"illustration", "seed", "pattern"})
        seed = next(row for row in rows if row["id"] == "controlled-contrast")
        self.assertNotIn("residual plane", str(seed["feedback"]))
        rows = search("--object", "time_series", "--object", "matrix")
        self.assertTrue(rows)
        for row in rows:
            self.assertTrue({"time_series", "matrix"} <= set(row["tags"]["object"]))
        self.assertEqual(search("--object", "image", "--object", "resource"), [])

    def test_coverage_boundaries(self):
        report = search("--coverage")
        self.assertEqual(report["profile"]["slides"]["level"], "guidance")
        for name in ("causal", "topological", "multiscale", "counterfactual",
                     "multivariate", "relational", "landscape"):
            self.assertTrue(report["perspective"][name]["patterns"])
            self.assertFalse(report["perspective"][name]["accepted"])
            self.assertTrue(search("--perspective", name))
        self.assertTrue(search("--profile", "gallery"))
        self.assertEqual(search("--profile", "slides"), [])

    def test_reference_provenance(self):
        direct = search("--reference", "user-ref-11")["records"][0]
        self.assertFalse(direct["original_raster_viewed_here"])
        self.assertIn("Fig. 1", direct["publication_view"]["locator"])
        parts = search("--reference", "user-ref-04")["reusable_components"]["user-ref-04"]
        self.assertTrue({"matrix", "zoom", "mapping"} <= set(parts))
        audit = search("--reference", "DPCache")["records"][0]
        self.assertIsNone(audit["publication_view"])
        self.assertTrue(search("--reference", "attention")["records"])

    def test_invalid_tag(self):
        result = run_cli("--evidence", "unverified", check=False)
        self.assertEqual(result.returncode, 2)
        self.assertIn("unknown evidence", result.stderr)


if __name__ == "__main__":
    unittest.main()
