# Surface first · how much changes in each direction?

[Placed proof](relief/figure.pdf) · [First draft](relief-draft/figure.pdf) · [Camera and mesh](../../scripts/relief.py) · [Composition](relief_view.py) · [Resolved marks and faces](relief/resolved.json)

Use this opener when the reader needs to see the neighborhood around the two choices. The high walls lead down to a narrow trough. From the black point the circle stays low while the diamond climbs. The cup and square enlargement at left explain what those directions mean. Use the [photo-led alternative](photo/figure.pdf) for a reader who first needs to recognize what changed in the pixels. Check distances in the enlargement or [plan view](analysis/figure.pdf). Equal input lengths project to unequal lengths on the page.

## What transferred from the inspected pages

I opened both full PDF pages and the source photograph before constructing the view on 2026-12-12. The [atlas](../../knowledge/inspections.json) records the PDF hashes under `aapb-1` and `policy-1`. Both papers are linked for inspection only. Reuse rights for their artwork remain unverified.

| Source and observation | Interpretation | Decision in the proof |
| --- | --- | --- |
| [Lee et al., Fig. 1, v1 p. 1](https://arxiv.org/pdf/2603.19158v1#page=1). Small photos above brightly shaded hills connect to peaks. Paths spread from one foreground point. Open space above the terrain accommodates short prompts. | The small images give names to locations in an otherwise unfamiliar space. Without the shared front point the competing routes lose their common origin. | Move the natural image into the left margin, preserve the common point and transfer its two labeled directions onto the large surface. The open gap above the trough accommodates the key. Replace the conceptual peaks and denoising arrows with a measured height field and two sampled sections. No optimization process is implied. |
| [Chi et al., Fig. 1, v5 p. 1](https://arxiv.org/pdf/2303.04137v5#page=1). Dense blue plots sit beside pale modules. The energy scale stays close to its plot. Dark dashed formula boundaries and a blue group of candidate representations have different scopes. | Low-detail surroundings let the field draw attention. A local scale makes color interpretable. Module boundaries and iteration paths would confer computational meaning. | Retain the nearby scale and separate dense spatial information from quiet text. Color and height share the same limits. Two tinted readouts with unheaded leaders identify scalar values, with no ports or iteration. Ordinary axis text stays open. |

## Sampling and projection

The [sample](sample.py) supplies the same image, centers and scalar field to all views. The left overview uses columns 68–511 and rows 0–330. The inset shows the 41 × 41 reference pixels at their original orientation. Its two marks indicate translated centers. Each entire window moves. Independent integer sums of absolute differences over 5,043 channel values gave 33,530 at A and 304,803 at B. Division gives 6.65 and 60.44 at the printed precision. The origin gives zero.

Call `Relief.surface` with increasing offset axes, a finite height for each location, a colormap, limits, mesh stride and contour levels. Reuse the same camera for every marker and section. The orthographic view rotates the offset plane by the specified azimuth convention, foreshortens depth by the sine of the elevation and raises each unit of cost by the specified projected height. Here the azimuth is 16°, elevation 31°, horizontal pitch 10.7 pt per pixel and vertical gain 1.03 pt per channel unit.

The 25 × 25 samples span 0–90.669. Gouraud shading interpolates vertex colors within 1,152 triangles. This layer is rasterized for export. Grid lines every four pixels, white contours every 20 units, markers and labels stay vector in PDF and SVG. The pale side faces only connect the boundary to zero height. There are no observations inside that volume. The camera rejects face reversals. The smallest signed double area here is 8.90 pt². A gain of 1.70 failed that check. A scale ending at 89 failed the range check. Recheck the selected view on each new field.

## Placed review · 2026-12-12

The first draft's height title crossed the horizontal displacement axis. A zero collided with a terminal 12. The white magnification guides vanished in the gutter. Moving height ticks to the right and adding a contrasting underlay resolved those defects. An intermediate open label grazed the rising section. The first tinted version hid the back edge of the trough. The final labels sit beside their markers with 4 pt horizontal padding, 3 pt vertical padding and a 2 pt row gap. Each hides a little mesh but leaves both section paths legible.

A separate first-look reading of an intermediate export, relayed by the project lead, raised doubts about sampling and the neighboring 12s. One ordered pair now names the common corner. Open circles and a local key identify the one-pixel intervals. The foreshortened first and last steps on A span only 4.29 and 5.54 pt. Reducing the endpoint halos cleared the adjacent samples. In the 96 dpi gray proof the small holes are faint. The lines, large endpoint shapes and direct numbers carry the comparison.

I inspected both versions in native PNG (2,100 × 1,154 px), 672 px PNG, 1,008 px color PDF, 672 px gray PDF and 672 px independent SVG rasterization. PDF and SVG measure 504 × 277 pt. Both export ArialMT, Arial-BoldMT, STIXGeneral-Regular and STIXGeneral-Italic as embedded PDF faces and SVG outlines. The scientific profile uses STIX MathText. The revised condition row is 9.5 pt, its formula 10.5 pt and the key ticks 7.5 pt. The equals signs and decimals fit in both groups. This author review had access to the code and expected answer. Physical print and owner acceptance remain open.

```sh
python3 scenes/rim/draw.py --section introduction --out /tmp/rim-proof
```

Two runs produced identical PNG, PDF, SVG and resolved files for each relief version on the review host. For new work edit the source and regenerate. The [recipe](recipe.json) includes the external caption and evidence limits.
