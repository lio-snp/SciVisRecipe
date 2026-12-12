# Design at publication size

[design.json](../knowledge/design.json) separates the reader's task, publication size, style family and representation of a scientific object. The Survey supplied the single-column type scales, palette and layout heuristics. The earlier alignment audit supplied the double-column prototype ranges. Component dimensions and the resolved example settings are local design choices. These values carry no claim about measured reference fonts or reader preference.

## Choose the hierarchy

Start with the `job` and suggested `profile` in `positions[section]`. Choose a layout from the profile's alternatives after identifying what the reader must compare or trace. Record the choice in the recipe. If none fits, document a new layout with its evidence check and add it to the appropriate profile before resolving it.

| Paper location | Question for the reader | What determines the composition? |
|---|---|---|
| Introduction | Which observation challenges the current account? | A matched contrast can isolate one difference. A linked scene can locate a discrepancy. A sample trace can expose a failure. |
| Theory | What changes under the stated assumptions? | Use geometry when position carries meaning, aligned states when an operation changes a quantity. |
| Method | Which decision or dependency determines the output? | Follow an instance if continuity matters. Expand a component if its internal operation matters. |
| Experiment | What can be compared directly? | Align comparable scales, units, sample definitions and uncertainty. |
| Analysis or limitations | Where does the claim break down? | Show the support for each condition and leave gaps where evidence is missing. |

Layout fractions apply to a particular construction and exclude page margins. Equal panels work well for matched comparisons. A frame can identify an operator, stage or magnified extent. Preserve rich detail when it carries evidence.

## Resolve typography and size

[The resolver](../scripts/style.py) reads the recipe's `id`, rhetorical `profile` and `layout`. Publication selects a width and base sizes. The optional `appearance` object selects typography, palette, marks, text and paper_font. In auto mode an explicit argument wins over appearance, then the profile supplies a fallback. A paper font suggests manuscript, a stand-alone claim suggests mixed, theory suggests serif and the other views start with scientific. Override any choice after viewing the actual marks. A paper may share an appearance across all figures.

```sh
python3 scripts/render.py habitat-links --out /tmp/paper
python3 scripts/render.py habitat-links --paper-font "Times New Roman" --out /tmp/times
python3 scripts/render.py habitat-links --text standalone --out /tmp/teaser
python3 scripts/render.py patch-router --typography scientific --palette berry --marks light --out /tmp/route
python3 scripts/render.py all --style legacy --out /tmp/archive
```

The 504 pt examples have fixed geometry. Compose a new page for a different width. The explicit legacy preset replays old labels, DejaVu Sans and standard marks. The editorial preset preserves the earlier bundle of serif headings, berry accents and lighter strokes. Use separate switches for controlled changes. See [the four trials and actual faces](typography.md).

### Write labels by meaning

Choose a panel identifier for a manuscript reference, a condition for the scope of a view, an object name for a referent and a module name for an operation. Keep a formula or explanatory note next to its operand. Use source text for the sample origin. The manuscript template typesets the caption outside the figure. A colored callout or a frame can reserve space for a local exception. A brief navigational heading helps distinguish matched views. Use a conclusion when the reader needs a supported takeaway in the absence of surrounding prose.

The renderer places the text requested by the drawing. The drawing must implement its `text` alternatives. The manuscript trial of [habitat-links](../examples/habitat-links/draw.py) uses an interval over a sweep, a single map condition and an event label. The stand-alone trial adds a claim. The [routing diagram](../examples/patch-router/draw.py) places module names along the path. Repeating a heavy sentence and gray subheading is a poor starting point for these paper uses.

For a new single-column drawing, compose directly at the chosen width. Here a subject keeps its shape and color across a change of state. Pass the same paper identity map and family to subsequent figures.

```python
from scripts.render import DESIGN, Page
from scripts.style import resolve

paper = {"subject": {"color": "violet", "shape": "square"}}
recipe = {"id": "state-pair", "profile": "architecture", "layout": "controlled_contrast"}
spec = resolve(DESIGN, recipe, family="editorial", publication="single", identities=paper)
page = Page(70, spec)
page.text(35, 15, "Frozen", role="module", align="center")
page.text(217, 15, "Active", role="module", align="center")
page.marker(35, 40, entity="subject", state="frozen", size=6)
page.marker(217, 40, entity="subject", state="active", size=6, selected=True)
page.connector((43, 40), (207, 40), kind="correspondence")
```

The `single` setting uses 252 pt and the upper end of each applicable Survey range. A null role is omitted. Supply a documented scale for an extra component such as an empirical inset before using its axis labels. Placing a 504 pt graphic at 252 pt would halve a 7.5 pt annotation to 3.75 pt. Recompose the views, reduce peripheral detail or move an expansion to the appendix. Review the narrower version separately.

## Bind marks to evidence

* The [UT Austin orange](https://umac.utexas.edu/brand-center/colors/) and [HKU green](https://www.hku.hk/f/page/8008/HKU_Brand_Guidelines.pdf) are base palette anchors. Use `encodings.importance` to control emphasis independently. The archived fixtures have unrelated local entity maps. A conflicting paper identity raises an error. Select one family for a paper before freezing its colors.
* For a trajectory or repeated marker, keep the entity's color and shape stable. Use fill or overlay to encode state and a ring to show selection. For a matrix, choose a sequential scale for magnitude or a diverging scale centered on a meaningful reference. Preserve source channels in a natural-image gallery. Keep crops and intensity transformations explicit.
* Choose `connector` by meaning. Correspondence and magnification have no arrowhead. A transform points to its output. Dependency, supervision and projection use open heads. Label supervision and distinguish it from inference. Reserve causal arrows for a stated causal model.
* Clip a difference fill to the added region. A region's area can encode a quantity only when the mapping is defined. Start with `spacing_pt` and adjust using rendered text extents. Measure the label gap from the mark's edge. Route inset connectors around unrelated objects.

## Inspect the export

Each render writes PNG, PDF, outlined SVG and `resolved.json`. The [patch example](../examples/patch-router/resolved.json) shows the resolved settings alongside the text roles and colors used, connector styles, marker states and explicit line overrides. Geometry, direct Matplotlib patches, patch intensities and hand-tuned offsets remain in [draw.py](../examples/patch-router/draw.py). Inspect those sources for drawing-specific exceptions outside the shared helpers.

[Review the placed PDF and size-matched rasters](review.md). Check bounds, font substitution, endpoints, sample identities and formula alignment. Compare a grayscale proof and a color-vision simulation where available. Record which checks ran, what changed and which limitations remain. A successful configuration check establishes only that the requested tokens resolve.

## Rebuild the handbook

Edit the introductory HTML directly. Run `python3 scripts/stylebook.py --out stylebook` to regenerate the controlled exports and L1 plates. Run `python3 scripts/primitives.py`, `python3 scripts/micro.py`, `python3 scripts/compositions.py` and `python3 scripts/applications.py` for the four chapters. Edit the L3 SVGs directly. The other generators draw their original miniatures. These commands replace generated files, so use a separate checkout for experiments.

When macOS denies writes to an existing Matplotlib home directory, the rendering entry point reuses the local font index in a temporary directory. An explicit MPLCONFIGDIR takes precedence. A brand new empty cache still requires working OS font enumeration. A successful `python3 -S scripts/validate.py` checks the frozen legacy contract with no local font discovery.
