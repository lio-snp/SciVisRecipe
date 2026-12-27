# Does the factory setting minimize the measured error?

![Synthetic pressure sweeps with each probe's reference and all its best readings](full/figure.png)

**Synthetic.** Read 10 °C on the left and 35 °C on the right. Each probe measures the same target motion at a given pressure and temperature. An open circle marks the factory setting and a solid diamond marks each lowest recorded error for that probe and temperature. A single open diamond at 120 kPa on the right carries both roles. Straight segments guide the eye. Keep the [caption](full/caption.txt) with the [PDF](full/figure.pdf) or [SVG](full/figure.svg).

| Temperature | Probe | Factory pressure and RMSE | Lowest tested RMSE and pressure |
|---|---|---|---|
| 10 °C | A | 75 kPa, 3.40 nm | 1.50 nm at 100 kPa |
| 10 °C | B | 120 kPa, 2.85 nm | 2.25 nm at 145 and 160 kPa |
| 35 °C | A | 75 kPa, 4.70 nm | 2.00 nm at 160 kPa |
| 35 °C | B | 120 kPa, 1.45 nm | 1.45 nm at 120 kPa |

The [brief](brief.json) fixes the two factory pressures independently of the hand-set [28 synthetic errors](synthetic.csv). The seven pressure steps are uneven. There are no underlying instrument runs or replicate uncertainties. The equal values for B at 10 °C and the boundary minimum for A at 35 °C constrain what a reader can infer. The range between observations and the response beyond 160 kPa remain unknown.

## What changed on the same input

Before opening the precedent I proposed aligned probe rows with local factory labels. At revision `2c7f76710aeca2d19f5fb6b781e09eee081019b4`, three rendered alternatives used the exact brief and CSV pinned in the [proof](full/proof.json). Aligned rows made an individual trace easy to follow but omitted some sample marks. The overlay assigned stars to one method irrespective of performance. The [sampled proposal](before.png) showed every actual pressure, with no way to locate the factory pressures from its symbols. The earlier selector ignored the new reading and reference fields. All three had the same width. The identity key uses the existing required paper-wide method colors in both runs.

I opened [Touvron et al., Fig. 5, p. 6](https://arxiv.org/pdf/1906.06423v4#page=6) and [Table 5, p. 12](https://arxiv.org/pdf/1906.06423v4#page=12) as page images on 2026-12-27. A training resolution fixes one curve. A black dot records a matching test resolution, while a red triangle records the best observed accuracy on that curve. The left plot has a denser sweep than the printed table. See the [source reading](../../learning/cases/matched-peak/README.md#reading) and [inspection record](../../knowledge/inspections.json). Source artwork stays with the publisher. Reuse rights were not established.

The [paired-sample precedent](../../learning/cases/operating-points/README.md) supplies a common pressure schedule and the sampled renderer. Choosing the winner at each pressure would change the scientific question, as in the [selection-scope comparison](../../learning/cases/selection-scope/README.md). The new `matched-peak@1` extension to `sampled-pair@1` keeps method identity through crossings and changes the role markers within each trace. Remove the reference marks and the factory question is lost. Remove the diamonds and the shared minimum for B relies entirely on the reader distinguishing equal heights. A table is preferable for the exact gaps alone.

## Review and limits

On 2026-12-27 I inspected the 440 × 165 pt PNG at 300 dpi, PDF in color at 144 dpi and gray at 96 dpi, and SVG rasterized at 880 px. The PDF embeds ArialMT. The smallest labels are 7.5 pt. The original draft used separate response ticks. A later proof shared the response scale but nested the two symbols at a coincident observation. Its 8.8 pt circle plus a 1.05 pt stroke outweighed the type in the key. The large-symbol proof is preserved privately with PNG SHA-256 `39121e56aa8d7a7d6469c95a6bcdc058e3352d4d77bca73a8aec77ba03a4e2b7`.

The compact revision holds the inputs, axis limits, type, palette and 0.82 pt lines fixed. Each observation has one marker. Ordinary dots measure 2.10 pt. The open circle spans 4.35 pt including its stroke. The solid diamond spans 4.53 pt across its diagonal. The open diamond spans at most 4.95 pt including its corners. These are design dimensions for this particular 7.5 pt key. Only data with a coincidence get the Both entry. At 96 dpi the two tied minima remain separate. The open diamond at the right minimum is small enough that the key matters.

I knew the construction and wrote the code. The first independent model reader saw only the earlier large-symbol proof at 144 dpi, without code or caption. It identified all four patterns, including the tie and the combined roles, but could not recover the panel conditions. It also misread the unit throughout. For Probe A on the left it reported “3.4 mm” and “1.5 mm”. The axis and source data give 3.40 nm and 1.50 nm.

A second independent model reader compared the two 144 dpi proofs. It preferred following the curves in the compact revision, but found the old circles easier to locate and needed more attention to distinguish the smaller roles. It also read nm as mm without a caption. With the external caption repeating the metric and unit, it corrected the unit to nm and identified both temperatures and the conditions. Keep the caption adjacent. Two model readings cannot establish human readability or isolate a caption effect.

The [decision](decision.json) binds the revised proposal. The [resolved record](full/resolved.json) keeps the source extension under `transfer.extension` and native settings and values under `used.by_method`. The [selection](full/selection.json) retains rejected alternatives. This is an informed local exercise without owner acceptance, a print test or an independent efficacy result. No source artwork or measured instrument records were imported.

Removing `reference_settings` explicitly deferred selection. The preview command then refused to draw. Dropping a scheduled reference from the CSV also fails the complete-grid check. The [regressions](../../tests/test_matched_peak.py) cover the opposite direction, omitted IDs, a missing source, a setting between samples, a tie within one trace, role coincidence and the unchanged ordinary path. When a role lies exactly on another method's observation this overlay refuses to hide the ambiguity. Use separate traces then. Visually inspect near-overlaps and recheck the actual provenance of a predeclared setting.

## Replay from the repository root

```sh
p=research/probe-pressure
out=$(mktemp -d)
q=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["gap"])' "$p/brief.json")
python3 scripts/find.py --query "$q" --json
python3 scripts/find.py --query "$q" --inspect matched-peak --inspect selection-scope --json
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --preview-all --out "$out/previews"
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --decision "$p/decision.json" --out "$out/reviewed"
python3 -m unittest discover -s tests -p test_matched_peak.py -v
```

For the control, read the same two inputs through the earlier scripts and library in a fresh directory. The old sampled PNG has SHA-256 `2adb67bcc1333642fc5bb029d40f37f137a1a59f75de7862f73040d4c9f37b8a` on the reviewed installation. Differences in fonts or renderer versions call for reinspection.

```sh
mkdir "$out/base"
git archive 2c7f76710aeca2d19f5fb6b781e09eee081019b4 | tar -x -C "$out/base"
python3 "$out/base/scripts/find.py" --task "$p/brief.json" --json
python3 "$out/base/scripts/body.py" "$p/brief.json" "$p/synthetic.csv" --preview-all --out "$out/before"
```
