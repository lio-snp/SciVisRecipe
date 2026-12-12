# Which decoder fits?

[Brief and data](brief.json) · [Actual retrieval](selection.json) · [Source](draw.py) · [Settings](resolved.json) · [PNG](figure.png) · [PDF](figure.pdf) · [SVG](figure.svg)

**Caption.** Six synthetic decoders answer the same 100 prompts under one load. At 6 ms or less, D gives the most correct outputs (85). A cross identifies an option for which another candidate is at least as good in both dimensions and strictly better in one.

## Agent review · 2026-12-12

| Dimension | Finding |
|---|---|
| Scientific fidelity | B beats C on both axes. E beats F. E scores 91 but takes 8 ms. D lies exactly on the inclusive boundary. Each latency is a constructed constant, with no replicates or error estimates. |
| Argument | At 4 ms B wins, at 6 ms D wins and at 8 ms E wins. The plot supports choosing among six discrete candidates. |
| Perspective | Both the resource frontier and the metric profile were eligible. A paired metric table gives exact values but requires a manual scan to find newly feasible points. A step function of best score would answer the cap question but conceal dominated configurations. |
| Reference transfer | [02](../README.md#inspected-references) keeps predictor comparisons aligned. The shared latency axis here serves that purpose. The numeric frontier and cap come from the brief alone. |
| Compression | Kept all six points and keyed only two special states. No connecting line suggests attainable intermediate models. |
| Text and formula | The unit is on the axis and the denominator on the score label. ArialMT in both vector exports. The revised label gives D's exact score. |
| Placement | At 252 × 168 pt, the first key relied on the word “ring”. A matching ring now remains distinct from both crosses in the 336 px gray and SVG views. The pale feasible region is secondary to the dashed cap. |
| Preference | One local condition label serves the comparison. The familiar colors carry a new meaning here. No owner rating for this application. |

**Future use.** Carry the inclusive threshold and discrete-option warning to similar constrained comparisons. The D label offset belongs only to this proof. Recheck dominance with uncertainty before using measured runtimes.
