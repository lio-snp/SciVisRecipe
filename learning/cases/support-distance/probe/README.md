# Where do two forecasts widen relative to earlier measurements?

![Two synthetic thermocouple forecasts over the same forty evaluation readings. Six crosses locate earlier calibration samples in each panel.](figure.png)

**Synthetic warm-up, one-second lead.** Top, Constant misses the first four readings below and the last seven above its limits. Bottom, Variable widens away from the calibration times. The crosses show measurements from a previous run. Filled and open circles show covered and missed evaluation readings. See the [caption](caption.txt) and [reviewed choice](decision.json).

## What changed

On 2026-12-18 I opened [Lakshminarayanan, Pritzel and Blundell, Fig. 1, p. 6](https://papers.nips.cc/paper_files/paper/2017/file/9ef2ed4b7fd2c810847ffa5fa85bce38-Paper.pdf#page=6) as a full page and enlarged figure. Red training dots recur inside a wider blue reference domain across four panels. The last panel's vertical ticks extend to ±300 while earlier panels label ±200. I kept the repeated samples and used common limits throughout because comparing absolute widths matters here. The original shows predictive means and dispersion. These synthetic intervals instead have explicit endpoints and a separate evaluation run. Reuse rights were not established. No source artwork is included.

I ran the same [brief](brief.json) and [CSV](observations.csv) through the ordinary selector and both automatic proposals on `aa1aa18` and after the change. The brief specifies the scientific question and sample roles without naming a source, lesson or layout. [Before](before/figure.png), every evaluation reading is visible, but neither proposal locates the six calibration measurements. [After](figure.png), both proposals repeat C1 at (11.5 s, 26.2 °C) through C6 at (27.5 s, 28.9 °C). The [two](before/proof.json) [proofs](proof.json) pin identical input hashes. The base lesson remains `matched-bands@1`. Its optional `observed-support@1` extension is recorded in [selection](selection.json) and in [resolved transfer and coordinates](resolved.json).

The [generator](generate.py) constructs the variable half-width as 0.44 + 0.016 d² °C for distance d in seconds to the closest calibration time. This relation is built into the example. Evaluation is at seconds 1 to 40 only. Both versions give 29/40 covered at mean width 1.00 °C and 40/40 at 1.832 °C. Neither the calibration values nor the number of crosses enter those summaries.

## Review at placement

I inspected both versions in PNG, independently rendered SVG at 1008 px and grayscale PDF at 672 px. I also checked the final color PDF at 1008 px. In the 504 × 137 pt columns the first cross crowds neighboring circles in grayscale. In the 504 × 235 pt rows the six crosses remain separate, even though two touch the upper boundary. The repeated time positions let me trace C6 vertically before the late misses. The caption is needed for method order and symbol meaning. Tick labels are 7.5 pt and axis labels 8.5 pt. PDF resources and SVG outlines both report STIXGeneral-Regular. This is an informed local screen review. There was no independent reader, physical print check, owner decision or efficacy test.

## Reproduce

From the repository root, using Python 3.11.5, NumPy 1.26.1 and Matplotlib 3.9.2 for this run, regenerate both complete preview bundles next to a copy of the decision. The final command checks the preview hashes before exporting. Inspect changed proofs before recording a replacement decision. The repository keeps preview hashes and the selected PNG. PDF and SVG exports are regenerated in the scratch directory.

```sh
p=learning/cases/support-distance/probe
out=$(mktemp -d)
python3 "$p/generate.py" > "$out/observations.csv"
cmp "$p/observations.csv" "$out/observations.csv"
python3 scripts/find.py --task "$p/brief.json" --json > "$out/options.json"
python3 scripts/body.py "$p/brief.json" "$p/observations.csv" --preview-all --out "$out/previews"
cp "$p/decision.json" "$out/decision.json"
python3 scripts/body.py "$p/brief.json" "$p/observations.csv" --decision "$out/decision.json" --out "$out/full"
cmp "$p/figure.png" "$out/full/figure.png"
python3 -m unittest discover -s tests -p test_support_distance.py -v
```

For another series set `comparison.reading.observed_support` to true, declare `samples` in the inputs and supply one common `comparison.landmarks` record as shown in the brief. The role may be training or calibration. Each point needs an independent ID, time in the same clock units and a measured value in the declared response unit. Times may fall between evaluation readings. This extension requires the same facet and a common evaluation range. It cannot infer samples from interval widths, substitute evaluation observations or display different training sets for each method.

**Counterexample.** Removing just `samples` from the declared inputs returned `defer` with no candidates. Both prediction proposals reported the missing input and `--preview-all` refused to draw. The [tests](../../../../tests/test_support_distance.py) also check missing or malformed records, conflicting IDs, facet and time mismatches, both layouts, shared limits and unchanged evaluation counts.
