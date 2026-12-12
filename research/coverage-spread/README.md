# Which reported means reach the target?

![Mean marginal coverage on three real series](full/figure.png)

[PDF](full/figure.pdf) · [SVG](full/figure.svg) · [Caption](caption.txt) · [Draft](draft/figure.png) · [Recipe](recipe.json) · [Selection](full/selection.json) · [Typography](full/resolved.json)

## Source and reading

Xu and Xie, [SPCI, ICML 2023, Table 3, PDF p. 9](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=9). The table, caption and neighboring figures were inspected as rendered pages. [The paper record](../../knowledge/paper_roles.json) identifies the edition and checksum. [The CSV](data.csv) transcribes 18 published marginal coverage means and SDs over three trials. Both were multiplied by 100. Means are percentages and SDs are in percentage points. All comparisons are at published precision. Interval width stays in the original table. The illustration is original, with no source artwork included. This secondary reading neither repeats training nor recovers trial-level observations.

The [new brief](brief.json) names the question, units and nominal reference. It supplies no recipe or preferred encoding. The selector returned **evidence-forest → interval-rows**. Dots alone would discard reported spread. A table remains a valid alternative when the reader needs exact numbers or width as well. The original [interval-by-site sketch](../../stylebook/recipes/interval-by-site.svg) supplies an aligned reference. Here the rows name methods and the marks represent dispersion across runs. Interpreting those marks as confidence intervals would require different evidence.

The published table pairs width with coverage. The new figure holds coverage on one common axis so a reader can compare the same method across Wind, Electric and Solar. This sacrifices joint lookup of width and coverage. Repeated gray symbols identify background methods by aligned row labels. Two methods retain distinct emphasis throughout. The criterion is a marginal mean at the reported precision. It does not certify a deployment guarantee or the significance of a difference.

## Revision and review · 2026-12-12

Two separate agents each received only their version's color proof and caption, alongside questions about three other figures. Neither saw source code, numeric keys nor the other review. The first reader located the Solar shortfall and the two apparent ties, but could not confirm equality or distinguish an exceptionally small SD from a missing bar. The revision added intermediate ticks, labels for means at or below target and a numeric readout for the narrowest bar. No number was changed.

The second reader identified Solar EnbPI at 88%, NEX-CP on Electric and Solar at 90%, the other means above 90%, and one SD over three trials. The reader correctly withheld inference about paired differences. Small spreads remain hard to measure visually. Keep the CSV for exact values. The conditional label check in [feedback](../../knowledge/feedback.json) carries forward. The particular color emphasis remains a local choice.

The author checked PNG, PDF color at 144 dpi, grayscale at 96 dpi and SVG rasterization. The final double-column page measures 504 × 150 pt. Minimum text is 7.5 pt. Actual PDF and SVG faces are DejaVu Sans and DejaVu Serif. This is a screen review. Physical print, publication fit in the original article, independent comparative efficacy and owner acceptance remain open.

## Replay

```sh
python3 scripts/find.py --task research/coverage-spread/brief.json --json
python3 scripts/body.py research/coverage-spread/brief.json research/coverage-spread/data.csv --out proofs/spread
```

Edit [the interval adapter](../../scripts/body.py), brief and data for a new placement. The draft preserves the first reading. Its historical selection predates the feedback. The full export includes the revised checks. Keep all evidence roles separate from the repository's earlier pilot.
