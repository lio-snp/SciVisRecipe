# The first drawing

Use [the paper defaults](../knowledge/design.json) before any layout work. For an open-ended design run the following from the checkout and write the drawing next to the resulting files.

```sh
python3 scripts/first_draw.py /tmp/new-paper-figure
```

```python
import paper
spec = paper.apply()
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(504/72, 244/72))
# Bind coordinates, operators and labels to the actual scientific question.
# Use paper.block(spec) for a bounded operation and paper.arrow(spec) for a directed transformation.
```

The helper applies the resolved font before the first artist. It verifies the PostScript name on the drawing machine. With another renderer read the same JSON and audit the PDF. For existing renderers use [the design resolver](design.md). For a blind comparison [prepare the study](../learning/three-stages.md) instead of sending examples to A. The current common files go to A, B and any previous-library control before retrieval. C receives them after disclosure. Only the coordinator sees all stages.

## Which decisions belong together?

[Zhuang Liu's Figure Guide](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/README_CN.md) recommends regular Arial or Helvetica near caption size, black type, crisp arrows, thin black outlines, close fits, sparing emphasis and several parallel layouts. Its three suggested colors are available as purple, blue and peach. We assign the color functions, STIX math, the explicit Liberation Sans fallback, 0.70 pt contour, 0.75 pt operation arrow and white starting fill locally. Actual images retain their colors. Use a meaningful continuous scale for a field. Distinguish heads or methods by position or shape as well as color. Avoid small white text on peach. A dark solid with white text can identify a dominant operation.

The owner also prefers no automatic panel headers, generic pastel modules with a dark matching edge, or detached lookup tables in an opener. Keep units, provenance, node identities and essential local labels. Use ordinary text or a small shared key where unambiguous. A scientific operand can be a matrix. Let the manuscript template place the caption. Preserve a source-specific departure when replicating it and name the reason. The historical gallery is a replay, not the active default.

## How to choose the first three designs

Use `scripts/find.py --query "..." --inspect ID` in open manuscript work. Its first-drawing suggestions are conditional prompts outside the ranking. Compare a stand-alone proposal, a second visual argument and a synthesis or deliberate departure. Give all contenders the same physical space and data. Explain the cost of each. Select on the main inference, not the number of elements. A clear text-only explanation can still win before rendering.

| Observed source | Interpretation | Adaptation and failure check |
|---|---|---|
| [DyT](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/dyt_diagram.png) keeps the residual path and expands different suboperations. | The viewer finds a change before reading its formula. | Align the invariant shell and expand its changed part. Abandon alignment if interfaces actually differ. |
| [MoCo overview](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/moco_fig1.png) shows a queue. [Its comparison](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/moco_fig2.png) keeps the loss aligned and omits the queue. | The same system supports two reader tasks. | Compare sources of keys with aligned endpoints. Restore persistent state to explain an update. Its pale blocks and gray arrows are not requirements. |
| [Wanda](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/wanda_fig1.png) shows how a weight of one gets a score of eight yet remains one. | A small matrix can explain a decision. | Trace one input through scoring to the actual retained value. Preserve the simultaneous change in pruning groups. |
| [WorldBench](https://github.com/zlab-princeton-internal/figure-guide/blob/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd/examples/colorbox_example.png) pairs each prompt with the sample. | Close sample placement can carry more information than a divider. | Test whether the reader can locate the exact sample without a key. Keep evidence of generalization separate. |

The [policy file](../knowledge/first_draw.json) links the three negative examples and lists actions. The axis example calls for meaningful intervals, including decimals when necessary. At page scale inspect the negative space around narrow plots, close both pieces of a bounded split prompt and keep the primary message near its first reference. Do not inflate an unrelated analysis to fill a row. Prefer no table verticals, reserve bold for rare emphasis, and keep prose captions outside the drawing. Check the compiled paper at 100%.

## Two decisions after the first read

The [December trial](../learning/runs/2026-12-18-guide.md) preserves two conditional examples. For a perturbation, compare a pair of outcomes with the zoom in [translation-probe](../learning/cases/translation-probe/figure.png). Check whether the magnifier competes with the response. For several views feeding one representation, inspect [head-join](../learning/cases/head-join/figure.png). Check that an arrow reaches its intended group of cells. Inspect the whole plate as well as the declared detail. A failed crop identifies a lost cue. State whether readers need that crop to stand alone.

## What can be checked

* The preparation and freeze commands check file identity, candidate count, placement, inspectable PDF resources and selected-file identity. A named font exception travels with the proof. A PDF face list cannot establish glyph use, visible text size or semantic accuracy.
* Inspect PNG, vector PDF and SVG on screen. Repair unreadable type, clipped math, missing arrowheads, false joins, unexplained substitutions and changed identities. A raster sample is allowed. Keep labels and line work vector. Review the final scale in gray and color.
* Keep a visible original beside the faithful C reconstruction in the private report. Preserve A, B and C triplets and distinct decisions. Record where a past example changed an object, ordering or visible inference. Keep losses and ties. Never turn a local screen check into owner acceptance.
