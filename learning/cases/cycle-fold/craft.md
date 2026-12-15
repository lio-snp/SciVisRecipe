# Why the same trace appears twice

A reader who knows a single lag can already compare samples 38 and 26. What else belongs with 38? The first view should make two different walks through a single sequence possible. Changing the period should change the walks without changing any values.

## Source inspection and scope

On 2026-12-15 I opened both the full page and the enlarged crop of [Wu et al., *TimesNet*, ICLR 2023, arXiv v3, Fig. 1, PDF p. 2](https://arxiv.org/pdf/2210.02186v3#page=2). The PDF I inspected has SHA-256 `a45cb3d35c7b4db7091439ee714fd43dd6cd9e8f2fb1867f5463ae0433aebbd1`. The caption sits below a short, full-width figure in the introduction. There is one trace at upper left. Three dashed branches run to overlapping tints arranged on a diagonal. Ring pairs link the same locations on the two planes. Hollow arrows lead to oblique strips, with a horizontal blue direction and a sloping red direction. The legend occupies the space beneath the first trace. The shortest fold uses an ellipsis.

The useful device is the order of explanation. The reader encounters the two ways to travel on familiar curves before encountering new coordinates. A flat grid with cells would make exact index lookup easier but would remove the curve that anchors this comparison. Here every strip fits, so the reconstruction keeps all twelve in the shortest fold. The black filled point, sample number and exact cycle counts are specific to this exercise. Source artwork rights were not established. Only the link and viewing record accompany these newly drawn synthetic curves. Source measurements, learned periods and model performance play no role.

## Bindings and composition

Use the [fixed input](blind/problem.md) in [draw.py](draw.py). The 72 values share one global minimum and maximum. The raw trace has equal time spacing. The span endpoints use that spacing multiplied by the chosen period. The short period routes downward, leaving the tallest fold room at the upper right.

For a period `p`, write `t = i p + j`, with zero-based cycle `i` and phase `j`. At each step of the diagonal staircase the muted paths repeat **all** the original values. The red segment follows the cycle containing sample 38. The blue polyline joins only samples with the same remainder as 38. Circles show every match. A white-edged black dot picks out 38. Fine dashed leaders pair equal indices on translated copies. Where parallel leaders nearly coincide the renderer keeps the probe's leader first and suppresses crowded leaders, retaining both sets of points.

| Period | Red run | Phase | Blue sample indices | Dot in fold (cycle, phase) |
| --- | --- | --- | --- | --- |
| 6 | 36–41 | 2 | 2, 8, 14, 20, 26, 32, 38, 44, 50, 56, 62, 68 | (6, 2) |
| 12 | 36–47 | 2 | 2, 14, 26, 38, 50, 62 | (3, 2) |
| 24 | 24–47 | 14 | 14, 38, 62 | (1, 14) |

In the right-hand folds cycle `i` selects the strip from left to right. Phase `j` determines height along its diagonal. The sample's normalized value determines horizontal displacement **inside** that strip. Amplitude uses the same normalization across the three folds, while each strip's width sets the available drawing space. Follow height to compare phase across cycles. Within a strip the black line follows adjacent samples. Thus lag 12 alone misses 37 and 39, and misses 32 and 44 in the six-sample fold. The shared value at 38 is approximately 0.77049. Overlap of these groups follows from the chosen divisors.

Suggested caption for use outside the graphic. *A synthetic 72-sample trace folded at three specified periods. Red follows successive phases within the selected cycle. Blue joins the same phase across cycles. The filled point tracks sample 38 throughout. Each slanted strip contains one complete cycle.*

## Reproduction and visual checks

From this directory use a fresh destination. The editable source accepts `draw(out, values, periods, probe, draft=False)`. Supply finite values, three increasing integer periods that each yield at least two complete cycles, and a zero-based probe. The fixed layout was reviewed for 12, 6 and 3 strips. Other counts and longer labels need a fresh placement check.

```sh
proof=$(mktemp -d)
export MPLBACKEND=Agg SOURCE_DATE_EPOCH=0
python3 draw.py "$proof/draft" --draft
python3 draw.py "$proof/full"
```

The PDF and SVG are 399 × 126 pt. The 360 dpi PNG is 1995 × 630 px. At the 390 pt manuscript width the height scales to 123.16 pt. I inspected both PNGs, Ghostscript color and grayscale PDF renders, and independent librsvg renders at a 780 px proof width. The PDF embeds a TrueType subset of **Futura Bold** from the local macOS Futura collection. SVG labels are outlines. The type choice approximates the source's rounded geometric lettering. I did not verify the source font. Without that local face the script uses DejaVu Sans Bold and the result needs rechecking.

1. [Draft](draft/figure.png) — the branch strokes touched the period names. A guide ran through the shortest label, the number 38 touched a peak, and adjacent dashed pairs competed with the red segment.
2. [Revision](full/figure.png) — cleared the labels, moved the sample number above the mark, lightened the duplicate traces and reserved space around the probe's leader. The second pass thinned the set of leaders and widened the small red arrowheads. The shortest row still fits in full. [PDF](full/figure.pdf) and [SVG](full/figure.svg) retain the same visible order. All six exports matched fresh renders byte for byte here with Matplotlib 3.9.2.
3. A separate 96-point input with periods 8, 16 and 32 put a peak through the label for sample 52. In that case a tick under the time axis now owns the number. I inspected that placement again in the rendered SVG.

This was an author review with access to the reference, code and intended answer. The lettering is small at placement size, about 4.4–5.0 pt. In grayscale the directions remain distinguishable by orientation and position, but the tint contrast is weak and the shortest red run is hard to isolate. Use the caption and larger proof for close inspection. No physical print, independent reading, owner acceptance or effectiveness comparison is claimed here.
