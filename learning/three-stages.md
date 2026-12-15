# Does prior work change the first drawing?

Keep three answers separate. A shows what a designer can do from the problem alone. B shows what a second designer can do after looking at earlier work. C uses the paper to diagnose what both missed and to reconstruct the author's solution. A better C demonstrates the ability to follow the reference. Compare A with B to study the value of the library **before** disclosure.

## Prepare once

A coordinator may read the paper, see the figure and check the scientific brief. Before studying the day's targets, pin the last library commit. Put the scientific problem, reader's task, paper position, physical size, common data or generator with seed, and data status into a clean brief. Remove the paper identity, design instructions, figure and table captions, prior designs, filenames, links, conclusions about visual quality and hints in the surrounding prose. Keep the scientific question intact.

Run from the learning checkout. Pick a new, private output directory outside Git. Only the coordinator uses these commands. This example replays an **exposed** question and cannot count toward a checkpoint.

```sh
run=$(mktemp -d)/study
python3 scripts/rehearse.py prepare "$run" \
  --brief learning/cases/cycle-fold/blind/problem.md \
  --at a5ce3f3 --exclude TimesNet --exclude cycle-fold
```

For a new study replace the brief, exclusions and pre-study commit. Optional `--data` takes a neutral JSON or CSV file. Repeat `--exclude` for paper families, figure IDs, case names, alternate spellings, near duplicates and derivatives. Use `--old <ancestor>` at a checkpoint to add a separate B-old designer. Choose the ancestor before inspecting results. Keep the coordinator and search procedure fixed across both B arms. This comparison varies exported knowledge, not historical software behavior.

Review `manifest.json` against the exposure ledger and inspect the actual packets. The exporter resolves Git revisions, reads tracked data without running old code, groups sources by paper and removes named families from the image pool. It copies first-party examples, their relevant operations and limits, and published scoped preferences. It does not send the entire atlas, private notes or original pages to designers. Check aliases, image content, feedback scope and conceptual near copies by eye. Rebuild in a fresh directory if necessary. An absent family can be expected in a prior snapshot. Check for mistakes before assuming it was absent.

**Isolation depends on the operator.** Use distinct fresh contexts without inherited conversation for A, B, B-old and the independent reader. Give each designer access only to their own packet. No browsing or access to the checkout, previous drafts, sibling directories or answer key. Never suggest a layout or a particular prior example in a design prompt. Hashes detect accidental changes. They cannot prevent access, erase model familiarity or prove anyone looked at an image. Record exposure and invalidate the blind comparison if compromised.

## A and B before disclosure

Match model, data, budget, tools and size. A and B initially receive exactly the same files. The coordinator holds the filtered examples in a private sibling directory. Neither designer sees the other design. Use the same B context across these steps. For a checkpoint repeat each B command independently with `B-old`.

1. **Infer the reader's task first.** Before seeing the catalog, B writes `intent.json` with five free-text fields. Use `reader_task` for what the reader must be able to infer, `invariant` for what must stay identifiable, `change` for the operation or comparison, `false_reading` for the tempting mistake, and `evidence` for what the data can establish. Avoid a recipe name or proposed layout.
2. The coordinator runs `python3 scripts/rehearse.py intent "$run" B`. This locks the intent and releases `questions.json`, a list of reader problems with anonymous IDs. There is no keyword gate, match badge or popularity order. Older revisions can have less abstract descriptions. Compare the inferential work across fields. Consider a rival organizing idea or a near miss with a different scientific premise.
3. B writes `request-1.json` mapping chosen IDs to a proposed correspondence and a test that could rule it out. The coordinator runs `python3 scripts/rehearse.py inspect "$run" B`. Only requested PNGs and their associated records are released, together with scoped preferences. Review the actual images. Widen the search with `request-2.json` and another `inspect` if necessary. Do not repeat an ID. A genuinely empty pool allows an empty request. Never force adoption.

```json
{
  "E01": {
    "correspondence": "Which source relation could explain the problem in this paper?",
    "test": "What would make its transfer scientifically misleading?"
  }
}
```

For each serious candidate, follow the reader's eye from the first object through the visible operation to its consequence. Identify what would disappear if you kept only the labels or matches. Test a composition that preserves that viewing sequence against a simpler lookup. If the scene requires invented evidence or obscures the claim, reject it. A useful detail alone need not control the composition.

Before drawing, B returns `plan.json`. The following is a schema example, never a suggested answer. Use actual image keys. Use `null` when no scoped preference applies. Explain a missing or empty library in the plan.

```json
{
  "first_read": "Which objects should readers follow first, and why?",
  "alternative": "Which other organization is plausible and what would it cost?",
  "tradeoff": "Which reading wins the space and which becomes harder?",
  "preference": null,
  "preference_reason": "Explain the relevant scope or the reason to abstain.",
  "consulted": {
    "E01": {
      "decision": "reject",
      "scope": "composition",
      "observation": "Describe a detail actually visible in this prior image.",
      "principle": "What task does that arrangement solve?",
      "where": "Name the planned location or where copying would mislead.",
      "limit": "Name a scientific condition or an alternative to check.",
      "without": "What would disappear or improve without this visual move?"
    }
  }
}
```

Run `python3 scripts/rehearse.py plan "$run" B` before resuming the same B designer. Each decision is `use` or `reject`. Account for every requested image in `consulted`. The receipt distinguishes `composition` from `detail`. No prior figure guarantees a better choice. Repeat for B-old if present.

Each designer saves `choice.md` with the need for a figure, alternative, tradeoff, external caption, limitations and possible recognition, plus an editable source and `figure.png`. Keep a justified table or prose recommendation if the figure adds nothing. Render the proposed placement for comparison or leave the visual exercise incomplete. Freeze each arm independently. Never repair the initial designs in place.

```sh
python3 scripts/rehearse.py freeze "$run" A
python3 scripts/rehearse.py freeze "$run" B
# Also freeze B-old when prepared.
python3 scripts/rehearse.py reveal "$run" --original "$local_page" --locator "$paper_version_figure_page"
```

## C and independent review

Only after every freeze, disclose the original to the reconstruction designer. Inspect the artwork and its page, reproduce the viewing order with editable sources and the same data, then inspect the export at paper size. Preserve drafts and explain differences. Keep the original outside Git. The reveal receipt records the file hash and locator.

Give a fresh reader randomized anonymous proofs including the paper, A, B, C and B-old when present. Lock their spontaneous first read before providing the caption, source or numerical checks. Compare the planned moves to visible regions. Identify the choices A also made unaided, B's gains or regressions, and what C still needed to learn. Never require B to win. A single pair cannot separate library effects from designer variability.

If the drafts converge, report the convergence. If the chosen analogy promised a spatial operation that disappeared from B, preserve both freezes and consider an explicitly labeled diagnostic variant. Do not count that extra pass in the A/B comparison.

Keep the paper and C side by side on the main local PDF page. Add an equally scaled A/B comparison with the consulted examples, any misses and their actual effects. Keep legends and page captions distinct from in-figure text.

Save C's editable source, `figure.png`, `choice.md` and `review.json`. Provide nonempty text or evidence paths for `exposure`, `first_read`, `scientific_check`, `A`, `B`, optional `B-old`, `gap_to_original`, `writeback`, `new_task_probe` and `limits`. Record missing evidence explicitly. Run `python3 scripts/rehearse.py close "$run"`. The receipt verifies files only. It never counts a case, grants acceptance or validates learning.

Record a scoped correction or failure in the existing knowledge and run ledgers. Probe with a different unnamed brief through [selection](../docs/selection.md) and an actual export. Log the free-text intent, cases requested and refused, the visible change and a condition where reuse fails. Legacy keyword replays belong only in separate diagnostics. Mark exposed questions. A rehearsal or a missing independent probe earns no checkpoint credit.

## What the earlier keyword-first replay caught

The [72-sample problem](cases/cycle-fold/blind/problem.md) returned no direct hit at `a5ce3f3`. The B designer viewed four of ten available images before drawing. It borrowed a shared anchor from [the sample study](../scenes/rim/photo/figure.png) and aligned observations from [two SPCI studies](cases/width-at-target/spci/README.md). It rejected an [idealized boundary](../scenes/rim/ideal/figure.png) because equal phase need not mean equal values.

Both independent designers aligned three rows under the same trace. Do not credit that choice to retrieval alone. B additionally marked the phase matches on the waveform and named samples missed by a single lag. One reader found the extra comparison useful and the last ticks crowded. The reader recognized the paper. Neither unaided nor history-informed drawing showed how two walks on a line become two directions on a plane.

For an index lookup, try the common clock. For a change of representation, trace one point and both directions into the new coordinates. This distinction agrees with the existing [cycle-fold reading](cases/cycle-fold/review.md). C re-rendered the archived reconstruction. This rehearsal changes neither the case count nor the pending checkpoint.

## What the agent-led replay caught

Two fresh designers received the same 48 synthetic readings and a 420 × 176 pt opening. B used the historical catalog at `e081eb3` through the new staged procedure. Before seeing any cases, B distinguished the previous transmission (19) from the previous transmission by the sender of reading 20 (14 or 12 with six or eight units). The whole question yielded no legacy match.

B requested [two neighborhoods](cases/cycle-fold/review.md) for the arrangement, a [shared trace](cases/width-at-target/spci/README.md) for continuity and an error-plane example as a counterexample. Changing amplitudes cannot change a sender's identity. B therefore dropped the metric boundary. Both designers independently chose a waveform and two scan maps. A kept every scan. B highlighted two short paths through three scans. The shared layout cannot be attributed to retrieval.

An extra designer later traced the same sample through staggered copies of the waveform into strips, one per scan. That exercise shows the regrouping more explicitly and makes individual indices harder to read. When a paper motivates a transformation, compare a view of the operation itself with a view of the resulting coordinates. For exact predecessor lookup prefer legible indices. Verify sender IDs after dropped readings or a change of wiring.

This exposed synthetic exercise has no target paper, C, independent reader verdict or checkpoint credit. The extra design was commissioned after both freezes and cannot replace B.
