# Which knob changed?

[Brief with source table](brief.json) · [CLI decision](selection.json)

**Keep Table M2.** The probe uses one tenth of the base learning rate. Both runs use batches of 16 examples and 400 steps.

## Agent review · 2026-12-12

| Dimension | Finding |
|---|---|
| Scientific fidelity | 0.0001 / 0.001 = 0.1. Only the learning rate differs among the listed settings. The brief stipulates equal initialization and ordering. |
| Argument | The task is reproduction. There are no losses or other outcomes from which to infer improvement. |
| Perspective | A logarithmic comparison could emphasize the order of magnitude. A workflow could show the unchanged optimizer. Neither improves exact lookup here. |
| Reference transfer | [02](../README.md#inspected-references) aligns comparable operations. The existing columns already align both configurations. No need to reproduce the predictor diagram. |
| Compression | Keep the precise values in their source cells and state the factor once. |
| Text and formula | Retain leading zeros and the base/probe IDs. Avoid a generic “smaller” label. |
| Placement | No new figure. The table values were inspected as data. Publication layout was unavailable. |
| Preference | No new styling decision or owner rating. |

Reopen if schedules vary over time. A trajectory with shared step coordinates would then answer a new question.
