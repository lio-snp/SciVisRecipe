# Which sampler leads at the tested budgets?

![Two methods on a smooth and a burst field](full/figure.png)

**Synthetic.** Smooth field on the left, burst field on the right. Both samplers read the indicated fraction of sensors. The vertical axes show reconstruction RMSE over a complete field in mV. Compare heights within a panel. The scales differ. Symbols are the only observations. At 100% both samplers have zero error by construction. [Export caption](full/caption.txt).

## Change in the reading

The [question](brief.json) names no paper, layout or recipe. The [input](synthetic.csv) consists of two hand-set decreasing error sequences for each field. Choose seven fractions, make Scout lower throughout the partial smooth run, reverse the order between the third and fourth burst settings and set the terminal errors to zero. These constructed summaries have no random seed, underlying sensor measurements, replicate statistics or trained estimators.

The [before and after ledger](check.json) records the same input digests at `adaa65d` and on the updated selector. Both prior proposals retained their PNGs. The [overlay](previews/absolute-series.overlay/figure.png) uses grid ticks at 25 and 75, which are ordinary axis ticks, and omits markers at the actual settings 35 and 65. Its star obscures a circle at the endpoint. [Separate rows](previews/absolute-series.aligned/figure.png) help track a single method but put the competing value on another baseline.

The extra [proposal](previews/absolute-series.sampled/figure.png) takes the [source lesson](../../learning/cases/operating-points/README.md) into `absolute-series.sampled`. The name is assigned by the selector. Equal-weight lines connect only the declared levels. Unlike the historical reconstruction the segments are straight. The shared key and square/circle identities survive a switch. A smaller, white-edged circle inside a square preserves equal values at the same coordinates. Distinguish exact equality of supplied numbers from an apparent tie after rounding. A small nonzero difference can still fall below print resolution.

On Burst the errors at 35% are 1.80 and 2.04 mV. At 50% they are 1.42 and 1.23 mV. The last observed Scout lead and first observed Grid lead answer this paragraph. The interpolated intersection does not supply a new setting. The separate Smooth profile is the counterexample to a claim of a reversal everywhere.

## Decision and limits

The coordinator knew the intended comparison and wrote the code. A fresh model reviewer saw L (sampled), M (aligned) and N (overlay) sequentially as randomly relabeled images, seed 148. No text outside the plots or source code was shown. The [first reading](first.md), SHA-256 `cf59951a5f43f6c24a3df218c08f15df38f86f6fd41369ac6d0aed156d1159e8`, preferred N for its names and noticed L's accurate ticks. [After captions, brief and CSV](second.md) the reviewer chose L. The reviewer also knew which was the proposed treatment at that stage. The change cannot isolate a caption effect. Keep L with its caption, retain N as a standalone alternative. This is a daily exercise on a known construction, with no independent transfer test or owner acceptance.

The [decision](decision.json) pins the three inspected proofs. [Selection](full/selection.json), [resolved drawing](full/resolved.json), [output hashes](full/proof.json), [PDF](full/figure.pdf) and [SVG](full/figure.svg) belong together. The 440 × 165 pt export used the scientific type profile with ArialMT actually embedded, matching the SVG outlines. Smallest label 7.5 pt. No math was needed. A 252 pt check with `reading.panel_header=true` stacked the panels and retained neutral identifiers. PDF color at 144 dpi, gray at 96 dpi, SVG via librsvg and PNG inspected. In gray the shapes help, but a nearby point at 80% is hard to separate on Smooth. Verify close values in the data. No physical print test.

## Replay

```sh
p=research/sensor-budget
out=$(mktemp -d)
python3 scripts/find.py --query "Compare models across budgets" --json
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --preview-all --out "$out/options"
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --decision "$p/decision.json" --out "$out/final"
python3 -m unittest discover -s tests -p test_sampled.py
```

The same commands with the baseline scripts and knowledge, the unchanged brief and the unchanged CSV reproduce the first two proposals. The old selector ignored `settings`. The new one validates scheduled values and uses the same pairing evidence at every point. Removing the first Smooth setting from both schedule and rows rendered a six-versus-seven grid. Removing both rows of a scheduled pair from the CSV alone failed. Removing `paired_ids` with `sampled` required deferred the task. Without that direct obligation the two legacy proposals remained available. A graph-search question with different schedules also selected the candidate, without a separate drawing or evaluation claim. The vocabulary missed a question about trading error for abstention. Recover a setting and denominator before transferring it.

For a changing, filtered comparator, retain the eligible pool and failing identities in the table. The [negative check](../../tests/test_sampled.py) excludes this proposal and verifies a blank ratio if no alternate qualifies. The published source supplies no evidence of a missing comparator. This is a constructed guard, separate from the figure reading.
