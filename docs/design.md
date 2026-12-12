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

[The resolver](../scripts/style.py) reads the recipe's `id`, `profile` and `layout`. It checks layout compatibility. The profile selects the single-column type scale. The layout's geometry remains in the editable drawing. For the same double-column construction, compare two style families in independent output directories.

```sh
python3 scripts/render.py all --out /tmp/scivis-legacy
python3 scripts/render.py all --style editorial --out /tmp/scivis-editorial
```

* `legacy` preserves the reviewed figures with bold DejaVu Sans titles. Its transform heads measure 3.2 × 3.2 pt.
* `editorial` uses regular DejaVu Serif titles, blue and berry accents, lighter token-based strokes and fills, and 5 × 4 pt transform heads. Use a separate output directory to protect the reviewed examples.

Both use DejaVu Sans body text and MathText's `stix` font set. The Survey's preferred STIX Two Math is a separate font. For a venue-specific version, check glyph coverage and record resolved faces and PDF embedding. The double-column page is 504 pt, or 7 in, yielding 2100 px at 300 dpi. The nine text roles include separate panel labels, titles, axis labels, ticks, legends, module labels, annotations, formulas and symbols. Keep the manuscript caption and review metadata outside the picture.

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

* The [UT Austin orange](https://umac.utexas.edu/brand-center/colors/) and [HKU green](https://www.hku.hk/f/page/8008/HKU_Brand_Guidelines.pdf) are base palette anchors. Use `encodings.importance` to control emphasis independently. The three fixtures have unrelated local entity maps. A conflicting paper identity raises an error. Select one family for a paper before freezing its colors.
* For a trajectory or repeated marker, keep the entity's color and shape stable. Use fill or overlay to encode state and a ring to show selection. For a matrix, choose a sequential scale for magnitude or a diverging scale centered on a meaningful reference. Preserve source channels in a natural-image gallery. Keep crops and intensity transformations explicit.
* Choose `connector` by meaning. Correspondence and magnification have no arrowhead. A transform points to its output. Dependency, supervision and projection use open heads. Label supervision and distinguish it from inference. Reserve causal arrows for a stated causal model.
* Clip a difference fill to the added region. A region's area can encode a quantity only when the mapping is defined. Start with `spacing_pt` and adjust using rendered text extents. Measure the label gap from the mark's edge. Route inset connectors around unrelated objects.

## Inspect the export

Each render writes PNG, PDF, outlined SVG and `resolved.json`. The [patch example](../examples/patch-router/resolved.json) shows the resolved settings alongside the text roles and colors used, connector styles, marker states and explicit line overrides. Geometry, direct Matplotlib patches, patch intensities and hand-tuned offsets remain in [draw.py](../examples/patch-router/draw.py). Inspect those sources for drawing-specific exceptions outside the shared helpers.

[Review the placed PDF and size-matched rasters](review.md). Check bounds, font substitution, endpoints, sample identities and formula alignment. Compare a grayscale proof and a color-vision simulation where available. Record which checks ran, what changed and which limitations remain. A successful configuration check establishes only that the requested tokens resolve.
