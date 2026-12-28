# The first drawing

Resolve [which earlier choices still apply](reuse.md) first. Carry forward the scientific relation even when its old treatment is withheld. Current explicit author feedback applies within its stated scope.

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

The owner also prefers no automatic panel headers, generic pastel modules with a dark matching edge, or detached lookup tables in an opener. Keep units, provenance, node identities and essential local labels. Use ordinary text or a small shared key where unambiguous. A scientific operand can be a matrix. Let the manuscript template place the caption. Preserve a source-specific departure when replicating it and name the reason. The historical gallery preserves the decisions made at the time.

### Frame the measurements and the key

The [displacement example](../learning/cases/translation-probe/sweep.png) uses four 0.48 pt ink spines per plot and a single white legend with a light gray edge. Ticks stay at the left and bottom. The legend identifies the same lines across the row. Use one only when it saves a lookup. Check that samples and endpoints clear the border at publication size. The manuscript owns the caption below the artwork.

For an ordered trace, compare the key, a typical turn, the nearest neighboring points and a crossing or coincident tail at the final width. Start with strokes alone if the reader needs the trend. A point symbol should answer a separate question about a sample, event or identity. Match its shape, edge and apparent size in the key. Check the silhouette including the edge against the stroke and the lettering. If marks merge, reduce their frequency when the meaning permits, separate the traces or remove redundant marks before making the key larger. Never thin away a required observation status. The [same-data comparison](../learning/cases/paired-error/README.md) shows why even small, sparse hollow circles can overwhelm a convergence region. Its sizes are specific to that proof.

The academic marks in [design.json](../knowledge/design.json) supply both the portable settings and the body renderer. For a new body view call `page.plot_frame(ax)` and `page.legend(...)`. Keep a broken scale or a displaced eligibility axis open with `continuous=False`. Leave event clocks and diagrams without coordinate boxes. Both workflows accept `frameon=False` for an explicitly open legend. Existing standard and light marks retain their original treatments.

## What to remove before showing alternatives

The owner rejected five treatments in the [initial gallery and three more in its revision](../learning/runs/2026-12-18-guide.md#second-gallery-review). The [feedback ledger](../knowledge/feedback.json) records the affected regions and scope. The shared settings send the general preferences to every designer before search, without revealing the source problems. Apply them to every draft, including a reconstruction. When a published figure uses a rejected treatment, record the original choice separately and explain the change.

| Inspect at manuscript width | Revision |
|---|---|
| A sparse trace overwhelms its input | Reduce the plot footprint while keeping scales, samples and labels readable. Let a dense trajectory dominate when its shape carries the argument. |
| Small boxes repeat intermediate and final values | State the operation once in plain notation. Put a full worked example in the surrounding explanation. |
| Colored cells turn an output into a strip | Use spacing and a single expression. Retain matrix structure only when the indices or entries themselves convey the mechanism. |
| Parallel strokes and repeated symbols conceal the route | Trace one connection, then separate the views if several routes must be compared. Preserve direction, node identity and meaningful loops. |
| Each number has its own tiny progress bar | Remove the miniature tracks. Keep influence on the graph. Leave an exhaustive lookup to a separate table. |
| Numbers are linked with arrows outside the operation | A softmax coefficient depends on all competing scores. Show the shared normalization if it matters, or state the result in text. |
| A scatter plot maps coefficients back to vertex numbers | Keep the effect on the edges of the graph. For a separate quantitative analysis, establish an independent scientific question first. |
| A small two-point fork repeats the sweep or caption | Give the endpoints in prose. Keep a curve when intermediate samples expose recurrence or a reversal. |

Review the exported drawing by eye. The packet delivers these instructions and the ledger carries them across matching tasks. Neither a valid file nor an earlier reader preference makes a rejected treatment eligible for reuse.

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

Start with the sentence. In a constructed example, moving the digit 3 two pixels along each axis changes the standard probability from 97.8% to 1.8% and the filtered probability from 97.8% to 84.5%. Drawing two segments adds no intermediate observation. The [four-input sweep](../learning/cases/translation-probe/sweep.png) earns its space for a different question. Does the response drop and recover repeatedly, and does the pattern depend on the input? At full width compare the four inputs in a single row of nearly square axes. Keep the input inside a clear corner. Check the line segments between markers as well as the markers themselves.

The [head comparison](../learning/cases/head-join/unboxed.png) borrows the aligned structure of the MoCo comparison. All three views keep the receiving node in the same place. The requested head identifiers go above their neighborhoods, leaving the output expression below. This placement is specific to the comparison. Other panels remain untitled by default. A change in influence is visible before the reader decodes the equation. Exact coordinates and the scoring procedure move out of this overview. Restore one worked edge to explain normalization. Do not turn a scoring comparison like Wanda into a universal instruction to draw cells.

## What can be checked

* The preparation and freeze commands check file identity, candidate count, placement, inspectable PDF resources and selected-file identity. A named font exception travels with the proof. A PDF face list cannot establish glyph use, visible text size or semantic accuracy.
* Inspect PNG, vector PDF and SVG on screen. Repair unreadable type, clipped math, missing arrowheads, false joins, unexplained substitutions and changed identities. A raster sample is allowed. Keep labels and line work vector. Review the final scale in gray and color.
* Keep a visible original beside the faithful C reconstruction in the private report. Preserve A, B and C triplets and distinct decisions. Record where a past example changed an object, ordering or visible inference. Keep losses and ties. Never turn a local screen check into owner acceptance.
