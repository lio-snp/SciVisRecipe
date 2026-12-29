# Choosing a body figure

A methods overview should expose an operation or dependency. A result should make a specific comparison possible. A failure case can require the time order and context a summary discards. Start with [how three papers divide this work](paper-roles.md). Read the pages and captions. Identify the main table, the closest existing graphic and the cost of changing its encoding. The sample is too small for a frequency claim.

## From prose to a decision

Start with the manuscript paragraph. State what a reader should be able to point to or quote. For instance, “the narrowest interval wins” calls for a lookup. “How much narrower as the target increases, and where does that reverse?” needs a sequence of quantitative effects. The same inputs can support both questions. Inspect the [synthetic inventory](../evals/comparisons/paper.json) and its [decision trace](../evals/comparisons/decisions.md).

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

[Encoding contracts](../knowledge/comparisons.json) refine an eligible L4 composition. Each assessment records direct readings, losses, missing inputs, legend consultations, calculations, placement and a proposed gain. Legend counts estimate distinct keys to consult, not measured reader behavior. Inspect each named `plan` for the graphic, axes, facets, reference, support, annotations, table duties and later review checks. Open `visual_guidance` for related devices and proposed L5 adaptations. These are design neighbors only.

| Question | Starting comparison and alternative |
| --- | --- |
| fixed | Compare methods in aligned rows. Keep native units in separate panels. For exact values, prefer the table. |
| ordered | Start with familiar native traces. Anchor relative effects to a table of paired operands or use a direct ratio or difference scale when the reader needs the effect path. Preserve changes of comparator. A single target can answer a separate snapshot question. |
| paired | Bind each change to the same subject or evaluation unit. Inspect individual reversals against parity. |
| contribution | Keep levels and signed step savings on the same initial base when the reader needs the process. Compare a separate savings view for a lookup task. Preserve the intervention order. A joint operation occupies one step. |
| uncertainty | For repeated trials, compare estimates with declared spread. For predictive intervals, inspect the outcomes and endpoints at matching times. Keep exact statistics available. |
| eligibility | Locate failures, holes or eligible winners. A status or winner grid can do this without encoding effect size. |
| local | A time window needs an observed event clock and aligned trajectories. A local ratio reversal needs the original condition axis and common support. |
| distribution | Compare empirical cumulative fractions at a native threshold. Require samples and group sizes. Means and SD alone cannot identify tail shape. |
| exact | Tabulate named operands, statuses, units and reported precision. Skip drawing. |

### When feedback changes the choice

First apply ordinary evidence and component gates. Then reject any encoding missing a required reading, even the only candidate. A matching `decision: reselect` independently vetoes the named encodings under the specified duty and question. `exclude` suppresses that feedback record within its exception. Preference and implementation notes become review checks. A score cannot restore a rejected mark. A legacy brief without a reading plan retains a sufficient incumbent or a named question-specific recommendation where available. New reading plans return explicit alternatives. Neither the candidate list nor the order of the catalog records a visual decision. If none remain, `expand` returns a deferral. Obtain missing evidence or register and test a new composition before drawing.

In the synthetic trace, the primary winner grid loses magnitude and trend. The same grid survives for eligible-winner lookup. The precise lookup becomes a table. In the first case the information gate alone also suffices. A separate [counterfactual test](../tests/test_comparison.py) removes and reinstates a scoped veto on an otherwise sufficient view, exercises the last-candidate case and checks its exception. No global matrix restriction follows.

### Evidence to pixels

[The renderer](../scripts/body.py) checks current eligibility again, then uses the requested option. Each plan names the renderer status. A manual handoff needs an authored source, proof and audit. Renderer availability gives no selection credit. Use `comparison.style` with `publication`, `family`, `typography`, `palette`, `marks` and optional paper font through the existing resolver. A measured `comparison.width_pt` overrides the profile width. Retain source, caption, actual embedded faces, physical dimensions and all three exports.

* **absolute-series** takes `facet,x,method,value,d,ok,pair_id` on a complete grid. List two to six methods in `methods` and keep every comparator. Use a matching sample key and dimension per facet and condition. For a root display supply positive native quantities. Use 1 for an unrestricted observation, and 1 or 0 for a measured pass or failure. Never encode missingness as failure. A shared legend fixes method identities. A scale break only uses a large empty interval that no method crosses. Check axis continuity and compare distances within a facet.
* **stage-levels** takes the signed-steps input below with a fixed initial reference. For a process task ask for primary `levels,terminal,order` and local `sign,denominator,contribution`. Choose a short `initial_label`. The staircase or connected states show 100 Vj / V0. The saving at j is 100 (Vprev − Vj) / V0. It may be negative. Check joins and the telescoping total before rounding. A dark last state preserves the terminal comparison. Keep joint operations together and avoid attribution outside the observed order.

* **ratio-series** needs `facet,x,ref,value,numerator,denominator,focal_ok,ref_ok`. Provide each integer setting on a shared grid, binary pass flags, native operands and their positive quotient. Leave an undefined quotient blank. A missing measurement needs explicit treatment before using this two-state adapter. Changing references use a log axis, distinct markers, switches and gaps. Fixed comparisons can show descriptive values in dots. Use `annotations` for shared targets and `landmarks` for local callouts on a changing sweep. Check exact passing runs. New drawings omit header summaries. Exact support and anchor values remain in `resolved.json` under `used.support`. For changing references label ratios in place only on an explicit `anchor_ratio` request or at specified `landmarks`. The default for `show_ranges` is off. A reading plan also turns off `guides` by default. Restore only when the joined tracks need a second cue. Use two local labels for an important reversal.
* **signed-steps** needs `facet,step,before,after` in consecutive order and a matching `operations` list. Each contribution is 100 times the decrease divided by the first level. The unrounded sum must telescope. Use matched, nonnegative levels, a positive base and a lower-is-better metric.
* **interval-rows** needs `facet,method,mean,sd`, complete methods, a common numeric reference value and reported SD across at least two trials. Check the [published-data transfer](../research/coverage-spread/README.md) for a case where a whisker fits inside the point.

## Apply a lesson to a new comparison

Use [agent discovery](selection.md) to compare alternative explanations and open prior images with `--inspect`. `find.py --task` uses structured evidence and requested readings. The analyst translates the paragraph into the brief. A match in prose cannot supply a clock, a trial count or an observation. A brief without a structured comparison can receive advice without selecting a renderer.

The [transit example](../research/transit-forecast/README.md) asks two questions on one CSV. Both require `time_index`, `clock_alignment`, `ordered_states`, `shared_frame`, `paired_ids`, `sample_ids`, `metric_values`, `metric_units`, `values` and `interval_method`. Supply `variable=time`, a real pairing, a native absolute measure, no reference or eligibility filter and `uncertainty="prediction intervals"`. Include the identity key and one focal system. The adapter supports two to four systems. A predictive interval describes possible observations. An SD over trials asks a different question.

* To see which points escape, ask for `tracking` and `misses` directly. The neighboring `caption.txt` maps each panel to its method, covered count and mean width in reading order. Keep it with the artwork. For an independently distributed graphic that needs these labels on the plot, explicitly set `comparison.reading.panel_header` to `true`. Compare side by side for compact reading and vertically aligned for following timestamps. At single-column width only the stacked proposal is eligible.
* To relate local loss to cost, ask for `rolling_coverage` and `rolling_width`. Supply `window` in samples and `target` as a fraction. Use at least two complete windows. Match the inclusive last observation on both axes. A window minimum and the rate for a prespecified event can differ.
* Use `facet,x,pair_id,method,observed,lower,upper,unit,horizon`. Each method must have exactly one row per timestamp on the same regular grid, the same measured value and ID, one facet, one lead and one unit. Declare `cadence` and `horizon` to check them against the study. Without these the adapter checks internal consistency only. It cannot detect shared missing endpoints or certify a nominal level. Separate unmatched leads and irregular sampling for a different design.

### Distinguish support from evaluation

If a reader asks where the range widens relative to earlier samples, inspect [support-distance](../learning/cases/support-distance/README.md) and [the warm-up example](../learning/cases/support-distance/probe/README.md). Require actual paired coordinates before showing earlier measurements. Supply `samples` in the input inventory, set `comparison.reading.observed_support` to true and include a shared `comparison.landmarks` object. It gives the role (`training` or `calibration`), source, facet, response unit and a list of `samples` with unique IDs, times `x` and values `value` in the same coordinates as the plotted run. Only the evaluation CSV contributes to coverage. Crosses need enough room to remain distinct from open circles. A recorded event, the time of a missed measurement and the edge of the sampled region support different inferences.

### Compare a response through a known event

Use the [chamber example](../research/event-tail/README.md) when two predictions track the same observations during a separately logged event. Declare a local time ablation with native absolute values, target direction, two named methods and a sample pairing. Supply no comparator model, filter, uncertainty or extra anchors. Put `tracking`, `event_timing` and `recovery` in `reading.primary`. Include the time index, clock alignment, ordered states, shared frame, paired IDs, sample IDs, matched conditions, metric values, metric units and values as in the brief.

Supply one complete regular schedule in `settings` and an `event` with numerical `onset`, exclusive `stop`, time `unit`, a named `source` and `independent: true`. Both boundaries must be sampled, with context before onset and after stop. The source must establish the clock independently of the response. The software checks the declaration and the join. It cannot verify the source's provenance.

Use `facet,x,time_unit,pair_id,method,observed,value,unit`. Include one finite prediction per method per scheduled time, repeating the same observation and unique sample ID for both methods. Compare the overlay against the synchronized rows. A separate timing line spans the same x range, with only the active part emphasized. Check the caption for endpoint inclusion. Inspect late reversals before summarizing a run. With unknown timing, missing samples, unequal leads or irregular grids, obtain better evidence or author a different comparison. The general event window remains a manual handoff.

### Compare methods at tested settings

Ask `python3 scripts/find.py --query "How do two models compare across budgets?"`. A [source study](../learning/cases/operating-points/README.md) separates a fixed pair on a short sweep from the best eligible member of a pool. Decide whether a vertical gap or its exact magnitude belongs in the main reading. Do not discard a table's unplotted exception.

For a [worked example](../research/sensor-budget/README.md), declare `question=ordered`, the two named `methods`, an absolute native metric, a real `pairing`, no filter, reference, uncertainty or anchors, and `comparison.settings` as a mapping from facet names to increasing numerical settings. Supply `paired_ids`, `matched_conditions` and `ordered_states` alongside the metric evidence. This adapter handles three to nine settings per facet. It allows different grids across populations and requires both methods at every scheduled point within each. Use the existing absolute-series CSV. The renderer checks keys and values, not the provenance of a claimed pair.

The new proposal marks every observation. Request `sampled` in `reading.primary` only if that reading is essential. Otherwise compare the available alternatives first. Within-population scales can exaggerate between-population differences. Take the caption with the plot or explicitly request `reading.panel_header` for a standalone graphic. If labels collide, adjust placement or use another proposal. Avoid this treatment for aggregates, sparse eligibility, changing comparators or unknown settings. The pre-existing ratio and table options retain their own evidence requirements.

### Compare reserved and fitting errors through a run

When the question is whether both errors fall together, follow the [sediment inversion](../research/paired-error/README.md). Supply an ordered comparison with `variable=iteration`, two conditions, distinct colors, native absolute errors, lower direction and no comparator, uncertainty, anchors or filter. Include `held_out` and `fitting` in `reading.primary` and use those same two keys in `settings`. Both must give the identical increasing schedule of at least three positive checkpoints. Include the ordinary paired and matched inputs above plus `sample_ids`.

Append `unit,sample_id` to the absolute-series CSV. Use one stable sample group ID per role and a shared `pair_id` for the four records at each checkpoint. The state key changes at every checkpoint. Use `d=1`, `ok=1` and native nonnegative errors. The adapter checks identifiers and schedule completeness. Verify actual sample membership and exclusion from fitting upstream.

Compare the two error rows on linear and logarithmic iteration axes with the two condition rows. A logarithmic axis preserves early changes over a large range but compresses late intervals. Inspect the condition with no reversal too. Avoid extrapolating between saved states or deriving stopping rules from reserved measurements.

### Compare each series with its own reference setting

Does the factory setting give each instrument its smallest measured error? Read [the pressure sweep](../research/probe-pressure/README.md) and [the source comparison](../learning/cases/matched-peak/README.md#reading). Use the paired native schedule above. Include `reference_ids` in the input inventory, set `comparison.reading.own_best` to true and supply `comparison.reference_settings` with a named `source`, `predeclared: true` and a `values` mapping from every method ID to its own numeric setting. Keep `reference.kind` at `none` because these positions are not denominators. Each setting must appear on every schedule. Verify the independent source yourself.

For `direction=lower` or `higher`, compare the recorded minimum or maximum within each method and population. Use one compact mark per observation. An open circle identifies the predeclared setting, a solid diamond identifies a best tested setting, and an open diamond represents both roles together. Include the Both key only when those roles coincide. Retain every tie on the same trace and repeat the response unit in the caption. A boundary observation supports no claim about the untested region. Missing declarations defer selection and missing scheduled observations block rendering. Separate methods if a role would mask another curve. For a best member chosen afresh at each setting, recover the pool instead.

### Separate pointwise selection from commitment

Ask whether a single configuration can match the best at each budget. Inspect the [three nested comparisons](../learning/cases/selection-scope/README.md). The [courier example](../research/delivery-window/README.md) has two meaningful levels of choice. A deployment claim also needs evidence about the selection data and when the choice was locked. A test-set envelope alone cannot establish that claim.

```sh
p=research/delivery-window
out=$(mktemp -d)
python3 scripts/find.py --query "Can a fixed model match the best at each budget?" --json
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --preview-all --out "$out/previews"
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --decision "$p/decision.json" --out "$out/full"
```

Use an ordered, paired comparison of native absolute values with a higher or lower direction. Include `pointwise_best` and `fixed_runs` in the primary reading. Assign `winner_ids` and any `exact` lookup to the table and supply its locator. Declare one complete schedule in `settings`, two family IDs in `methods`, lists of members in `configurations` and a member per family in `fixed` before reading off the values. This layout covers three to ten settings and one to three members per family with at least one alternative overall. Use the existing metric, ordered, matched and paired inputs plus `reference_ids` for the pool and `eligibility_flags` for a filter. Keep `reference.kind` at `none` because neither family is a denominator.

Supply `facet,x,pair_id,method,config,value,d,ok` for every scheduled member, even a disqualified one. Use the same cohort ID within a setting and the same positive dimension throughout. Verify units and the upstream pass flags from the evidence. The renderer checks flag format and schedule completeness. It cannot infer the qualification rule from prose. A failing row still needs a recorded finite value. If a cell was never observed, defer the comparison. The table records all tied IDs, failed members, pool counts and unrounded eligible values. A family with no eligible fixed point anywhere calls for a feasibility table first.

Compare families within each rule or rules within each family. Keep the panel order and eligibility definition in the caption. If removing the caption creates ambiguity in a standalone graphic, set `reading.panel_header` to `true`. A sweep of already fixed methods without member-level choices belongs to the preceding example.

### Compare an outcome and a jointly qualified outcome

Does the method with the most successes also achieve the most successes that pass a separate audit? Follow the [inspection example](../research/nested-rates/README.md). For a fixed comparison of two to four methods use a categorical or fixed variable, absolute percentages in native units, a common pairing and no comparator, filter or uncertainty. Require `inclusive_rate` and `joint_rate` in `reading.primary`. Place `denominator` locally. For exact counts request `exact` in the table with a locator.

Declare `matched_conditions`, `paired_ids`, `sample_ids`, `group_counts`, `denominators`, `metric_values` and `metric_units`. Define the two events in `outcomes.inclusive` and `outcomes.qualified`. Give each named population a distinct `id` and positive `total` in `populations`. Use the [CSV](../research/nested-rates/data.csv) columns `facet,method,sample_id,total,qualified,inclusive,joint`. Supply all four counts for every method and population. The second qualification must be recorded for everyone and stay fixed across methods.

Inspect the separate, overlaid and partitioned lengths at the same size using `--preview-all`. Each percentage uses the full population. If qualification is measured only among accepted units, or a different denominator is needed, defer this view. Reported intervals need a separate adapter that preserves their definition. The [comparison contract](../knowledge/comparisons.json) supplies a standalone precedent. It carries no score bonus and leaves the choice to a reviewed decision.

### How to connect the next source

1. Preserve the inspected source in [paper roles](../knowledge/paper_roles.json) and point the relationship route to the local observation and original reconstruction. Record the visible reading, interpretation and limits. Keep restricted artwork out of the repository.
2. Reuse an existing view when possible. Pin a lesson version in [lineage](../knowledge/lineage.json) and add its `hold`, `vary`, `location`, `omit`, `condition`, `check`, `drawing` and component links to `relationships.json`. Reference it from the appropriate [comparison](../knowledge/comparisons.json) or its scoped variant. Use `requires` and `shows` for eligibility. Enforce scientific preconditions in the selector and observation checks in the adapter. Add another observation to an existing version's history or a scoped review check when the drawing rule has not changed.
3. Pass the selected rule through `plan.lesson`. Use the resolved drawing parameters in the renderer. Record actual placement, roles, source, identities and checks in `resolved.json`. Keep the claim outside the graphic when local labels suffice. If the mechanism has no adapter yet, preserve the manual handoff and record it as pending.
4. Run `--preview-all` on a new task with no source, mark or recipe ID. Confirm at least one changed visible decision and a counterexample. Check the source data and compare physical proofs before `--decision`. Link the reviewed folder via `example`. The validator checks the bound version and artifact digests. [Regression tests](../tests/test_visual_lessons.py) also perturb a drawing parameter and check that the pixels change and a stale review fails. Report blocked uses as well as matches. Preserve the old recipe, explicit exclusions and owner status.

## Allocate evidence before previewing

Use the [optimization brief](../research/optimization-path/brief.json) as a working input. Separate the following decisions.

1. Keep `measure` as the scientific comparison. Record units, pairing, denominator, acceptable evidence, missingness and uncertainty. Native observations establish effects even when the display is transformed. Inspect the source tests behind the input flags. A plotting adapter checks consistency but cannot certify those tests.
2. Add `comparison.reading`. The sentence `first` describes the initial impression. Put direct obligations in `primary`, nearby readings in `local`, and exact lookups in `table` with a `locator`. Write the neighboring `caption` and the source audit in `verify`. Neither prose field discharges a direct reading. The existing `must` and question requirements remain in force across the allowed channels.
3. Inspect each proposal's `allocation`, including its compressed material, join and first reading. A request for relative magnitude can preserve named trajectories. Asking for `ratio` in primary requires a ratio display. For a printed ratio at measured points request `anchor_ratio` and supply `annotations` and qualified pairs. A table alone cannot supply either primary requirement.
4. For a multi-method effect table, declare `measure` as `ratio`, require `ratio,exact,reference` in table and supply measured anchors. A fixed reference must be present. A changing reference requires its explicit `pool`. At the anchors the same rows supply unrounded operands, direction-specific best passing member, ties, identity, failed methods, unit and paired sample key. Unsupported ratios stay blank. Test the join in both directions. A table at one target does not establish every intermediate effect.
5. With qualification, compare sparse marker fill against aligned method rows. Ask for `full_support` locally when every sampled status matters. If only the anchor matters, `anchor_status` costs less, but occlusion can overturn the compact choice. Without qualification the alternatives use shared axes or separate method rows. Ask for `crossings` directly when separate scales would break the reading.

The optional portfolio `sequence` lists claim or inspected asset IDs in paper order. Record `insight`, `joins` and `boundary` for each, including a table or authored diagnosis. IDs and exact repeated statements are checked. Read across the rows for paraphrased repetitions, unexplained method changes, different denominators and the most important counterexample. No fixed sequence of figure numbers is implied.

## Inspect and bind an actual decision

```sh
p=research/optimization-path
python3 scripts/find.py --task "$p/brief.json"
python3 scripts/body.py "$p/brief.json" "$p/data.csv" --preview absolute-series.overlay --out proofs/overlay
python3 scripts/body.py "$p/brief.json" "$p/data.csv" --preview absolute-series.aligned --out proofs/aligned
python3 scripts/body.py "$p/brief.json" "$p/data.csv" --decision "$p/decision.json" --out proofs/selected
```

The last command rechecks the [recorded comparison](../research/optimization-path/decision.json) and the archived previews next to that file. For a new decision, write a record next to the new previews. Use relative paths and copy each PNG digest and the digest of the corresponding `proof.json` into the review. Record concrete observations and why the chosen relation matters. Compare a second viable automatic option when available. A changed input, changed selected output or subsequent veto requires fresh review. Fonts and versions can change export bytes across machines. Keep the previous files, inspect new proofs and use a new output directory. A hash proves file identity only.

Run [placement review](review.md) in two phases after source checks. First show a fresh reader only the anonymous proofs and necessary captions. Ask what stands out, what changes, what can be tracked and where the reading breaks. Then show original and reference versions and invite disagreement. Record that answer before disclosing a numerical task. Next ask for a specific comparison, verify operands, conditions, missing and failed cases, uncertainty and an exception against the source. Record the reader's exposure, the role of the table and local fixes separately from transferable conditions. Automated readers provide neither timed human results nor author acceptance.

See the [source comparison](../learning/cases/event-tail/review.md) for the cost of a single clock. The [reviewed chamber example](../research/event-tail/README.md#reviewed-export) binds the clock, late exception and actual stroke widths through `event-tail@1`. For a small within-event error, inspect a signed detail at a stated scale before settling on an overlay.
