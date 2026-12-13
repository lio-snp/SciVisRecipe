# When did coverage slip, and what did the interval look like?

[Chen Xu and Yao Xie, Sequential Predictive Conformal Inference, ICML 2023](https://proceedings.mlr.press/v202/xu23r.html) · Results, pp. 8–9 · [Parent case](../README.md) · [First readings and revisions](review.md) · [Recipe](recipe.json)

**Decision.** Keep the original figures for the paper. Our earlier [frozen candidates](../blind/proposal.md) started from Table 3 and compared averages. A dot per method can tell a reader which mean is lower. It discards the timing of misses and the shape of an interval through a sudden rise. Ask which of those readings the paragraph needs before deciding to summarize. The two reconstructions below use **synthetic data**. No model was fitted.

## Fig. 4

[Original, p. 8, right column](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=8) · [Study PDF](fig4/figure.pdf) · [SVG](fig4/figure.svg) · [Configuration](fig4/resolved.json)

![Constructed rolling coverage and width across three paired time axes](fig4/figure.png)

**Synthetic example.** Rolling hit rate on the left and mean interval width on the right. The dashed line marks 90%. Each curve averages three constructed trials and the shading spans one population SD on either side, clipped to the visible axes. The original caption describes variability across trials without specifying the shading calculation.

**Read the source.** The low black line in the Wind width plot provides a starting point. Move horizontally to its coverage at the same index. In Solar the broad magenta arc pulls attention away from smaller gaps near the bottom. The legend repeats in the quiet area beneath the coverage curves. It identifies the same four methods on both sides. The black line can approach or cross the target. A mean in Table 3 cannot establish coverage in each window.

**Borrow the alignment.** Give each series a row. Pair quantities with different units on separate axes. Align sample IDs, window endpoints and horizontal extents within each row. Set the width scale in native units for that series. Keeping the threshold only on the coverage side prevents it from acquiring a second meaning. Overlapping windows are dependent. A shared index across datasets need not mean the same time. If only a pooled number exists, use the table. Never infer a path from it.

## Fig. 5

[Original and Table 3, p. 9, left column below the table](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=9) · [Study PDF](fig5/figure.pdf) · [SVG](fig5/figure.svg) · [Panel summaries](fig5/resolved.json)

![Six constructed envelopes around one repeated wind trace](fig5/figure.png)

**Synthetic example.** Every panel repeats the same 151 wind observations in black. Blue shows the constructed prediction interval. One step compares (a) with (c), four steps (b) with (f). Then follow SPCI from (c) to (f). The one-step pair each covers 140 points. At four steps the two bands cover 140 and 135 points, respectively. A narrower band can miss the 90% target. Values apply only to these constructed samples.

**Read the source.** The flat upper bands occupy much of their axes. In the next rows the blue edges turn with a drop, a plateau and a rapid recovery. The black dots, including escaped points near the peak, let readers distinguish genuine tracking from merely shrinking the band. Overlaying all six ribbons would hide both the edges and the misses. Removing the dots would leave no way to tell whether a narrower band was misplaced.

**Borrow the comparison.** Hold the observed trajectory and time limits fixed. Repeat it once per available condition. Use a single tint for the same scientific object. Change one factor at a time when reading. The two columns do not encode one universal pair of horizons. The original SPCI mean width rises across all four leads while the EnbPI four-step width is slightly lower than at one step. Vertical ranges vary, so compare the printed numbers for magnitude. Use common limits where direct thickness comparison matters more than local detail. If the bands summarize replicate dispersion instead of predictive intervals, explicitly change their definition and the question.

## What stays outside the axes

- In the source PDF, the plot objects contain ticks, axis labels and keys. Fig. 5 also has a short condition, math and local coverage and width above each axis. These values belong to that particular interval. There is no additional figure-wide headline.
- The page separately sets the lettered dataset or method and horizon below each panel. Let TeX own those subcaptions and the explanatory figure caption. Use the caption to give the window, uncertainty definition, comparison pairs and exceptions. Use the surrounding prose for interpretation. Table 3 retains precise one-step summaries for six methods. Its trial summaries and the example window have different scopes.
- Opened the original pages and both complete figure regions on 13 December 2026. Measured the embedded PDF text matrices and fonts. The comparison crops span 234 PDF points. Plots use DejaVu Sans at about 3.64 and 4.12 pt respectively, with an oblique math face in Fig. 5. The page uses Nimbus Roman at 8.97 pt. Our combined previews use Times New Roman for that layer on the reference machine. The 0.26 pt method lines and 30% trial shading in Fig. 4 serve a different purpose from the 25% blue intervals in Fig. 5. Treat the tiny plot type as a study of this placement only. Check the exported faces in each `resolved.json`.
- The public PDF and local comparison crops stay outside this repository. No permission to redistribute the original artwork is assumed. The [recipe](recipe.json) records the version hash and external captions. This is a source-guided correction to an exposed case.

## Use on another question

```sh
python3 scripts/find.py --query "Compare uncertainty envelopes from two simulators against the same sensor measurements."
python3 scripts/find.py --query "How do latency and throughput change over time?"
```

The first query returned `spci-f5`. Open the linked image and check sample correspondence before drawing. The [sensor implementation](probe.py) calls the same `plot_band` as Fig. 5. The second query returned `spci-f4`. Use two aligned time axes and omit the coverage line unless a target is actually defined. A query for one average at a fixed target needs neither trajectory.

![One synthetic heat pulse observed against two simulated envelopes](probe/figure.png)

**Synthetic transfer probe.** Black points are 81 simulated temperature readings. A four-second lag leaves the rising edge outside simulator A’s wide envelope. The narrower envelope B tracks the pulse but misses four readings, including the two injected excursions. Both axes have identical limits. Two simulators with one pulse require only two panels. No forecast leads or coverage guarantee are implied. Seed 231. [PDF](probe/figure.pdf) · [SVG](probe/figure.svg). This exercise is exposed and carries no independent evaluation credit.

## Rebuild

Run from the repository root with the normal plotting dependencies. The reference run used NumPy 1.26.1 and Matplotlib 3.9.2.

```sh
study=learning/cases/width-at-target/spci
python3 "$study/draw.py" --out /tmp/spci-study --parts
python3 "$study/probe.py" --out /tmp/spci-study/probe
```

[Sample construction](samples.py) uses seed 56113 plus trial and method offsets. Wind combines a piecewise latent path, disturbances and a delayed regime change. The wide comparison band stays nearly level. A second family follows regimes with transient widening. [Drawing code](draw.py) computes every panel summary from its endpoints. The one-step pair in Fig. 5 supplies trial zero of the same methods in the Wind row of Fig. 4. For the other series or methods, synthetic miss events and widths are specified directly. Windows end at the plotted sample and contain 50 points for Wind or 100 for Solar and Electric.

The combined proofs include the lettered labels for comparison. With `--parts`, each figure folder also contains plot-only PDFs and `placement.tex`. Compile the latter from its folder with `graphicx` and `subcaption` in the manuscript preamble. Use one placement path to avoid duplicating labels. Replace the synthetic caption and data together for a real study.
