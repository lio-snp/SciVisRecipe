"""Exercise public, private and unresolved references without network access."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]


def locate(*args, check=True):
    return subprocess.run([sys.executable, str(ROOT / "scripts/references.py"), *args],
                          cwd=ROOT / "tests", capture_output=True, text=True, check=check)


class SourceLocations(unittest.TestCase):
    def test_location_is_not_a_viewing_claim(self):
        public = json.loads(locate("user-ref-04").stdout)
        self.assertEqual(public["kind"], "public_pdf")
        self.assertTrue(public["url"].endswith("#page=2"))
        self.assertIn("Fig. 1", public["locator"])
        audit = json.loads(locate("user-ref-10").stdout)
        self.assertEqual(audit["kind"], "audit_only")
        self.assertNotIn("url", audit)
        self.assertNotIn("path", audit)
        self.assertNotEqual(locate("no-such-id", check=False).returncode, 0)

    def test_private_map_is_explicit_and_external(self):
        with TemporaryDirectory() as scratch:
            index = Path(scratch) / "map.json"
            asset = index.parent / "example.webp"
            index.write_text(json.dumps({"user-ref-04": asset.name}))
            args = ("user-ref-04", "--private-map", str(index))
            self.assertNotEqual(locate(*args, check=False).returncode, 0)
            asset.touch()  # The resolver checks location, never reads the image.
            row = json.loads(locate(*args).stdout)
            self.assertEqual(row["kind"], "private_file")
            self.assertEqual(Path(row["path"]), asset.resolve())
            self.assertNotIn("pdf_sha256", row)
            index.write_text(json.dumps({"user-ref-04": str(ROOT / "README.md")}))
            self.assertNotEqual(locate(*args, check=False).returncode, 0)
            self.assertNotEqual(locate("user-ref-11", "--private-map", str(index), check=False).returncode, 0)

    def test_observation_and_application_stay_separate(self):
        refs = json.loads((ROOT / "knowledge/references.json").read_text())["records"]
        uses = json.loads((ROOT / "knowledge/adaptations.json").read_text())["records"]
        for row in refs:
            view = row["publication_view"]
            if view:
                self.assertFalse({"transfer", "limit"}.intersection(view))
                self.assertTrue(view["composition"]["complementarity"])
        self.assertGreaterEqual(len({item["recipe"] for item in uses
                                     if item["reference"] == "user-ref-02"}), 2)


if __name__ == "__main__":
    unittest.main()
