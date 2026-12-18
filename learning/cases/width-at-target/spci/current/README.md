# How can two intervals cover the same number of observations yet miss at different times?

These are local style previews with synthetic data. They use the archived [Wind construction](../samples.py), seed 56113, trial 0, one step ahead. Both methods see the same 151 observations, indices 608–758. Their names identify illustrative roles. No models were fitted. The numbers describe only this construction.

## Repeated observations

![Two intervals around the same observations](prediction-bands/figure.png)

**Caption.** One-step synthetic Wind series with EnbPI above and SPCI below. Black dots fall inside the closed interval and open circles mark misses. Both intervals contain 140 of 151 observations, with mean widths of 6.32 and 2.56 arbitrary units, respectively. The intervals miss different points on the rise and near the peak.

In [Xu and Xie, ICML 2023, Fig. 5, p. 9](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=9), the black observations repeat in front of the envelopes. Keep the repeated bends and a single tint to let readers trace the same point twice. The [archived reconstruction](../fig5/figure.pdf) also shows the effect of lead time. Here, restricting the view to its one-step pair and fixing the vertical scale removes that second question. The caption carries the order and summaries. Use the same material only when the targets, units, lead and time grid match.

## Local coverage and width

![Hit rate paired with width at the same window end](rolling-pair/figure.png)

**Caption.** Rolling coverage and mean width for the same one-step synthetic series. Both panels use the previous 50 observations including the indicated end index, giving 102 complete windows. At end index 720, EnbPI covers 41 of 50 points with mean width 6.32 and SPCI covers 42 with mean width 2.63. Both fall below 90%. Adjacent windows share observations.

[Fig. 4, p. 8](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=8) pairs the local hit rate with width on its own scale. Use the same time limits and line identity on the two sides. Keep the target on coverage alone. The [archived reconstruction](../fig4/figure.pdf) also compares series and shows dispersion across three trials. A single trajectory supports neither a variability band across trials nor a claim about other datasets. Avoid treating the window end as the time of a particular miss.

## Replay and review

Run from the repository root with the same Python environment used for the other cases.

```sh
python3 learning/cases/width-at-target/spci/current/draw.py --out /tmp/spci-current-proof
```

Omit the output flag to refresh these two previews. The script applies the common first-drawing packet and uses the `matched-bands@1` and `rolling-pair@1` drawing settings. It checks the shared sample indices, observations, hits and widths against the archived generator. The reference pages were inspected through the earlier local side-by-side proofs. Only synthetic artwork is distributed here.

Local review covered 432 × 222 pt and 432 × 148 pt placements. The initial terminal tick touched the right spine, and a solid line hid the dashed series during ties. Extending the right limit and drawing the dashes last fixed these in color. Exact overlaps remain less distinct in grayscale. The PNGs, independently rendered SVGs and color and grayscale PDF proofs were opened. Both PDFs use ArialMT. STIX is configured for math, with no mathematical text runs in these plots. All six exports matched a second local build byte for byte. The reviewer saw the code and expected answer. Physical print and owner acceptance remain untested.
