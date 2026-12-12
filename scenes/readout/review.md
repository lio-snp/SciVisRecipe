# Which depth error produced this loss?

[Open labels](open/figure.pdf) · [Grouped operation](grouped/figure.pdf) · [Panel alone](light/figure.pdf) · [Single-column detail](detail/figure.pdf) · [First draft](draft/figure.pdf) · [Source](draw.py) · [Recipe and caption](recipe.json)

On 12 December 2026 the drawing agent inspected the sources and screen proofs with the code and expected answer visible. This is a local methods illustration with a synthetic input. The local comparison below includes feedback from a separate model reader. Human comprehension, physical print and owner acceptance remain unverified.

## The missing relationship

The [parent figure](../../studies/dual-head-loss/full/figure.svg) explains what survives deployment. It evaluates just one depth. A second question concerns the information lost by squaring a signed residual. A single scalar cannot show the two branches. The two marked depths and the horizontal segment between them make equality visible before the formula is read. The plotted function is conditional on the displayed class scores and target.

The [brief](brief.json) supplied the operation, typed ports, matched conditions and operands. The task entry point proposed [operator-map](../../stylebook/compositions/operator-map.svg) first and [typed-flow](../../stylebook/compositions/typed-flow.svg) second. The former accommodates the comparison directly. A flow drawing alone would repeat much of the parent. Keep its synthetic mask and all three logits, including the two competing classes needed by softmax. Compress the tile counts and fixed weights into one arrow. Their calculation remains in the [original source](../../studies/dual-head-loss/draw.py).

In the extended selector, the local operation view is an example of how to use the result. Its appearance choices follow from dense labels on a plain ground. The open control overrides those choices with unchanged text, sizes and coordinates. The same source builds all three double-column alternatives and checks those properties against the open control. This reuse of a known task tests the lettering mechanism. It provides no independent evidence of retrieval quality.

## Reference reading and transfer

Both publication pages were opened as images before drawing. Source typography was not measured. Both works are link only, with artwork reuse rights unverified.

### [Chi et al., Diffusion Policy, v5, Fig. 1, PDF p. 1](https://arxiv.org/pdf/2303.04137v5#page=1)

PDF SHA-256 `b65c474b696a4802d8f1457d86b637ce2c5521412570d3aa928cd54563babc8f`

**Observation.** Gray operations sit between circular inputs and outputs. Inside the implicit and diffusion policies a dark dashed frame encloses a local function. Blue dashes gather three small distribution sketches beside the explicit policy. Elsewhere a return path carries an iteration count. The adjacent scalar field and arrow field carry their own coordinates. The keywords above and caption below sit outside the drawing.

**Interpretation.** The pale blocks identify operators. The nested boundaries locate what gets evaluated. The blue comparison can be read without tracing another stage. Removing the local frame blurs the distinction between the function and the outer procedure. The denser fields supply the spatial interpretation, with enough white space around the symbols to trace their paths.

**Adaptation.** In the lower left of the grouped proof, the gray operator consumes the class loss and returns the total. Its dark dashes enclose only the evaluation rule. A blue bracket beside it gathers the shared target and alternatives. This open-sided device reduces competition with the inner dashes. It has no arrow or port. A single analytic curve replaces the fields since only depth varies. There is no iteration or policy comparison in this task. The alternative open proof lets the same white space separate the three reading jobs.

### [Chu, Pai and Ma, NESTOR, v1, Fig. 1, PDF p. 2](https://arxiv.org/pdf/2610.31818v1#page=2)

PDF SHA-256 `bbcf944c6a1d010a89336e78fee1dc7eaea2e928ed0190e4efca170a198f4651`

**Observation.** A selected block opens into columns. Purple connects the detailed route to the fourth small attention matrix at right. Colored edges and local weights remain distinct from faint inactive routes and the pale expansion wedges.

**Interpretation.** Reappearing identifiers make the dense route and its spatial consequence comparable across a gap. Losing the column identity would disconnect the companion view.

**Adaptation.** The orange A and blue B in the case list recur beside the two actual positions on the curve. The filled circle and hollow diamond distinguish model output and hypothetical input even in gray. Thin unheaded leaders point to the markers. The dashed drops continue to the horizontal scale. The shape, label and position replace the need for routing wedges or a separate legend.

## Calculation and evidence

The mask contains 26 foreground pixels. The original depth head gives 5 − 26/8 = 1.75 m. The logits are (2.75, −0.25, −2.75) for a class-1 example. Direct evaluation of ln(1 + exp(−3) + exp(−5.5)) gives 0.0524727464. The target is 2.25 m. Reflection gives 2 × 2.25 − 1.75 = 2.75 m. Both signed errors have magnitude 0.5 m. Division by one metre followed by squaring contributes 0.25, so the common loss is about 0.302473. The curve uses 301 positions over [1.5, 3] m and the unrounded class loss. The minimum at the target stays above zero. Only A comes from the model. B tests the objective algebra.

## What changed after looking

1. In the [draft](draft/figure.png) both vertical guides cut through the signed values. The 0.30 grid line almost coincided with the common loss, and a horizontal arrow made the case list look like a third computation.
2. The revised callouts occupy the space above the equal-height segment. The signs are explicitly attached to the difference. The target leader stays inside the curve. Sparse ticks replace the grid. A subsequent placement check showed that the shortened mask-to-logit path needed more clearance before the italic s. The final version leaves room for the full vector.
3. In the [open proof](open/figure.svg), the row alignment and gaps allow an uninterrupted read from the score vector down to the total. Use it beside text that already defines the operator. In the [grouped proof](grouped/figure.svg), the extra ink makes it easier to point to the exact function inside a named operation. The gray block becomes a second focus. Keep the plot labels open so the two cases retain priority. Owner preference remains open.
4. A second model reader saw the open and grouped proofs without the drawing code or expected answer. It recovered the relationship in both but found the nested dash competitive with the fraction at 96 dpi. The [panel alone](light/figure.svg) removes just that inner stroke. On reinspection I prefer this version for the double-column figure. The remaining panel owns a single equation, and at the smaller size its fraction bar has fewer competing horizontal strokes. This preference is my own. The earlier reader did not evaluate this change in that comparison.
5. In the [single column](detail/figure.svg), an isolated key forced a backward lookup. Each case now carries its signed normalized residual. Breaking after the definition of δ keeps the fraction, its upright unit and the square inside the same mathematical scope. This detail omits the shape of the curve and should accompany the equation definition.

## Type and placement checks

| Proof | PDF and SVG extents | 300 dpi PNG | Used roles in points |
| --- | --- | --- | --- |
| [Draft](draft/resolved.json), [open](open/resolved.json), [grouped](grouped/resolved.json) and [panel alone](light/resolved.json) | 504 × 194 pt | 2100 × 808 px | Ticks 7.5, axes and local names 8.5, operation title 9.5, math 10.5 |
| [Detail](detail/resolved.json) | 252 × 194 pt | 1050 × 808 px | Names and operation title 9, math 10.5 |

The scientific double-column PDFs embed ArialMT, STIXGeneral-Regular, STIXGeneral-Italic and STIXSizeOneSym-Regular. The serif detail embeds STIXGeneral-Regular and STIXGeneral-Italic. The SVG outlines report the corresponding faces. MathText used STIX in both. Used text roles have weight 400. In the grouped proof the 0.65 pt panel measures about 90.2 × 37.4 pt. Its 0.7 pt inner frame around the fraction and superscript leaves 3 pt horizontal and 2 pt vertical padding. The 252 pt version reflows with a 68.0 × 50.0 pt panel.

I opened the original PNGs and checked all five PDFs in color at 144 dpi and grayscale at 96 dpi. I also inspected independent librsvg renders and scaled PNGs at 672 or 336 px wide. The two short blue and orange labels lose contrast in gray. Letters and marker shapes remain available. The subscript, exponent, denominator and parentheses stay clear of the frame. The narrow detail keeps the signs and δ legible through its two-row split. Only the draft retains crossed labels.

Run these commands from the repository root. A second local export reproduced the five sets of PNG, PDF, SVG and resolved metadata byte for byte.

```sh
python3 scripts/find.py --task scenes/readout/brief.json --json
python3 scenes/readout/draw.py --out /tmp/readout-proofs
```
