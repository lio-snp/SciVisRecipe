"""Keep historical judgments available without treating them as current preferences."""
import unittest
from unittest.mock import patch

from scripts import lineage


ROWS = {row["id"]: row for row in lineage.FEEDBACK["records"]}


class FeedbackPolicy(unittest.TestCase):
    def test_owner_packet_excludes_local_and_unreviewed_advice(self):
        preferences = {row["id"] for row in lineage.owner_preferences()}
        self.assertTrue({"compare-before-reveal", "head-identifiers-above", "trace-continuity"} <= preferences)
        self.assertTrue({"habitat-hues", "style-shortfall", "width-comparator-switch"}.isdisjoint(preferences))
        local = lineage.feedback_for("habitat-links@2", {"objects": ["graph"]})
        self.assertIn("habitat-hues", {row["id"] for row in local})
        self.assertEqual(ROWS["habitat-hues"]["use"], "local")

    def test_old_score_and_layout_advice_stay_in_history(self):
        self.assertEqual(ROWS["compress-familiar-detail"]["former_adjustment"], -2)
        for old in ("compress-familiar-detail", "aligned-status-review", "stage-label-ownership",
                    "trace-membership-before-span"):
            row = ROWS[old]
            with self.subTest(old=old):
                self.assertEqual(row["use"], "retired")
                self.assertTrue(row["retired_reason"])
                self.assertFalse(lineage.feedback_for(row["targets"][0], row["applies"], [row]))
        lineage.validate()

    def test_revised_checks_keep_scientific_conditions(self):
        for old, detail in (("aligned-status-review", "eligibility"),
                            ("stage-label-ownership", "common base"),
                            ("trace-membership-before-span", "padded taps")):
            row = ROWS[old]
            fresh = ROWS[row["replaced_by"]]
            self.assertEqual(fresh["use"], "check")
            for field in ("targets", "encodings", "applies", "exclude", "inherit"):
                self.assertEqual(row.get(field), fresh.get(field))
            notes = lineage.feedback_for(row["targets"][0], row["applies"])
            self.assertIn(fresh["id"], {note["id"] for note in notes})
            self.assertIn(detail, fresh["lesson"])
            self.assertNotIn(row["lesson"], {note["lesson"] for note in notes})

    def test_invalid_records_cannot_act_before_validation(self):
        owner = ROWS["ordered-effect-loss"]
        unreviewed = {k: v for k, v in owner.items() if k != "use"}
        check = ROWS["width-comparator-switch"]
        for row in (unreviewed, dict(owner, source=""), dict(owner, author="owner-like model"),
                    dict(owner, adjustment=1),
                    dict(check, use="owner"), dict(check, decision="reselect"), dict(check, applies={}),
                    dict(ROWS["patch-router-v1"], inherit=True)):
            with self.subTest(row=row["id"]), patch.dict(lineage.FEEDBACK, records=[row]):
                self.assertFalse(lineage.owner_preferences())
                self.assertFalse(lineage.feedback_for(row["targets"][0], row["applies"]))
                with self.assertRaisesRegex(ValueError, row["id"]):
                    lineage.validate()
