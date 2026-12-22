# Keep the forecast origin visible

[Source, Fig. 1, PDF p. 1](https://proceedings.mlr.press/v70/cuturi17a/cuturi17a.pdf#page=1) · [Study](study.json) · [Bare application](probe/figure.pdf) · [Caption](probe/caption.txt)

A shallow trough and a late trough are different mistakes. Trace the reference with a finger from the last observation through the first forecast. A long stretch of history can earn its space by making that movement possible. An introductory example can stop there. If the question changes to signed deviations, use an aligned residual below. If two estimates have unrelated observation windows, show them separately and make elapsed time explicit.

**What changed after seeing the paper.** A3 gave a residual enough space to expose an overshoot. Its split changes horizontal scale. B2 tried the two aligned rows in `prediction-bands`, without inventing intervals. B3 instead enlarged the future and repeated 16 observations below the history inset. The reader missed the repetition and needed help with the minimum markers. Both arms had an uninterrupted overlay in option one. History supplied a useful trial but no winning composition. C1 restored the visible division and the quiet area underneath the history. C2 keeps continuity while returning to light frames and a black reference. Place the exact cutoff in the external caption. C3 preserves the clock but devotes much of the error row to empty history.

**Evidence.** The [packet](problem.md) and [samples](data.json) describe constructed paths. The reference interpolates anchored values. A 69-sample moving mean with a sinusoidal perturbation blunts the trough. A separately anchored curve with six-sample averaged noise (NumPy seed 2212) preserves depth and adds a reversal. At 395, 398 and 401 the respective minima are −1.73412, −2.40855 and −2.40000. Predicted minus true error of the sharper path reaches 0.94608 at 447. This does not estimate the effect of training. See [reading notes](../../runs/2026-12-22-reading.md) for the empirical scope.

## A different question

Which inflow estimate gets the crest height right but misses its arrival? The catalog is unranked. Compare the time relation with the history of repeated observations. Reject an uncertainty band without intervals and reject the between-report event view without jump data. The [brief](probe/brief.json) declares a shared series, clock, units and issue time plus two complete continuations. The [selection record](probe/selection.json) keeps the original score. The view draws the reference through hour 40 and beyond. The simulated peak at hour 56 is 5.0497 L/s. Storage peaks at 4.0013 at hour 58 and Routing at 5.1564 at 59. The latter is late by three hours. Changing just one issue time to 42 withholds the shared drawing. The renderer takes forecast values in future grid order, including the origin.

![Synthetic inflow on a common clock](probe/figure.png)

```sh
p=learning/cases/shared-origin/probe
python3 scripts/find.py --query 'Which inflow estimate rounds off the crest and which arrives late?'
python3 scripts/find.py --query 'Can I compare heights without hiding a lag?' --inspect shared-origin --inspect prediction-bands
python3 scripts/find.py --query 'Which history belongs to both estimates?' --source-notes --inspect soft-dtw-opening
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/transfer.py "$p/brief.json" --out "$(mktemp -d)/proof"
python3 scripts/find.py --task "$p/missing.json" --json
```
