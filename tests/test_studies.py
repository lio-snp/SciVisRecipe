"""Check scientific invariants and retrieval independently of the screen reviews."""
from html.parser import HTMLParser
import json
import runpy
import subprocess
import sys
import unittest
from urllib.parse import urlsplit

import numpy as np

from scripts import library, reuse
from scripts.lineage import ancestry
from scripts.planning import select

ROOT = library.ROOT


def drawing(path):
    return runpy.run_path(str(ROOT / path / 'draw.py'))


def recommendations(task):
    decisions = select(task)["candidates"]
    library.attach_examples(decisions, task)
    return [row["version"] for c in decisions for row in c["visual_guidance"].get("studies", [])]


class ScientificBindings(unittest.TestCase):
    def test_equal_lengths_distinct_membership(self):
        d = drawing('studies/error-geometry')
        e, scores = d["values"]()
        np.testing.assert_array_equal(e, [[3, 4], [4, -3]])
        np.testing.assert_allclose(np.linalg.norm(e, axis=1), [5, 5])
        u, v = [np.array(x)/5 for x in ([3, 4], [4, -3])]
        inverse = np.linalg.inv(36*np.outer(u, u) + 4*np.outer(v, v))
        np.testing.assert_allclose(scores**2, np.diag(e @ inverse @ e.T))
        np.testing.assert_array_equal(scores <= 1, [True, False])

    def test_independent_channel_reduction(self):
        x, y = drawing("studies/channel-sum")["trace"]()
        self.assertEqual(x.shape, (2, 7, 9))
        np.testing.assert_array_equal(y, x[1] - x[0])
        np.testing.assert_array_equal(y[3], [-1, -4, -6, -4, 0, 4, 6, 4, 1])
        np.testing.assert_array_equal(x[:, 3, 6], [1, 7])

    def test_saddle_and_identical_readouts(self):
        d = drawing('studies/drainage-ridge')
        d['check']()
        for name, sign in [('A', -1), ('R', 0), ('B', 1)]:
            state = d['state'](name, .5)
            self.assertAlmostEqual(state[0], sign*.833, places=3)
            self.assertAlmostEqual(d['potential'](*state), .229 if sign else 1.135, places=3)

    def test_count_then_fork(self):
        mask, tiles, z, scores, depth, loss, squared = drawing('studies/dual-head-loss')['compute']()
        independent = [mask[r:r+4, c:c+4] for r in (0, 4) for c in range(0, 16, 4)]
        np.testing.assert_array_equal(tiles, independent)
        np.testing.assert_array_equal(z, [tile.sum() for tile in independent])
        np.testing.assert_allclose(scores, [2.75, -.25, -2.75])
        self.assertEqual(depth, 1.75)
        self.assertAlmostEqual(loss + squared, np.log(np.exp(scores - scores[0]).sum()) + .25)

    def test_spot_sign_and_threshold(self):
        d = drawing("research/spot-registration")
        for case, expected in [('A', (2, -1, 7/9)), ('B', (1, 2, 13/9))]:
            counts = d['frame'](*d['CENTERS'][case])
            self.assertEqual(counts.sum(), 256)
            e, s = d['measure'](counts)
            np.testing.assert_allclose([*e, s], expected)


class Retrieval(unittest.TestCase):
    def test_transfer_replay_only_adds_scoped_advice(self):
        base = ROOT / 'research/spot-registration'
        initial = json.loads((base / 'selection.json').read_text())
        current = json.loads(subprocess.check_output(
            [sys.executable, str(ROOT / 'scripts/find.py'), '--task', str(base / 'brief.json'), '--json']))
        self.assertFalse({'lineage', 'recipe', 'pattern'} & current['task'].keys())
        first, second = current['candidates']
        self.assertEqual([first['id'], second['id']], ['field-location', 'error-geometry'])
        self.assertNotIn('studies', first['visual_guidance'])
        self.assertEqual(second['visual_guidance']['studies'][0]['version'], 'error-geometry@2')
        note = second['feedback'].pop()
        self.assertEqual((note['id'], note['adjustment']), ('image-row-direction', 0))
        study = second['visual_guidance']['studies'][0]
        self.assertIsNone(study['figure'])
        self.assertEqual(study['reuse']['use'], 'logic')
        self.assertEqual(reuse.guide_task(initial), current)
        task = current["task"]
        task["inputs"].remove('id_map')
        self.assertFalse(recommendations(task))

    def test_require_local_inputs_beyond_pattern_eligibility(self):
        def brief(relation, objects, inputs):
            return dict(claim="Claim", prior="Prior", gap="Gap", evidence="synthetic",
                        position="method", audience="specialist", purpose="research",
                        role="explain_mechanism", relation=relation, objects=objects, inputs=inputs)

        for key, task, remove in [
            ("channel-sum", brief("transformation", ["tensor"], [
                "operation", "ports", "equation", "term_map", "axis_indices", "values", "shared_frame"]),
             "shared_frame"),
            ("drainage-ridge", brief("state_change", ["trajectory"], [
                "coordinates", "field_definition", "locations", "id_map", "ordered_states"]), "ordered_states"),
            ("dual-head-loss", brief("dependence", ["model_module"], [
                "edge_types", "operation", "ports"]), "ports")
        ]:
            self.assertIn(key+"@2", recommendations(task))
            task["inputs"].remove(remove)
            self.assertNotIn(key+"@2", recommendations(task))
        pointer = json.loads((ROOT / 'golden/pointer/brief.json').read_text())
        self.assertEqual(recommendations(pointer), [])

    def test_lessons_are_searchable_by_source(self):
        for key, recipe in library.studies().items():
            self.assertIn(key+'@1', ancestry(key+'@2'))
            source = recipe["references"][0]
            results = list(library.search('atlas', recipe['lesson']))
            self.assertIn(source, {r['id'] for r in results})
            self.assertEqual(library.catalog("L4")[recipe["composition"]]["placed_variant"], recipe["source"])


class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.targets = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        for field, value in attrs:
            if field == 'id':
                self.ids.add(value)
            if field in {'href', 'src'} and not urlsplit(value).scheme:
                self.targets.append(urlsplit(value))


class StylebookNavigation(unittest.TestCase):
    def test_all_local_targets_and_html_fragments(self):
        pages = {p: Links(p) for p in (ROOT / "stylebook").rglob("*.html")}
        for path, html in pages.items():
            for url in html.targets:
                target = (path.parent / url.path).resolve() if url.path else path
                self.assertTrue(target.is_file(), (path, url))
                if target in pages and url.fragment:
                    self.assertIn(url.fragment, pages[target].ids, (path, url))
