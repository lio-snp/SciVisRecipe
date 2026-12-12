"""Reading order is an authored argument, independent of the catalog order."""

import json
from pathlib import Path
import unittest

from scripts import portfolio


class PortfolioStory(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parents[1]
        self.paper = json.loads((root / "evals/comparisons/paper.json").read_text())
        self.paper["existing"] = [{"id": "Appendix", "covers": []}]
        self.paper["sequence"] = [
            dict(id="gap", insight="Follow each width.", joins="Target.", boundary="Paired only."),
            dict(id="Appendix", insight="Check operands.", joins="Method.", boundary="One horizon."),
        ]

    def test_sequence_requires_known_distinct_jobs(self):
        text = portfolio.markdown(portfolio.plan(self.paper))
        self.assertLess(text.index("Follow each width."), text.index("Check operands."))
        self.assertIn("One horizon.", text)
        for invalid in (
            dict(id="unknown"),
            dict(id="gap"),
            dict(insight="FOLLOW each  width."),
            dict(joins=""),
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                portfolio.check_sequence(
                    {
                        **self.paper,
                        "sequence": [self.paper["sequence"][0], {**self.paper["sequence"][1], **invalid}],
                    }
                )

    def test_show_both_options_without_promoting_the_first(self):
        comparison = self.paper["claims"][0]["comparison"]
        comparison["reference"]["pool"] = ["Base", "Other"]
        comparison.update(
            methods=list(comparison["identity"]),
            annotations=[80],
            reading=dict(
                first="Track widths.",
                primary=["trajectories"],
                local=["anchor_status"],
                table=["reference", "ratio", "exact"],
                locator="Appendix",
                caption="Read eligibility at the marked target.",
                verify="Check matching samples.",
            ),
        )
        report = portfolio.plan(self.paper)
        row = report["decisions"][0]
        self.assertIsNone(row["comparison"]["selected"])
        self.assertEqual(len(row["candidates"]), 2)
        row["candidates"].reverse()
        text = portfolio.markdown(report)
        for candidate in row["candidates"]:
            draw = candidate["plan"]
            for detail in (
                draw["option"],
                draw["support"],
                draw["table"],
                draw["allocation"]["compress"],
            ):
                self.assertIn(detail, text)
        self.assertEqual(text.count(comparison["reading"]["caption"]), 1)
        self.assertIn("Check matching samples.", text)
