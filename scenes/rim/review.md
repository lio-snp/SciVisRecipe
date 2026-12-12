# Which difference should a reader see first?

[Brief](brief.json) · [Selector replay](selection.json) · [Sources and transfer](reference.md) · [Editable entry](draw.py) · [Recipe and captions](recipe.json)

![The selected sample, magnified center and two shift costs](photo/figure.png)

## Decision record · 12 December 2026

For an opening about local image matching, knowing that two numbers differ leaves the responsible structure invisible. The old [spot registration](../../research/spot-registration/README.md) answers a tolerance question with a supplied boundary. Here the change comes directly from a selected photograph. No acceptable-error boundary is supplied. A new comparison earns space. An isolated lookup of either cost would need only a sentence.

The task declares image, patch, metric and field, with a matched comparison and real pixels. The first task call returned gallery-pairs and metric-profile in that order. The first supplies a sample and controlled comparison. The optional field has a separate question and shares matched conditions. A metric profile alone would show magnitudes but lose the white lip. I opened both the gallery and field specimens. The [current replay](selection.json) includes the placed examples and scoped reminders added during this exercise. That replay is a self-match for the new examples. No component or pattern received extra points. This is an integration exercise on a new problem, with no independent estimate of selection quality.

* Use [the photograph](photo/figure.pdf) for the first encounter. Find the white rim, compare the two equal steps and see the difference pixels before reading numbers. One tinted label protects the source extent. Thin rules give the scalar readouts emphasis without ports.
* Use [the relief](relief/figure.pdf) when the neighborhood is the question. The trough makes the example part of a field. Check both endpoints against the image. The projected lengths are misleading if used as distances. See the [projection checks](relief.md).
* Use [the compact analysis](analysis/figure.pdf) after introducing the sample. Both cross sections can be audited against the plan view. It trades the physical entry for exact coordinates. This is an alternative placement of the same computation.
* The [illustrated limiting case](ideal.md) answers a **different** question. [Its own brief](ideal-brief.json) assumes an ideal invariant stripe. Never import its exact invariance into the photograph caption.

## Recompute the contrast

[Source and indexing](sample.py) · [Window transform](../../scripts/windows.py) · [Relief transform](../../scripts/relief.py)

Coordinates are zero-based (column, row). Source rows 178–218 and columns 270–310 center on (290, 198). Shift this support by (8, 0) or (0, 8) without padding. Convert to signed or floating point before subtraction. Sum the absolute changes over all pixels and RGB channels. Divide by 5,043. The numerators are 33,530 and 304,803. D(0,0) is zero. The 625 costs use identical support and no exposure correction. In the photograph panel the per-pixel differences range over a possible 0–255. In the other two views window means use a common 0–100 scale. Positive row displacement points down. The sample and translations illustrate a local contrast, with no measured scene motion, test-set estimate or causal effect.

## Review and changes

The drawing agents saw the source, code and intended claim. A separate model reader saw only intermediate screen PNGs at 672 px, in order of photograph, surface, open readout and nested readout. It saw no caption, expected answer, code or conversation. The second view of a pair was informed by the first. It identified small change along the rim and large change across it and preferred the photograph as the opener. It did not see the subsequent revisions. No physical print, human reader study or owner preference is recorded.

1. The [first magnifier](photo-draft/figure.png) lost B against the brown cup in grayscale. The white square disappeared along the ceramic edge. Small tinted masks improved contrast but crowded the diamond. Thin white glyph halos and two-tone edges restored separation. The near-white A residual now has a light extent. Its low contrast on a shared scale is intentional.
2. The independent reader wondered whether the marks were isolated pixels and whether the averages referred to intensities. The revision names the window, start center, two shifts and mean difference. The [surface draft](relief-draft/figure.png) crowded the axes. Later the reader questioned the shared corner and intermediate samples. The revised relief names the corner once and keys one-pixel steps.
3. The small plan view placed B against a contour. Moving it away and giving the glyph an outline restored ownership. The first SVG rasterization added fine seams to filled bands. A continuous raster underlay now carries color. Only the four white isolines are drawn as contours. The color scale matches the relief.
4. Reuse the extent/center distinction and verify each section in source coordinates. Keep inner borders conditional on local complexity. The lens radius and the positions of the labels are local adjustments. The warm photograph with Tide markers and the preference for a photo-led opener await owner review.

| Screen proof | Physical page | 300 dpi PNG | Observed PDF faces and SVG outline families |
| --- | --- | --- | --- |
| [Photograph](photo/resolved.json) | 504 × 204 pt | 2100 × 850 | ArialMT, Arial-BoldMT, STIXGeneral-Regular |
| [Surface](relief/resolved.json) | 504 × 277 pt | 2100 × 1154 | ArialMT, Arial-BoldMT, STIXGeneral-Regular and Italic |
| [Analysis](analysis/resolved.json) | 252 × 162 pt | 1050 × 675 | STIXGeneral-Regular and Italic |

The first two use scientific lettering and the analysis uses serif. All use STIX MathText. The review used PNGs, color PDFs at 144 dpi, gray PDFs at 96 dpi and independent SVG rasterizations at 672 or 336 px. The projection retains faint sample marks at small size. Labels, shapes and numbers remain the primary cues. Rebuild with `python3 scenes/rim/draw.py --out /tmp/rim-proof`.
