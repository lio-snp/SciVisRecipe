# Reading the two heads at paper size

Local screen review on 12 December 2026. The [parent sketch](../../stylebook/recipes/dual-head-loss.svg) makes the fork easy to see. It leaves open whether both heads use the same elements, what each does to them and which inputs a loss consumes. The [typed flow](../../stylebook/compositions/typed-flow.svg) supplies the distinction between a prediction and a label. The expanded [recipe](recipe.json) retains those paths and opens their operands.

## What to follow

The [context](context/figure.svg) belongs beside a definition of the encoder. In the upper row, tile 2 contains two lit pixels above three. The enlarged crop repeats that exact pattern. Its five active pixels become entry 2 of the horizontal display of the count vector. Tile 7 happens to have the same count, so the value alone cannot identify the patch.

The [architecture](full/figure.svg) belongs in a method section explaining what can be removed for deployment. The first read follows the dark count vector into three class scores. The second read follows the framed column down to the extra training objective. Both readouts use one shared vector. The blue frame and the numbered column select the same coordinate in both heads. The magnification guides have no arrowheads. The pale green and neutral class cells separate positive and negative coefficients, with signs printed in every cell. The warm row belongs to the auxiliary head. Its explicit minus signs preserve the interpretation without colour.

[Two reference inspections](reference.md) explain why the original crop reappears and why the coordinate runs through both operators. The [mask](../../stylebook/primitives/mask.svg), [feature vector](../../stylebook/primitives/feature-vector.svg) and [matrix](../../stylebook/primitives/matrix.svg) supply the objects. The [identity](../../stylebook/micro/mapping.svg), [local expansion](../../stylebook/micro/branch-expansion.svg) and [formula binding](../../stylebook/micro/term.svg) patterns supply the relationships. This version replaces generic icons with a countable input and all 32 coefficients.

## Independent numerical checks

- Directly summing each four-by-four window of the eight-by-sixteen mask in row order gave `[7, 5, 1, 0, 0, 1, 5, 7]`. That matches the reshaped array in [draw.py](draw.py). The row in the drawing is the transpose of the column vector used in the equations.
- Multiplying by the three displayed rows of the class matrix gives `[22, −2, −22]`. Dividing by eight gives the three returned logits `[2.75, −0.25, −2.75]`. The second feature contributes +5/8 to the first logit. The bracket groups all three scores before softmax. The class-1 loss is approximately 0.052473 using the natural logarithm.
- The auxiliary row subtracts one eighth of every count from a five-metre intercept. The second coordinate contributes −5/8 m. All 26 lit pixels yield 1.75 m. The target of 2.25 m leaves an error of −0.5 m. Dividing by one metre and squaring gives 0.25, so the equal-weight loss is approximately 0.302473. Removing every dashed arrow leaves the three logits unchanged for fixed parameters.

The mask, both labels and the coefficients are constructed. The linear depth rule only illustrates a dependency on foreground area for this input. It has no physical calibration or guaranteed valid range. No fitting, generalization claim or evidence of a training gain is implied.

## Placement and typography

| Scene | PDF MediaBox and SVG size | PNG at 300 dpi | Used roles, in points |
| --- | --- | --- | --- |
| [Encoder](context/resolved.json) | 252 × 161 pt | 1050 × 670 px | Module and object 9, annotation 8, formula 10 |
| [Architecture](full/resolved.json) | 504 × 200 pt | 2100 × 833 px | Condition 9.5, module and object 8.5, tick, annotation and legend 7.5, formula 10.5 |

The SVG viewBox has the same numeric extents as the physical point dimensions. Raster heights truncate fractional pixels. The scientific profile requested Arial, Helvetica, Libre Franklin and DejaVu Sans in order at weight 400. Arial resolved first here. Both embedded PDF face names and SVG path IDs include ArialMT, STIXGeneral-Regular and STIXGeneral-Italic. MathText used STIX for the transpose, subscripts, signs, hat, superscript, logarithm and upright metre unit. Edit labels in Python because the SVG stores outlines.

I opened both PNGs, the PDFs rasterized at 144 dpi in colour and 96 dpi in gray, and the SVGs rendered independently with librsvg at 336 and 672 pixels wide. I also opened a serif PDF trial of each scene. Hiding all text yielded identical underlying Agg pixel buffers between the two profiles. The serif count digits look lighter against the dark strip. I retained the scientific profile for the separation between upright count labels and nearby variables. In the gray proofs the lower-depth contribution is the most delicate label. Its minus sign and hat remain distinct at full placement. Use the compact encoder alone if a single column is available.

## Revisions after inspection

1. An early guide to the crop pointed toward the last tile in the mask. The compact version now identifies the selected tile directly. The full version connects the selected extent to the enlarged crop.
2. A training legend in the middle looked like another branch leaving the shared vector. The legend moved below the input. The vacated space separates the vector from the addition of the two losses.
3. The depth subtotal read backwards when an equals sign sat over its equation. Each subtotal now carries its own variable. Both loss arrows converge on the sum.
4. The class-loss arrow aligned with the middle score. A bracket now groups the three scores before the edge. This cue is specific to a vector-consuming operation. A gather of one score would need its own index.

## Replay

From the repository root, run the following commands with separate output folders.

```sh
python3 studies/dual-head-loss/draw.py --out /tmp/heads-scientific
python3 studies/dual-head-loss/draw.py --typography serif --out /tmp/heads-serif
```

A second local scientific render reproduced all eight files in the two proof folders byte for byte. Placement review covers this machine and these widths only. Physical print, colour-vision simulation, owner acceptance and reader comprehension remain untested.
