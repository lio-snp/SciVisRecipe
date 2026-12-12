# Does the early lead survive the budget?

An authored synthetic exercise in comparing optimization paths. The [brief](brief.json) specifies progress over time and an exact matched endpoint ratio. It names neither an encoding nor a recipe. No results from a manuscript enter this directory.

| [Common axes](overlay/figure.pdf) | [One row per method](aligned/figure.pdf) |
| --- | --- |
| ![Shared distance axes reveal the late reversal](overlay/figure.png) | ![Separated paths isolate the rebound](aligned/figure.png) |

**Choice.** Use the [shared axes](full/figure.pdf) for this paragraph. A reader can see which method leads at the same update and where that order changes. The split arrangement makes the rebound easy to inspect but requires comparing heights across two plots. It costs 28 extra points at this placement. Keep the split for a question about the shape of each response in isolation. Both previews use identical measurements and a single key. Neither needs an eligibility channel.

## Source and graphic

[generate.py](generate.py) evaluates two deterministic recurrences on f(x) = h x² / 2, with x at updates −1 and 0 set to 1. The next iterate is x − h x + β (x − x_previous). β is 0.75 for Momentum and 0 for Gradient. Plot the absolute distance from zero at every integer update from 0 through 12. Link the [endpoint table](full/table.csv) to each facet by curvature and update and to the [source](data.csv) by method and pair ID. Compare native distances at update 12. There is no random sample or confidence interval.

The [paper roles](../../docs/paper-roles.md) are organizational references from another field. CopulaCPTS Fig. 3 keeps each method recognizable across plots and Table 1 handles a fixed condition. Transfer the shared key and keep the two method identities visible. Replace the coverage axis with observed updates and move exact terminal ratios into two table rows. SPCI Fig. 4 provided an adjacent example of aligned axes. Try separate rows, then check whether a reader can still order two methods at a glance. The forecasting papers supply no evidence about the optimizers. The [selection](full/selection.json) records matches and lost readings. The [recipe](recipe.json) links the result to the metric-profile composition.

The initial overlay export stopped at a tick outside the plotted limits. Restricting locator output to the displayed interval fixed that mechanical issue. The two previews above were then rendered through the same entry point. The [decision](decision.json) reuses the inspected pixels, without post-processing. Editable source is [traces.py](../../scripts/traces.py) plus the brief and recurrence. The [resolved export](full/resolved.json) reports a 252 by 281 pt single-column placement, scientific typography, mineral palette, light marks and embedded Arial faces. No mathematical glyphs are needed in the axes. Color and grayscale proofs preserve both line styles. Shared initial segments obscure ties.

## Two separate reads · 2026-12-13

**First impression.** An independent agent saw the PDF rasters and captions without code, table, expected answer, design rationale or previous conversation. The common view revealed the blue curve's rebound, temporary recovery and poorer finish on the second objective. The observer favored this view. The lower row in the split version could look better simply because it is lower on the page. The reader could not verify endpoint values at this stage and missed the initial tie. Reference images were supplied after the first impressions.

**Scientific check.** The same reader then saw the unrounded table and observations. Both methods tie at updates 0 and 1. Momentum is closer on 2–12 for h = 0.04. For h = 0.22 it is closer on 2–4 and 9–10 and farther on 5–8 and 11–12. The matched distance ratios at 12 are 0.1098 and 3.1373. These correct the incomplete initial reading. Connecting segments do not identify measured equalities between updates. Absolute distance loses signs. These two constructions establish no general convergence or performance claim.

An isolation replay withheld all application examples and preference feedback. The selector still proposed both organizations with no winner. Both preview manifests had the same artifact hashes on this host.

This was an untimed agent review. The drawing agent knew the source. No owner acceptance, human experiment, print test or independent effectiveness result is recorded.

## Reproduce from the repository root

```sh
p=research/optimization-path
python3 "$p/generate.py"
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/find.py --layer L5 --query optimization-path
for v in overlay aligned; do
  python3 scripts/body.py "$p/brief.json" "$p/data.csv" --preview "absolute-series.$v" --out "proofs/paths/$v"
done
python3 scripts/body.py "$p/brief.json" "$p/data.csv" --decision "$p/decision.json" --out proofs/paths/full
```

The replay checks the archived preview hashes and inputs. On a different font stack or exporter, inspect both local previews and write a new decision beside them. Retain the historical record. See [the handoff](../../docs/body.md) for review scope and exceptions.
