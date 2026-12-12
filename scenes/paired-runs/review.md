# A lead that changes hands

[First draft](draft/figure.png) · [Placed result](final/figure.pdf) · [SVG](final/figure.svg) · [Source](draw.py) · [Recipe and paper caption](recipe.json) · [Export record](final/resolved.json)

![Earlier schedule leads by 0.001 on seed 42 and MoE leads by 0.011 on seed 43. Lines link the same configurations.](final/figure.png)

## A question for an opening paragraph

A reader picking a configuration from a single run might expect the order to persist. This secondary analysis asks whether it persists for two particular rows. It uses published research and an illustrative editorial assignment. The authors did not commission this figure. The selected pair demonstrates a possibility. It gives no estimate of how often a reversal occurs.

Use [Table 4](https://arxiv.org/pdf/2610.31818v1#page=24) for a lookup and the [four-row proof](../../research/seed-sensitivity/README.md) for within-row changes. The opening needs the **between-row** lead at each seed. A single crossing exposes both orders. If the same lead is already obvious in a placed figure, refer to it. Do not place both treatments together without reconciling their keys. The earlier proof assigns shapes to seeds and this one assigns shapes to configurations.

### Selection and composition

Run [the brief](brief.json) through the normal selector. The [returned plans](selection.json) include a metric profile and a resource frontier. The first supports the comparison of matched conditions. The second would answer a budget question and has no paired-seed reading path. Both return an empirical profile. The opening uses the motivation profile with the same controlled contrast layout. The profile change accompanies a change of encoding, from a metric axis to two ranks. No score adjustments were made.

* Start with the [rank primitive](../../stylebook/primitives/rank.svg) and [paired subjects](../../stylebook/micro/paired-subjects.svg). In the [contrast](../../stylebook/micro/contrast.svg) example a difference belongs to a specific location. Here the unsigned gaps sit inside the corresponding seed columns. The [metric profile](../../stylebook/compositions/metric-profile.svg) puts exact numbers beside shapes. Preserve that proximity and replace its multiple axes with just two ordinal levels. The existing close-ranks feedback matters at a lead of 0.001.
* Use precise vectors throughout. These inputs have neither a spatial frame nor a physical scene. A continuous background would suggest measurements between seeds. Two unheaded connectors carry identity. The break at the intersection lets both configurations pass through without implying an operation. Color and shape persist in the resource table.
* A plain background, four sparse labels and one owner per endpoint allow open callouts. The lettering decision drives the measured two-line groups in the drawing. The label and decimal share one center. An enclosing module would imply extra structure. A single fine rule separates the resource lookup from the ranking. It has no numeric value. The manuscript caption remains outside the drawing.

## Sources opened before drawing

On 2026-12-12 the drawing agent opened rasterized pages of Chu, Pai and Ma, [Nested Sparsity for Scalable Pretraining and Continual Learning, v1](https://arxiv.org/pdf/2610.31818v1), and compared the prior placed figure and linked Stylebook SVGs. Source PDF SHA-256 was `bbcf944c6a1d010a89336e78fee1dc7eaea2e928ed0190e4efca170a198f4651`. Source artwork remains link only. Reuse permission and source font metrics are unverified.

| Source | Observation | Interpretation | Adaptation and limit |
| --- | --- | --- | --- |
| [Table 4, p. 24](https://arxiv.org/pdf/2610.31818v1#page=24) | Rightmost cells pair losses with a slash. Storage and FLOPs have separate headings. Seed order is in the caption. | A compact cross-row lookup hides the sign of each lead until the reader pairs the right numbers. | Unpack both seeds into named columns. Keep the table's fine rules and column alignment only in the resource footer. Moving the resource headings away from their values made the first draft harder to scan. |
| [Figure 2, p. 6](https://arxiv.org/pdf/2610.31818v1#page=6) | Diamonds, stars and squares mark descending traces. Light grid lines and a shaded right margin sit behind the data. Colored equations occupy open space at lower left. | Different shapes preserve identity where curves nearly meet. The quiet corner lets secondary text share the plot. | Keep a diamond for MoE and set exact gains in open space between endpoint labels. Replace fits, shaded extrapolation and equation key with measured endpoints and ordinal correspondence. Without distinct shapes the crossing becomes hard to track in gray. |
| [Figure 5, p. 9](https://arxiv.org/pdf/2610.31818v1#page=9) | Blue and green read blocks span rows of white write cells. Short headings and parameter counts sit directly above and below their columns. | Alignment distinguishes stable row identities from changing groups. Counts need little decoration when they sit under their owners. | Keep headings over the same two ranks and bind costs to repeated markers in the footer. The crossing deliberately breaks row identity because rank changes. Copying the read blocks would make the endpoints look like operators. |

## Numerical check

The [shared transcription](../../research/seed-sensitivity/data.csv) preserves the published precision. Rows 1 and 6 each have 200M active parameters and 10B training tokens. On seed 42, MoE minus earlier schedule is 3.108 − 3.107 = 0.001 nat. On seed 43 it is 3.113 − 3.124 = −0.011 nats. The drawing reports absolute gaps. The lower value is always above the higher one. These rows differ in architecture and resources, including 787M versus 935M stored parameters and 1.00× versus 1.06× forward FLOPs. Neither causality nor a stable ranking follows from these two seeds. Rows 5 and 8 also report both seeds and remain in the original analysis.

## Reproduce

From the repository root, use a fresh output directory.

```sh
python3 scripts/find.py --task scenes/paired-runs/brief.json --json
python3 scenes/paired-runs/draw.py --out /tmp/seed-crossing
```

Use [the single-column proof settings](../../docs/review.md#study-proofs) for both output folders. Retain all decimal places, check the cost rows and verify the caption against Table 4 when adapting the drawing. A tie needs its own level or a return to a common metric axis.

## Placement review, 2026-12-12

The drawing agent knew the intended order and had the code. Both versions were opened as native PNGs, 504 px color PDF proofs, 336 px grayscale PDF proofs and 336 px SVG and PNG proofs.

| Version | Observed problem or repair |
| --- | --- |
| [Draft](draft/figure.pdf), 252 × 136 pt, 1050 × 566 px PNG | The crossing was immediate but two equal vertical spans could imply equal effects. The lines touched like a junction. The resource explanation floated to the right of two uneven rows. |
| [Revision](final/figure.pdf), 252 × 150 pt, 1050 × 625 px PNG | Explicit rank, local gap units, a white break and an aligned resource table restored the distinction between order and magnitude. After one more alignment pass the configuration heading shared its left edge with the names. In gray the diamond can be traced from the higher loss at left to the lower loss at right. The footer remains secondary. |

PDF MediaBox and SVG viewBox match for each version. The two exports report TimesNewRomanPSMT and TimesNewRomanPS-BoldMT. Seed labels use 10 pt bold, endpoint names 9.5 pt regular, decimals 9 pt and resource entries 8 pt. The STIX math setting is idle. No formula is needed for a two-number subtraction. The widest open group measures 67.312 × 24 pt with padding. Neither this group nor the measured decimal crosses its marker at placement size. The four callouts remain open under the brief's plain background and sparse labels.

**Transferable check.** Label the scale as rank when equal vertical spans represent unequal gaps. Preserve each resource header above its values. **Conditional use.** A crossing helps when order changes for an identified pair. Additional competitors or ties can require a shared metric axis. **Local edit.** The break width and small footer alignment correction belong to this size and font. The palette and emphasis remain unapproved. This is a screen review and a secondary analysis of printed losses. There was no physical print test, independent reader study or training replication.
