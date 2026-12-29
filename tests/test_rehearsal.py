"""Exposure and provenance checks, independent of design quality."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

from scripts import rehearse


class RehearsalTest(unittest.TestCase):
    def test_archived_baseline_resolves_to_the_public_commit(self):
        baseline = "6d367fbc391ea94494c03ccba382ef1f943d3e5b"
        current = "57384ddf109de9d9fb980e0d24fdf499ad8d109b"
        for rev in (baseline, baseline[:7], current):
            self.assertEqual(rehearse.commit(rev), current)
        self.assertEqual(len(rehearse.commit("HEAD")), 40)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "trial"
        self.brief = self.root.parent / "problem.md"
        self.brief.write_text("How do different periods change neighbors at the same phase?")

    def prepare(self, *exclude):
        rehearse.prepare(self.root, self.brief, list(exclude), competition=False)
        return rehearse.checked(self.root)["B"]["history"]

    def intent(self, priority="explain"):
        research = dict(
            reader_task="trace two relationships",
            invariant="membership",
            change="the grouping",
            false_reading="similarity by amplitude",
            evidence="indexed values",
            priority=priority,
            secondary="individual values",
        )
        rehearse.save(self.root / "B/intent.json", research)
        rehearse.intent(self.root, "B")

    def request(self, key, number=1):
        reason = dict(correspondence="same element across views", test="can we trace it?")
        rehearse.save(self.root / f"B/request-{number}.json", {key: reason})
        rehearse.inspect(self.root, "B")

    def choose(self, key, transfer=False):
        move = dict(
            decision="reject",
            scope="composition",
            without="membership is easier to read",
            observation="linked samples",
            principle="stable identity",
            where="an aligned axis would hide membership",
            limit="not a time lookup",
        )
        design: dict = dict(
            first_read="A point changes groups",
            tradeoff="preserve groups over time lookup",
            alternative="follow one lag",
            preference=None,
            preference_reason="no relevant condition",
            consulted={key: move},
            no_scene_reason="The prior needs a measurement absent here.",
        )
        if transfer:
            move["decision"] = "use"
            del design["no_scene_reason"]
            design["scene"] = dict(
                lead=key,
                entry=dict(source="point", target="sample"),
                operation=dict(source="reorder", target="regroup"),
                consequence=dict(source="two paths", target="two neighborhoods"),
                without_labels="a common origin and two directions",
                secondary_home="caption",
                source_box=[0.1, 0.2, 0.8, 0.9],
                target_box=[0.25, 0, 0.75, 1],
            )
        rehearse.save(self.root / "B/plan.json", design)

    def draw(self, arm):
        folder = self.root / arm
        (folder / "choice.md").write_text("Test fixture")
        (folder / "draw.py").write_text("# fixture")
        Image.new("RGB", (40, 20)).save(folder / "figure.png")

    def test_paper_reading_and_rendered_alternative_stay_distinct(self):
        from scripts.discovery import browse

        query = "Which changes persist on a new clock?"
        options = browse(query)["unranked"]
        self.assertTrue({"depth-contrast", "shared-context"} <= options.keys())
        examples = browse(query, ["depth-contrast", "shared-context",
                                  "translation-probe", "head-join"])["inspect"]
        revised = {"translation-probe": "sweep.png", "head-join": "unboxed.png"}
        for key, row in examples.items():
            self.assertFalse(row["evidence_for_claim"])
            if key in revised:
                self.assertTrue(row["details"]["paper_composition"])
                self.assertEqual(Path(row["image"]).name, revised[key])
                self.assertIn("Post-feedback", row["details"]["rendered_example"])
                self.assertTrue((rehearse.ROOT / row["image"]).is_file())
            else:
                self.assertIsNone(row["image"])
                self.assertNotIn("rendered_example", row["details"])
                self.assertEqual(row["reuse"]["use"], "logic")
        pack = self.prepare("PointNet", "1512.03385", "ResNet", "1710.10903", "zhang19a")
        for row in pack["examples"].values():
            self.assertNotIn(row["name"], examples)

    def test_paper_siblings_and_visual_aliases_are_withheld(self):
        pack = self.prepare("spci-f5", "posed-views", "U-Net")
        self.assertTrue({"nerf", "unet", "spci"} <= set(pack["excluded_families"]))
        self.assertEqual([p.name for p in (self.root / "A").iterdir()], ["problem.md"])
        self.assertEqual(
            (self.root / "A/problem.md").read_bytes(), (self.root / "B/problem.md").read_bytes()
        )
        self.assertEqual([p.name for p in (self.root / "B").iterdir()], ["problem.md"])
        self.assertNotIn("direct", pack)
        self.intent()
        self.assertFalse((self.root / "B/history").exists())
        self.assertNotIn("nerf", (self.root / "B/questions.json").read_text().lower())
        for row in pack["examples"].values():
            self.assertTrue(
                set(row["references"]).isdisjoint({"nerf-1", "nerf-2", "unet-1", "spci-f4", "spci-f5"})
            )
        with self.assertRaises(ValueError):
            rehearse.reveal(self.root, self.brief, "fixture")

    def test_zero_match_does_not_preclude_rejection_or_analogy(self):
        pack = self.prepare("TimesNet")
        self.intent()
        key = next(iter(pack["examples"]))
        self.request(key)
        self.choose(key)
        rehearse.plan(self.root, "B")
        lock = json.loads((self.root / "B.plan.json").read_text())
        self.assertEqual(lock["routes"], {key: dict(decision="reject", scope="composition")})
        self.draw("A")
        rehearse.freeze(self.root, "A")
        original = self.root.parent / "paper.png"
        Image.new("RGB", (12, 18)).save(original)
        with self.assertRaisesRegex(ValueError, "Freeze every"):
            rehearse.reveal(self.root, original, "fixture p.1")
        self.draw("B")
        rehearse.freeze(self.root, "B")
        rehearse.reveal(self.root, original, "fixture p.1")
        self.draw("C")
        review = dict.fromkeys(
            [
                "A",
                "B",
                "exposure",
                "first_read",
                "scientific_check",
                "gap_to_original",
                "writeback",
                "new_task_probe",
                "limits",
            ],
            "fixture",
        )
        rehearse.save(self.root / "C/review.json", review)
        rehearse.close(self.root)
        self.assertIn("no quality", (self.root / "record.json").read_text())
        (self.root / "A/choice.md").write_text("post hoc")
        with self.assertRaisesRegex(ValueError, "Changed frozen"):
            rehearse.checked(self.root)

    def test_commitment_must_precede_art_and_survive_edits(self):
        pack = self.prepare("timesnet")
        self.intent()
        self.request(next(iter(pack["examples"])))
        self.choose("unseen")
        with self.assertRaisesRegex(ValueError, "Account for every"):
            rehearse.plan(self.root, "B")
        (self.root / "B/plan.json").unlink()
        self.choose(next(iter(pack["examples"])))
        self.draw("B")
        with self.assertRaisesRegex(ValueError, "before producing"):
            rehearse.plan(self.root, "B")
        with self.assertRaisesRegex(ValueError, "Lock history"):
            rehearse.freeze(self.root, "B")
        (self.root / "B/problem.md").write_text("changed")
        with self.assertRaisesRegex(ValueError, "Changed input"):
            rehearse.checked(self.root)

    def test_no_lexical_fallback_and_no_unrequested_history(self):
        with patch("scripts.library.relationship_matches", side_effect=AssertionError):
            pack = self.prepare("wire-test")
            one, two, *rest = list(pack["examples"])
            with self.assertRaisesRegex(ValueError, "Lock intent"):
                rehearse.inspect(self.root, "B")
            self.intent()
            self.request(one)
            self.request(two, 2)
            history = self.root / "B/history"
            self.assertEqual({p.stem for p in history.glob("*.png")}, {one, two})
            self.assertTrue(rest)
            self.choose(one)
            with self.assertRaisesRegex(ValueError, "Account for every"):
                rehearse.plan(self.root, "B")
            (self.root / "B/request-1.json").write_text("{}")
            with self.assertRaisesRegex(ValueError, "Changed input"):
                rehearse.checked(self.root)

    def test_withheld_art_is_not_a_composition(self):
        pack = self.prepare("unseen problem")
        key = next(k for k, row in pack["examples"].items() if row["name"] == "shared-context")
        self.intent()
        self.request(key)
        self.assertFalse((self.root / "B/history" / (key + ".png")).exists())
        self.choose(key, transfer=True)
        with self.assertRaisesRegex(ValueError, "Logic only"):
            rehearse.plan(self.root, "B")

    def test_unavailable_reference_never_unlocks_artwork(self):
        self.prepare("TimesNet")
        self.intent()
        with self.assertRaisesRegex(ValueError, "Unknown example"):
            self.request("cycle-fold")
        self.assertFalse((self.root / "B/history").exists())

    def test_lead_drives_the_drawing_handoff_and_the_frozen_check(self):
        pack = self.prepare("example-holdout")
        key = next(iter(pack["examples"]))
        self.intent()
        self.request(key)
        self.choose(key, transfer=True)
        folder = self.root / "B"
        rehearse.plan(self.root, "B")
        handoff = json.loads((folder / "compose.json").read_text())
        self.assertEqual(handoff["reference"], f"history/{key}.png")
        self.assertIn("operation", handoff["action"])
        self.assertEqual(handoff["check_before_drawing"]["guard_against"], "similarity by amplitude")
        self.assertTrue((folder / "source-focus.png").is_file())
        self.draw("B")
        rehearse.freeze(self.root, "B")
        focus = self.root / "B.focus.png"
        with Image.open(focus) as image:
            self.assertEqual(image.size, (20, 20))
        rehearse.checked(self.root)
        focus.write_bytes(b"replacement")
        with self.assertRaisesRegex(ValueError, "Changed focus"):
            rehearse.checked(self.root)

    def test_rejected_or_unmapped_lead_cannot_claim_transfer(self):
        key = next(iter(self.prepare("example-holdout")["examples"]))
        self.intent("lookup")
        self.request(key)
        self.choose(key, transfer=True)
        path = self.root / "B/plan.json"
        design = json.loads(path.read_text())
        scene = design["scene"]
        invalid: list[tuple[dict, str]] = [
            (dict(lead="unseen"), "used composition"),
            (dict(operation={}), "Explain source"),
            (dict(target_box=[0, 1, 0, 1]), "positive"),
        ]
        for change, error in invalid:
            path.write_text(json.dumps(dict(design, scene={**scene, **change})))
            with self.assertRaisesRegex(ValueError, error):
                rehearse.plan(self.root, "B")
        path.write_text(json.dumps(dict(design, scene=None)))
        with self.assertRaisesRegex(ValueError, "used composition"):
            rehearse.plan(self.root, "B")
        design["consulted"][key]["decision"] = "reject"
        path.write_text(json.dumps(design))
        with self.assertRaisesRegex(ValueError, "rejected"):
            rehearse.plan(self.root, "B")
        design["consulted"][key]["decision"] = "use"
        path.write_text(json.dumps(design))
        rehearse.plan(self.root, "B")
        self.assertIn("exact lookup", (self.root / "B/compose.json").read_text())

    def competition(self):
        rehearse.prepare(self.root, self.brief, ["wire-test"])
        folder = self.root / "B"
        key = next(iter(rehearse.checked(self.root)["B"]["history"]["examples"]))
        rehearse.save(folder / "intent.json", dict.fromkeys(
            ("reader_task", "invariant", "change", "false_reading", "evidence", "secondary",
             "unaided", "priority"), "explain"))
        rehearse.intent(self.root, "B")
        if (folder / "reading-check.json").exists():
            rehearse.save(folder / "primary.json", dict(test="other", witness="same phase",
                                                        answer="same column", failure="mixed phase"))
        self.request(key)
        (folder / "options").mkdir()
        options = {}
        for i, name in enumerate(rehearse.OPTIONS):
            stem = folder / "options" / name
            Image.new("RGB", (32, 24), (i * 60, 0, 0)).save(stem.with_suffix(".png"))
            # An export-header fixture tests the same limited resource check as render.py.
            stem.with_suffix(".pdf").write_bytes(b"%PDF-1.4\n/MediaBox [0 0 32 24] /BaseFont /ABCDEF+" + json.loads(
                (folder/"appearance.json").read_text())["regular"]["postscript"].encode() + b"\n")
            options[name] = dict(idea=name, cost="duration", style="stroke encodes split",
                                 sources=[key] if i else [], focus=[.25, 0, .75, 1], result=[.5, .6])
        rehearse.save(folder / "options.json", options)
        return folder, key

    def test_containment_and_default_font_substitution(self):
        folder, _ = self.competition()
        path = folder / "options.json"
        options = json.loads(path.read_text())
        options["one"]["result"] = [.8, .2]
        path.write_text(json.dumps(options))
        with self.assertRaisesRegex(ValueError, "Outcome outside"):
            rehearse.compare(self.root, "B")
        (folder / "options/three.pdf").write_bytes(b"%PDF-1.4\n/BaseFont /ABCDEF+DejaVuSans")
        with self.assertRaisesRegex(ValueError, "Unexplained"):
            rehearse.compare(self.root, "B")
        (folder / "font-exception.md").write_text("DejaVuSans was in an earlier rendering.")
        with self.assertRaisesRegex(ValueError, "Only C"):
            rehearse.compare(self.root, "B")

    def test_compare_preserves_all_options_even_when_history_loses(self):
        import shutil

        folder, key = self.competition()
        rehearse.compare(self.root, "B")
        with Image.open(folder / "checks/one-removed.png") as im:
            self.assertEqual(im.getpixel((14, 5)), (255, 255, 255))
            self.assertEqual(im.getpixel((2, 5)), (0, 0, 0))
        self.choose(key)
        path = folder / "plan.json"
        plan = json.loads(path.read_text())
        plan.update(selected="one", style_evidence="line weight", history_delta="no transfer",
                    reverse={k: dict(alone="order", removed="lost", answers=False, verdict="miss")
                             for k in rehearse.OPTIONS})
        path.write_text(json.dumps(plan))
        with self.assertRaisesRegex(ValueError, "selected focus"):
            rehearse.plan(self.root, "B")
        plan["reverse"]["one"]["answers"] = True
        plan["reading"] = {k: dict(visible=True, seen="same phase", cost="count rows", vs_one="same")
                           for k in rehearse.OPTIONS}
        path.write_text(json.dumps(plan))
        rehearse.plan(self.root, "B")
        self.draw("B")
        shutil.copy(folder / "options/one.pdf", folder / "figure.pdf")
        with self.assertRaisesRegex(ValueError, "selected candidate"):
            rehearse.freeze(self.root, "B")
        shutil.copy(folder / "options/one.png", folder / "figure.png")
        rehearse.freeze(self.root, "B")
        with self.assertRaisesRegex(ValueError, "Freeze A"):
            rehearse.finalists(self.root)
        baseline = self.root / "A"
        self.draw("A")
        shutil.copytree(folder / "options", baseline / "options")
        for ext in ("pdf", "png"):
            shutil.copy(baseline / f"options/three.{ext}", baseline / f"figure.{ext}")
        rehearse.freeze(self.root, "A")
        rehearse.finalists(self.root)
        private = self.root / "final.reader"
        self.assertEqual({p.name for p in private.iterdir()}, {"problem.md", "J.png", "K.png"})
        receipt = json.loads((self.root / "final.blind.json").read_text())
        label = next(code for code, arm in receipt["key"].items() if arm == "A")
        with Image.open(private / (label + ".png")) as preview:
            self.assertEqual(preview.getpixel((0, 0))[0], 120)
        rehearse.save(private / "verdict.json", dict(
            exposure="only these two images", reason="one visible comparison", preferred=[label],
            readings={code: dict(answer="sign", cost="scan") for code in receipt["key"]}))
        rehearse.readback(self.root, "final")
        self.assertEqual(json.loads((self.root / "final.readback.json").read_text())["preferred"], ["A"])
        (folder / "options/two.png").write_bytes(b"replaced")
        with self.assertRaisesRegex(ValueError, "Changed input"):
            rehearse.checked(self.root)

    def test_reading_test_guards_primary_but_allows_rejection_and_simplification(self):
        primary = {"witness": "near tie"}
        notes = {k: dict(visible=True, seen="two endpoints", cost="trace a series", vs_one="same")
                 for k in rehearse.OPTIONS}
        rehearse.check_reading(primary, notes, "one")
        with self.assertRaisesRegex(ValueError, "lower_reading_cost"):
            rehearse.check_reading(primary, notes, "two")
        notes["two"]["lower_reading_cost"] = "no key lookup"
        rehearse.check_reading(primary, notes, "two")
        notes["two"].update(vs_one="worse", seen="rank only")
        with self.assertRaisesRegex(ValueError, "near tie"):
            rehearse.check_reading(primary, notes, "two")
        notes["three"].update(vs_one="better", seen="two separate lines")
        with self.assertRaisesRegex(ValueError, "stronger"):
            rehearse.check_reading(primary, notes, "one")
        rehearse.check_reading(primary, notes, "three")
        notes["three"]["visible"] = False
        with self.assertRaisesRegex(ValueError, "near tie"):
            rehearse.check_reading(primary, notes, "three")

    def test_placement_uses_pdf_extent(self):
        folder = self.root
        (folder / "options").mkdir(parents=True)
        for key in rehearse.OPTIONS:
            Image.new("RGB", (320, 240), "red").save(folder / "options" / (key + ".png"))
        path = folder / "proof.png"
        rehearse.placed_options(folder, {k: {"points": [80, 60]} for k in rehearse.OPTIONS}, path)
        with Image.open(path) as sheet:
            self.assertEqual(sheet.size, (252, 294))
            self.assertEqual(sheet.getpixel((60, 25)), (255, 0, 0))
            self.assertEqual(len(set(sheet.getpixel((180, 25)))), 1)

    def test_independent_read_is_coded_and_preserves_provisional_choice(self):
        folder, key = self.competition()
        rehearse.compare(self.root, "B")
        rehearse.blind(self.root, "B", "two")
        private = self.root / "B.reader"
        self.assertEqual({p.name for p in private.iterdir()}, {"problem.md", "J.png", "K.png", "L.png"})
        mapping = json.loads((self.root / "B.blind.json").read_text())["key"]
        self.assertEqual(set(mapping.values()), set(rehearse.OPTIONS))
        for code, name in mapping.items():
            with Image.open(private / (code + ".png")) as im:
                self.assertEqual(im.getpixel((0, 0))[0], 60 * rehearse.OPTIONS.index(name))
        self.choose(key)
        with self.assertRaisesRegex(ValueError, "independent reading"):
            rehearse.plan(self.root, "B")
        verdict = dict(exposure="brief and PNGs", preferred=["K"], reason="visible zero",
                       readings={k: dict(answer="tie", cost="axis") for k in mapping})
        rehearse.save(private / "verdict.json", verdict)
        rehearse.readback(self.root, "B")
        receipt = folder / "checks/independent.json"
        result = json.loads(receipt.read_text())
        self.assertEqual(result["provisional"], "two")
        self.assertEqual(result["preferred"], [mapping["K"]])
        with self.assertRaisesRegex(ValueError, "reader_response"):
            rehearse.plan(self.root, "B")
        receipt.write_text("{}")
        with self.assertRaisesRegex(ValueError, "Changed input"):
            rehearse.checked(self.root)
