# How three forecasting papers divide the work

Use [the paper records](../knowledge/paper_roles.json) to ask what a neighboring paper lets a reader compare and what it leaves elsewhere. These three method papers provide examples from conformal forecasting. They cannot estimate how common any chart is, establish a venue rule or predict an author's taste.

```sh
python3 scripts/find.py --layer papers --query "target sweep"
python3 scripts/find.py --layer papers --query "spci-f4" --json
```

Layer search returns the whole matching paper so the surrounding table or appendix stays available. For a task, describe the subfield, duty, reading question and data structure in the comparison brief. Inspect the matching dimensions and the original pages before transferring anything. The records store a short structure name separately from the actual grouping, variable, metric, identity and uncertainty. A match on structure alone can still change the scientific question.

| Subfield | Duty | Question | Structure | Inspect together |
| --- | --- | --- | --- | --- |
| multi-step conformal forecasting | main_results | ordered | target sweep | [CopulaCPTS Fig. 3](https://proceedings.iclr.cc/paper_files/paper/2024/file/8707924df5e207fa496f729f49069446-Paper-Conference.pdf#page=8) tracks levels by target. [Table 1](https://proceedings.iclr.cc/paper_files/paper/2024/file/8707924df5e207fa496f729f49069446-Paper-Conference.pdf#page=7) retains printed values and flags insufficient coverage at one target. |
| multi-step conformal forecasting | robustness | ordered | horizon sweep | [CopulaCPTS Fig. 5 and Table 2](https://proceedings.iclr.cc/paper_files/paper/2024/file/8707924df5e207fa496f729f49069446-Paper-Conference.pdf#page=9) occupy the same row. One varies particle horizon. The other compares policies on a different dataset. |
| sequential conformal forecasting | main_results | uncertainty | method by dataset | [SPCI Table 3](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=9) pairs marginal coverage with width and reports standard deviations. Nearby Fig. 5 shows a particular wind series with prediction intervals. |
| sequential conformal forecasting | diagnostics | local | time series | [SPCI Fig. 4](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=8) follows rolling coverage and width for a subset of the table's methods. [Fig. A.1](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=19) marks known simulation events. |
| sequential conformal forecasting | robustness | uncertainty | training size sweep | [EnbPI Fig. 2](https://proceedings.mlr.press/v139/xu21h/xu21h.pdf#page=8) compares trial distributions. Fig. 1 above varies the target, with a different method key. |
| sequential conformal forecasting | diagnostics | eligibility | time series | [EnbPI Fig. 3](https://proceedings.mlr.press/v139/xu21h/xu21h.pdf#page=9) separates outcomes from hit indicators. Check the two displayed date ranges before aligning a new status strip. |

## What survives at page scale?

On 2026-12-13 a drawing agent reopened the publisher pages at 96 dpi and checked the captions against the plots and tables. See the `visual` notes on selected records for first impressions, identity cues, possible transfers and cautions. These are local observations with prior knowledge of the tasks. They carry no reader timing or author endorsement.

| Reading | Preserve | Check before reuse |
| --- | --- | --- |
| Follow a method across conditions | In CopulaCPTS Fig. 3, follow the red path across targets and down to size. Dots show sampled conditions. One key serves six panels. Table 1 gives a fixed-target lookup. | Shaded bands compete with close lines. The caption rules out some small regions on coverage grounds. Preserve those constraints beside the comparison. Match named settings and methods before using the table, which covers additional cases. |
| Explain a local change | In SPCI Fig. 4, track the black curve horizontally across two metrics in each series. Lines alone convey the dense time steps. Table 3 preserves marginal values and dispersion. | The magenta band draws attention first. Try a quieter fill and shared key. Match on series names because the last two series swap places between the figure and table. |
| Separate outcomes and qualification | In EnbPI Fig. 3, the binary rows make misses visible without adding symbols to each bound. | The outcome and status windows end in different months. Align a status strip only after verifying identical positions and extents. Keep one nearby definition of the test. |
| Compare several metrics | [EnbPI Fig. 4](https://proceedings.mlr.press/v139/xu21h/xu21h.pdf#page=9) keeps one method key above three panels. | A prominent path in the outer panels is easier to follow than the clustered alternatives. Check the middle metric and crossings before describing a consistent lead. |

**A limit on transfer.** None of these comparisons establishes a cumulative intervention. With actual successive states, one possible adaptation keeps the starting level, intermediate heights and final level on a common scale. Put each signed change between its two states and name the initial denominator once. Reserve unrounded values for the companion table. Check that the increments telescope and preserve joint operation names. This design inference requires its own evidence and visual comparison.

## Transfer a reading task

- **Procedure.** [SPCI Fig. 3](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=4) traces a residual back to an update. [Algorithm 1](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=5) orders the update after prediction. Keep both only if the loop and the timing need distinct explanations.
- **Magnitude and qualification.** The most compact chart may already be a table. For change across a condition, keep the measured order and the same method key. If replacing absolute outcomes with ratios, explicitly recover the denominator identity, the support of each pair and any necessary raw units. An individual hit, a coverage average and a lower-bound check are different observations.
- **A single target.** In the [width comparison](../learning/cases/width-at-target/README.md), the closest rival and the closest one reaching a specified mean coverage can differ. Compare the full field when variability matters. Keep both rows for a changed rival and mark the coverage shortfall on its owner. One exact sentence beside the existing table may be enough.
- **Ablation.** [CopulaCPTS Table 5](https://proceedings.iclr.cc/paper_files/paper/2024/file/8707924df5e207fa496f729f49069446-Paper-Conference.pdf#page=20) compares search policies. [SPCI Table A.1](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=18) changes feature availability relative to Table 1. Neither supplies an ordered additive decomposition. For that task, require actual intermediate outcomes, a named initial denominator and the intervention order. Treat joint operations as joint.
- **Case selection.** [CopulaCPTS Fig. 4](https://proceedings.iclr.cc/paper_files/paper/2024/file/8707924df5e207fa496f729f49069446-Paper-Conference.pdf#page=9) gives a spatial interpretation of region size. [Fig. 10](https://proceedings.iclr.cc/paper_files/paper/2024/file/8707924df5e207fa496f729f49069446-Paper-Conference.pdf#page=20) includes recurring examples. Match cases and count unique samples before claiming more evidence.

The version, SHA-256, one-based page list and viewing limits are attached to each paper. The supplied EnbPI PDF ends after references. Its discussion of appendix contents is recorded separately from direct visual observations. All source illustrations remain with their publishers.
