# Design at publication size

Use [design.json](../knowledge/design.json) to plan a figure and record deviations in its recipe. The Survey supplied the four single-column type scales, palette and layout heuristics. The alignment audit supplied the double-column prototype ranges. Component dimensions and the resolved example settings are local design choices. These values carry no claim about measured reference fonts or reader preference.

## Choose the hierarchy

Start with `positions[section]`. Its `profile` gives the type scale, grid and compatible layouts. Its `layout` points to a reading order and an evidence check. Change the starting layout when a different scientific relation needs more space.

| Paper location | Useful first view | Check before drawing |
|---|---|---|
| Introduction | A shared scene occupying about 65–75% of the usable area, with linked cases and a small inset | Can a reader trace one case and recover both population weights? |
| Theory | A mapping with two to four terms attached to their objects | Does the drawing preserve the mathematical coordinates, orientation and scale? |
| Method | A 45–60% overview and one expanded operator | Can a reader follow the same instance into and out of the expansion? |
| Experiment | Aligned comparisons with a common key | Do common scales and sample definitions support direct comparison? |
| Analysis or limitations | Local failure or sampled regimes, with a small pooled anchor | Is a boundary supported? Where are the missing observations? |

These fractions describe alternative designs. They exclude page margins and need no fixed panel count. Equal panels work well for matched comparisons. A frame can identify an operator, stage or magnified extent. Preserve natural image colors and rich detail when they carry evidence.

## Resolve typography and size

For a single column, read `typography.single_column_ranges_pt[profile["type_scale"]]` at the final width. Select a value in each applicable range and record it. A null role is optional. For example, use the empirical tick and axis settings for a quantitative inset in a teaser. Keep the manuscript caption and review metadata outside the picture. A short local heading identifies the visible region.

For the worked double-column examples, `render` gives a concrete starting point. A width of 504 pt equals 7 in or 177.8 mm, hence 2100 px at 300 dpi. The sans face is DejaVu Sans and MathText uses the `stix` font set. The Survey's preferred STIX Two Math is a separate font. For a venue-specific version, try the ordered family lists, check glyph coverage, then record the resolved faces and PDF embedding. If the chosen font lacks a semibold face, use the available bold face and recheck label widths.

Use the manuscript's actual column width. Placing a 504 pt graphic at 252 pt would halve a 7.5 pt annotation to 3.75 pt. Recompose the views, reduce peripheral detail or move an expansion to the appendix. Render and review the narrower version separately.

## Bind marks to evidence

* Freeze the meaning of each color and symbol for the paper. The [UT Austin orange](https://umac.utexas.edu/brand-center/colors/) and [HKU green](https://www.hku.hk/f/page/8008/HKU_Brand_Guidelines.pdf) are the two palette anchors. Other colors are local plotting choices. Use the shape, dash pattern or a direct label as a second channel.
* Resolve each arrow's `stroke` in `strokes`. Head dimensions are absolute points. A leader between matching samples has no head. A transform points to its output. Label supervision and distinguish it from inference. Reserve causal arrows for a stated causal model.
* Use the selected ring over the original marker so identity survives selection. Clip a difference fill to the added region. Keep raw samples unfiltered and document crops. A region's area can encode a quantity only when the mapping is defined.
* Start with `spacing_pt` and adjust using rendered text extents. A 3 pt label gap is measured from the mark's edge. Keep arrowheads clear of text and route inset connectors around unrelated objects. For numerical lookup use light major guides. For a phase map use cell edges or supported contours.

## Inspect the export

Review the placed PDF and a size-matched raster. Check bounds, font substitution, arrow endpoints, sample identities and formula alignment. Compare a grayscale proof and a color-vision simulation where available. Record which checks ran, what changed, and which limitations remain. A successful configuration check establishes only that the requested tokens resolve.
