# Choosing a body figure

A methods overview should expose an operation or dependency. A result should make a specific comparison possible. A failure case can require the time order and context a summary discards. Start with [how three papers divide this work](paper-roles.md). Read the pages and captions. Identify the main table, the closest existing graphic and the cost of changing its encoding. The sample is too small for a frequency claim.

## From prose to a decision

Ask the author what a reader should be able to point to or quote. For instance, “the narrowest interval wins” calls for a lookup. “How much narrower as the target increases, and where does that reverse?” needs a sequence of quantitative effects. The same inputs can support both questions. Inspect the [synthetic inventory](../evals/comparisons/paper.json) and its [decision trace](../evals/comparisons/decisions.md).

```sh
python3 scripts/find.py --layer papers --query "target sweep" --json
python3 scripts/portfolio.py evals/comparisons/paper.json
python3 scripts/find.py --task research/coverage-spread/brief.json --json
python3 scripts/find.py --layer L5 --query coverage-spread
python3 scripts/body.py research/coverage-spread/brief.json research/coverage-spread/data.csv --out proofs/spread
```

The analyst reads the claim, prior and gap and translates them into the optional `comparison` object of a [brief](../research/coverage-spread/brief.json) or portfolio claim. A legacy metric task still suggests layouts. It cannot authorize a choice of marks. The script does no keyword inference. Review the translation with the source open.

| Decision | Inputs and consequence |
| --- | --- |
| Which precedent? | Use `subfield`, `duty`, `question` and `structure`. The returned `references` include matched dimensions and limits. A duty-only ablation match cannot establish that steps add. An overview can use the ordinary mechanism selector. |
| Which comparison? | Name the changed `variable`, plotted `axis`, `facets`, comparison unit and `pairing`. Declare `category` or `fixed` when no ordering exists. Time-local claims need matched clocks and observations. |
| What is measured? | Name the `metric`, `unit`, better `direction`, `measure`, and `transform`. Ratios require denominators and paired IDs. Differences remain in the original units. A root display of volume compresses the ratio to its d-th root. Recover native operands for each dimension before forming effects. Separate incompatible units and disclose different axis scales. |
| Which method? | Provide a focal `method`, a shared `identity` map and a `reference` with kind fixed, changing or none. Reconcile method colors in the portfolio. Use direct names or stable symbols if colors repeat. A changing comparator requires per-condition IDs and a visible key. Mark ties or resolve and document the rule before rendering. |
| When is a number evidence? | Supply the `eligibility` test, `missing` policy, `uncertainty` definition, `repeats` for spread and `precision`. Use `none` explicitly where appropriate. Keep a failed condition distinct from an unavailable measurement. A descriptive ratio outside common support cannot establish a win. |
| What would disqualify a view? | List `must` readings. Optionally identify the inspected `current` encoding. The question and metric add minimum readings even if the list is short. Preserve a sufficient incumbent. Use `existing` with a matching gap and an inspection to keep the actual artifact. |

### What enters the drawing

[Encoding contracts](../knowledge/comparisons.json) refine an eligible L4 composition. Each assessment records direct readings, losses, missing inputs, legend consultations, calculations, placement and a proposed gain. Legend counts estimate distinct keys to consult, not measured reader behavior. Inspect `candidates[0].plan` for the graphic, axes, facets, reference, support, annotations, table duties and later review checks. Open `visual_guidance` for related devices and proposed L5 adaptations. These are design neighbors only.

| Question | Starting comparison and alternative |
| --- | --- |
| fixed | Compare methods in aligned rows. Keep native units in separate panels. For exact values, prefer the table. |
| ordered | Start with familiar native traces. Relative advantage needs paired ratios around one or signed differences around zero. Preserve changes of comparator. A single target can answer a separate snapshot question. |
| paired | Bind each change to the same subject or evaluation unit. Inspect individual reversals against parity. |
| contribution | Contrast absolute stage levels with signed savings divided by one starting value. Preserve the intervention order. A joint operation occupies one step. |
| uncertainty | Show an estimate and declared spread per row against the target. Keep exact statistics in the table. |
| eligibility | Locate failures, holes or eligible winners. A status or winner grid can do this without encoding effect size. |
| local | A time window needs an observed event clock and aligned trajectories. A local ratio reversal needs the original condition axis and common support. |
| distribution | Compare empirical cumulative fractions at a native threshold. Require samples and group sizes. Means and SD alone cannot identify tail shape. |
| exact | Tabulate named operands, statuses, units and reported precision. Skip drawing. |

### When feedback changes the choice

First apply ordinary evidence and component gates. Then reject any encoding missing a required reading, even the only candidate. A matching `decision: reselect` independently vetoes the named encodings under the specified duty and question. `exclude` suppresses that feedback record within its exception. Preference and implementation notes become review checks. A score cannot restore a rejected mark. Retain an adequate incumbent, otherwise take the first sufficient option in catalog order as a starting point. Inspect alternatives manually. The order carries no empirical quality rating. If none remain, `expand` returns a deferral. Obtain missing evidence or register and test a new composition before drawing.

In the synthetic trace, the primary winner grid loses magnitude and trend. The same grid survives for eligible-winner lookup. The precise lookup becomes a table. In the first case the information gate alone also suffices. A separate [counterfactual test](../tests/test_comparison.py) removes and reinstates a scoped veto on an otherwise sufficient view, exercises the last-candidate case and checks its exception. No global matrix restriction follows.

### Evidence to pixels

[The renderer](../scripts/body.py) calls selection again and dispatches only the selected mark. Other plans require an authored drawing. It uses the existing double-column type system, accepts a measured `width_pt` override and saves resolved fonts, physical dimensions, input digest, selection, PDF, SVG outlines and PNG. Keep the source CSV, code, task and caption together.

* **ratio-series** needs `facet,x,ref,value,numerator,denominator,focal_ok,ref_ok`. Provide each integer setting on a shared grid, binary pass flags, native operands and their positive quotient. Leave an undefined quotient blank. A missing measurement needs explicit treatment before using this two-state adapter. Changing references use a log axis, distinct markers, switches and gaps. Fixed comparisons can show descriptive values in dots. Use `annotations` for shared targets and `landmarks` for local callouts on a changing sweep. Check the exact passing runs and annotate both sides of the important reversal when strips alone require counting.
* **signed-steps** needs `facet,step,before,after` in consecutive order and a matching `operations` list. Each contribution is 100 times the decrease divided by the first level. The unrounded sum must telescope. Use matched, nonnegative levels, a positive base and a lower-is-better metric.
* **interval-rows** needs `facet,method,mean,sd`, complete methods, a common numeric reference value and reported SD across at least two trials. Check the [published-data transfer](../research/coverage-spread/README.md) for a case where a whisker fits inside the point.

Run the [placement review](review.md) after every material change. Ask a fresh reader to recover a change, a non-comparable case and the uncertainty definition from the figure and caption alone. Keep numerical audit, reader responses, local edits and owner approval separate.
