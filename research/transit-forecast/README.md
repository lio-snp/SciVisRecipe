# What does a narrower prediction interval miss during a transit?

The [question](question.md) specifies one simulated star and 141 successive one-minute forecasts per system. Full-event averages answer how much width the narrower system saves. They cannot show which edge it misses or whether both systems miss the same brightening.

![Same synthetic light curve with two one-minute forecast intervals](full/figure.png)

**One event, nominal 90% intervals.** Top, Fixed covers 114/141 observations at a mean width of 0.180 percentage points. Bottom, Phase-aware covers 131/141 at 0.251. Open circles fall outside the bounds. Fixed saves 28.18% in mean width relative to Phase-aware. Both systems miss above the upper bound at minutes +1 through +5. The compact arrangement follows the same order from left to right. [PDF](full/figure.pdf) · [SVG](full/figure.svg) · [Caption](full/caption.txt) · [Compact alternative](previews/prediction-bands.columns/figure.png)

![Rolling coverage and width of the same paired forecasts](diagnostic/figure.png)

**Complete trailing windows.** The x coordinate marks the last of 15 measurements. At +10 the window centered on the brightening contains only 10 hits for Phase-aware despite 131 hits across the entire event. Overlapping windows share data. [PDF](diagnostic/figure.pdf) · [SVG](diagnostic/figure.svg) · [Caption](diagnostic/caption.txt) · [Scientific and visual checks](review.md)

## Reproduce the decision

Run from the repository root with the scientific Python environment used for the [body figures](../../docs/body.md). The [generator](generate.py) uses only the Python standard library. The two briefs request readings and give the same method identities. Neither names a paper, a visual lesson or a layout.

```sh
d=research/transit-forecast
out=$(mktemp -d)
cp "$d/generate.py" "$out/"
python3 "$out/generate.py"
cmp "$d/observations.csv" "$out/observations.csv"
for b in brief diagnostic; do
  python3 scripts/find.py --task "$d/$b.json" --json > "$out/$b.json"
  python3 scripts/body.py "$d/$b.json" "$out/observations.csv" --preview-all --out "$out/previews"
done
python3 scripts/body.py "$d/brief.json" "$out/observations.csv" --decision "$d/decision.json" --out "$out/full"
python3 scripts/body.py "$d/diagnostic.json" "$out/observations.csv" --decision "$d/diagnostic-decision.json" --out "$out/diagnostic"
```

The final commands replay a review bound to the archived previews. If a font or rendering change affects any selected bytes, stop and inspect a new set before recording a new decision. Keep the original evidence. Edit the [tracking brief](brief.json), [diagnosis](diagnostic.json), [paired data](observations.csv), [drawing parameters](../../knowledge/relationships.json), [joins](../../scripts/band_data.py) or [renderer](../../scripts/band_views.py) at its source.

## What was learned

| Reader's question | Fixed and varied | Use in this example | When to stop |
| --- | --- | --- | --- |
| Where did a forecast miss? | Repeat the observations and scale. Change the band. | [Fig. 5 reading](../../learning/cases/width-at-target/spci/README.md#fig-5) → `matched-bands@1` → [selection](full/selection.json) → [drawing](full/resolved.json). | Different measurements, leads or sample grids need reconciliation. |
| Did saving width cost coverage at that time? | Keep the method, clock and window. Change the measured quantity. | [Fig. 4 reading](../../learning/cases/width-at-target/spci/README.md#fig-4) → `rolling-pair@1` → [selection](diagnostic/selection.json) → [drawing](diagnostic/resolved.json). | Aggregate rates cannot recover the trial path. No window, no local rate. |
| How much narrower on average? | Compare endpoint differences on the same 141 times. | The caption pairs both means with their methods. | This comparison cannot attribute an effect to a phase rule. |

Use the [integration guide](../../docs/body.md#apply-a-lesson-to-a-new-comparison) to add a different reading. This exercise uses invented measurements and a known design precedent. It gives no evidence of forecast calibration or independent transfer to new research.
