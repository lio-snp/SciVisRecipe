# Can the strongest local response lose to a broader pattern on the same object under the actual readout?

[Learning Deep Features for Discriminative Localization, Figure 4, PDF p. 4](https://arxiv.org/pdf/1512.04150v1#page=4) · Analysis. One image with its reference class precedes five registered overlays of the same scene. Predictions have different spatial support. Compare the vertical dome with the horizontal facade. A common crop preserves their correspondence. The source supplies no calibrated scalar key. Prediction names and displayed scores belong to the original graphic. The explanation and scope are on the page. Only the source link and observations are retained. Rights to redistribute its artwork were not established.

## What survived the comparison

A3 shows the overlap in one scene. Its threshold is consequential. E16 keeps the same samples aligned in two rows. B2 transfers that reading to the height of a facade. Row 9 gives 0.631 against 0.050. E04 supplies coordinate checking only. Labels at the left were clipped in the first B2 raster and moved inside before freezing. A3 is more direct for overlap. B2 is better for locating the row.

**Reader.** A for overlap, B for the row profile, C3 for intensity and class score. Different questions give different choices. The paper starts with a photograph among five selected classes. Five synthetic classes here form the whole normalization set. Response colors in the original have no calibrated cross-class key. See the [frozen choices, alternatives, reversal checks and lookup attempts](study.json). A separate model reader made these judgments. Familiarity with the paper is possible.

**Check.** At cutoff 0.4 there are six jointly marked cells, at 0.6 none. The score gap has spatial (about 0.681) and bias (0.325) terms. A local peak near 0.951 is compatible with only 9.8 percent for gate. The source selects five of a thousand categories. The illustration normalizes over five entirely synthetic classes, with distinct logits and a gate rather than an altar. Weighted maps retain signed values in the mean. Only the display clips negatives. Color blending cannot support exact lookup. Pointwise overlap depends on the threshold.

**Placement.** C3 puts the two key maps next to a common scale and separates six times the mean from the bias. The unrounded gap is about 1.0064. Subtracting rounded components can give 1.007. The original scene and photographic details cannot be recovered from the synthetic facade. Each full candidate occupies 240 × 166 PDF points. [External manuscript text](placement.tex) is typeset independently of the drawing. The reproduction is a synthetic exercise. No model was trained.

## A different use

Keep the same geometry, support and normalization and connect the field to the actual aggregation rule. Show any separate offset outside the field. Co-registered fields and a shared scale, valid mask and explicit reduction and decision rule. A normalized image per class cannot compare absolute strength. A peak is not an area mean. These associations do not establish causal effects. When support differs, expose each footprint before comparing aggregates. If only scores exist, use a table.

![Synthetic application](probe/figure.png)

Two fields on a plate use 9812 common valid cells. Higher peak 94.8 versus 69 kPa, lower mean 6.8 versus 22.4 kPa. Only the latter trips the mean alarm at 15. Do not fill missing holes with zeros. [Before, after and missing input](probe/selection.json). Registration transfers. Forecast coverage does not specify the solid plate or area reduction. The application is the reviewed visual precedent. The three author-comparison variants stay outside the default pool.

## Replay

Run from the repository root. The generator writes the numerical inputs in a fresh directory. Inspect the PNGs in `options` and the compiled manuscript at placement. The checksums in the record belong to this machine. Font and library changes may change export bytes.

```sh
p=learning/cases/registered-fields
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$p"/placement.tex "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py && pdflatex -halt-on-error placement.tex)
python3 scripts/find.py --query 'Which region makes the average exceed a limit despite a smaller maximum?' --inspect registered-fields --inspect prediction-bands
python3 scripts/find.py --query 'Which region makes the average exceed a limit despite a smaller maximum?' --source-notes --inspect registered-fields
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/selected"
python3 scripts/find.py --task "$p/probe/missing.json" --json
```
