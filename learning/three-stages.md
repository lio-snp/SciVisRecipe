# Does prior work change the first drawing?

Apply [current reuse limits](../docs/reuse.md) to each snapshot. Freeze the pre-study revision. An older pool may lose changed or unreviewed examples. Record missing analogies and the exact exposure. A smaller pool changes what a comparison can establish.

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

For each new competition `prepare` resolves [the first drawing](../docs/first-draw.md) once. Compare the hashes of `appearance.json` and `paper.py` in every arm. A has no case history. B-old varies the library alone. Each designer must read the packet and call `paper.apply()` before constructing Matplotlib artists, or bind those values in the chosen tool. Keep the pre-search folder clean with `python3 -B`. Record the first render, any repair and the actual PDF faces. Changing the common files invalidates the run. Do not count a shared face, stroke or color as a finding from past cases.

Review `manifest.json` against the exposure ledger and inspect the actual packets. The exporter resolves Git revisions, reads tracked data without running old code, groups sources by paper and removes named families from the image pool. It copies first-party examples, their relevant operations and limits, and published scoped preferences. It does not send the entire atlas, private notes or original pages to designers. Check aliases, image content, feedback scope and conceptual near copies by eye. Rebuild in a fresh directory if necessary. An absent family can be expected in a prior snapshot. Check for mistakes before assuming it was absent.

**Isolation depends on the operator.** Use distinct fresh contexts without inherited conversation for A, B, B-old and the independent reader. Give each designer access only to their own packet. No browsing or access to the checkout, previous drafts, sibling directories or answer key. Never suggest a layout or a particular prior example in a design prompt. Hashes detect accidental changes. They cannot prevent access, erase model familiarity or prove anyone looked at an image. Record exposure and invalidate the blind comparison if compromised.

## Measure what the designer learned

For a transfer experiment add `--transfer` to `prepare`. Use this path when asking whether history improved B. A remains a separately designed comparator. There are still three real options in each arm. Only B follows the extra steps below. An optional B-old stays on the earlier protocol.

1. Before B gets an index, render its strongest starting point in `options/one.png` and `options/one.pdf`. Store the source in `initial.py`, the placement critique in `initial-review.md` and the normal intent in `intent.json`. The `intent` command requires and locks the files. Give the designer time to revise the first solution. No rewarding polish withheld from the initial option.
2. Follow the usual `inspect` sequence. Test a claim about every item or time against the full support. Record a concrete counterexample to the tempting shortcut. Open the entire authorized image and any companion `control` image. A narrow crop can hide a relation between panels. A logic-only item supplies a check without an appearance to copy.
3. Before drawing the other options, write `adapt.json` and run `python3 scripts/rehearse.py adapt "$run" B`. Split the historical layout into independent actions. Try a changed organization and a recombination with the useful part of the first draft. Keep the data, units, exactness and reading task fixed. Name a removable change and a predicted visible advantage for each. The keys below are placeholders for inspected IDs.

```json
{
  "check_data": "Check the extent and every observed and estimated instant separately.",
  "preserve": "Keep each path identifiable from release to final check.",
  "counterexample": "A path outside briefly can already be back at inspection.",
  "variants": {
    "two": {
      "sources": ["E01"],
      "change": "Show simultaneous alternatives at each measured time.",
      "prediction": "A co-located comparison should expose the first separation.",
      "undo": "Remove the common time guide and retain the same paths."
    },
    "three": {
      "sources": ["E01", "E02"],
      "change": "Separate the alternatives but mark the same check time on each.",
      "prediction": "The reader can keep following one path across the gap.",
      "undo": "Remove only the shared check marks and their key."
    }
  }
}
```

4. Use empty `sources` and a concrete `no_fit` for an inapplicable transfer. Run the ordinary `compare` and `plan` steps. The source list must match the prediction. In `plan.json`, keep the designer's honest `selected` and specify `challenge` and `challenge_reason`. The challenge is the preferred actual borrowing, even if the designer recommends option one. If no variant uses history, set the challenge to null, record abstention and skip the two borrowing tests. A retained initial option earns no transfer credit.
5. For the nominated borrowing, export `B/omission/without.png` at the identical extent. Include `B/omission/draw.py` and `B/omission/change.md`. Change only the specified movement, grouping, mark or alignment and any key strictly needed by that change. Retain the scientific observations and all unrelated refinements. Declare residual confounding. Freeze A and B as usual.

```sh
python3 scripts/rehearse.py finalists "$run"
python3 scripts/rehearse.py effects "$run"
# Separate readers get only final.reader or effects.reader, respectively.
python3 scripts/rehearse.py readback "$run" final
python3 scripts/rehearse.py readback "$run" effects
```

In this mode the final reader sees **A and the nominated history option**. The effects reader sees **B before discovery, the history option and its matched omission** in shuffled order. If removal reproduces the starting point exactly at placement, that view appears once. Use the [same response format](#ask-another-reader-before-resolving-an-uncertain-choice). The script checks fingerprints and physical extents. It cannot verify a designer's claimed causal link. Compare answers with data, read the omission source, and keep any dissent. If the new drawing already did this before discovery, credit only a further change that can be identified. Treat more drawing time and different designers as alternative explanations.

## A and B before disclosure

Match model, data, budget, tools and size. A and B initially receive exactly the same files. The coordinator holds the filtered examples in a private sibling directory. Neither designer sees the other design. Use the same B context across these steps. For a checkpoint repeat each B command independently with `B-old`.

1. **Set the priority before search.** B writes `intent.json`. Use `reader_task` for what the reader must infer, `invariant` for what stays identifiable, `change` for the operation or comparison, `false_reading` for the tempting mistake and `evidence` for what the data establish. Set `priority` to `explain` when readers must see why something works or `lookup` when recovering a value or identity is the purpose. Use `secondary` to name a useful reading that can yield space. Keep the manuscript's purpose even if the example includes checkable numbers. Avoid naming a layout.
2. The coordinator runs `python3 scripts/rehearse.py intent "$run" B`. This locks the intent and releases `questions.json`, a list of reader problems with anonymous IDs. There is no keyword gate, match badge or popularity order. Older revisions can have less abstract descriptions. Compare the inferential work across fields. Consider a rival organizing idea or a near miss with a different scientific premise.
3. B writes `request-1.json` mapping chosen IDs to a proposed correspondence and a test that could rule it out. The coordinator runs `python3 scripts/rehearse.py inspect "$run" B`. Only requested records and eligible PNGs are released, together with scoped preferences. Review the actual images. Widen the search with `request-2.json` and another `inspect` if necessary. Do not repeat an ID. A genuinely empty pool allows an empty request. Never force adoption.

```json
{
  "E01": {
    "correspondence": "Which source relation could explain the problem in this paper?",
    "test": "What would make its transfer scientifically misleading?"
  }
}
```

### Preserve the first question through selection

When `intent` releases `reading-check.json`, write `primary.json` before the first inspection. Pick a test by hand from the packet or use `other`. Name a specific feature or pair, the checkable answer and a failure that would change the reading. The first inspection locks this file. Earlier libraries retain the original protocol. Keep A isolated.

```json
{"test":"change", "witness":"The two smallest shifts", "answer":"One is zero and one is negative", "failure":"Merged endpoints make both look unchanged"}
```

At comparison, open `checks/placed.png` as a whole. It stacks one, two and three, with a 108 dpi screen simulation in color and grayscale. Check the actual PDF too. A different crop per option cannot answer which alternative preserves a common comparison. Only after testing the same evidence on all three should you use the focus crops to explain the result.

For these packets include `reading` in `plan.json`, keyed by `one`, `two` and `three`. Each row gives `seen`, `cost`, a boolean `visible` and `vs_one` (better, same or worse for the original question). The first row is the baseline and uses same. If choosing a tied alternative, explain its `lower_reading_cost` on the primary question. A better secondary lookup cannot rescue a lost primary reading. Keep the first design when appropriate. If all fail, retain the failed packet and start a separate revision. These are designer reports checked for consistency. They require independent reading.

### Three rendered options

Before rendering, ask what each panel would let the reader see that the existing scene or one sentence cannot. A numeric lookup, an isolated conversion or the same endpoints in a second chart adds no independent reading. Drop that panel. Three alternatives are for distinct visual arguments. If a study cannot support three useful ones, report it as incomplete and keep it out of checkpoint counts.

Before freezing each stage inspect all three placed alternatives against the common author checks, including any options you intend to discard. Compare trace size with the input, remove repeated numeric tiles and progress gauges, and follow one route at a time. For C retain the source image in the private comparison and record any simplification of its marks. Keep the exact source observation separate from the adaptation. A later correction stays outside the frozen comparison.

Include an `unaided` proposal in the locked B intent. Match general author constraints and candidate budgets for A and B. Give neither side any target-specific visual hints. Before the reveal both arms render `options/{one,two,three}.{png,pdf}` on the same canvas at the same resolution. Keep editable code. A develops three independent alternatives. B develops its initial proposal, a substantial precedent-led attempt, and a selective synthesis or departure. They should differ in what is followed, how objects are arranged or which evidence leads. Save first proofs before repair. Do not substitute three colorways. Never use invalid science for variety.

B inspects each requested JSON record and every released PNG. A `logic` record has no PNG and may only contribute a scientific detail. Never obtain its historical image separately. The `history/style.json` file now contains only the current academic settings. The active drawing uses `appearance.json` even in B-old. Log any deliberate exception. Name the obstruction a source solved, when it recurs, when to abandon that form and what can replace it. Check at least one actual sample. Explain how faces, math, weight, spacing, color and density carry a visible reading. The historical images are earlier studies. A faithful reconstruction and a target-paper inspection are distinct evidence.

Before selecting, write `options.json` keyed by `one`, `two`, `three`. Each entry contains `idea`, `cost`, `style`, `sources` (requested IDs), `focus` (unit bounds from top left) and `result` (a unit point on the visual consequence). Use no sources for one. When two cannot use a source, explain `no_fit`. Choose a region that includes the outcome and requires a real tradeoff.

Run `python3 scripts/rehearse.py compare "$run" B`. Open all six files under `checks/`. Ask what the main region shows in isolation and what is lost on removal. The full caption may identify conditions. A view that only exposes the auxiliary mechanism fails. The gate records this judgment and checks containment, format, reported PDF faces and candidate integrity. It cannot verify understanding, typography or authorship. Simple PDF resources are read like the project renderer. Use a readable embedded-font export and inspect the rendered page. Resolve DejaVu Sans substitution in A and both B arms before selection. Only C can document that face for faithful source reconstruction in `font-exception.md`. Source replications remain separate.

### Ask another reader before resolving an uncertain choice

Use the independent check for close alternatives, overlaps, subtle reversals, or a serious disagreement about the first reading. The designer gives a provisional choice **after** viewing the placed sheet and crops, **before** writing the plan. The coordinator can then run the following commands, substituting the actual provisional option.

```sh
python3 scripts/rehearse.py blind "$run" B --pick two
# Give a fresh reader only B.reader and the response format below.
python3 scripts/rehearse.py readback "$run" B
```

The reader sees only the brief and shuffled placed PNGs. Ask for an answer from each view, the cost of obtaining it and a reason to prefer any, all or none. Do not provide the answer, provisional pick, source, design notes, mapping, code or a preferred example. Save just `verdict.json` alongside the views. Its string fields are `exposure` and `reason`. The `preferred` array contains zero or more distinct visible codes. The `readings` object maps every visible code to nonempty `answer` and `cost` strings. Record any recognition.

The designer reads `checks/independent.json`, checks the answers against the inputs and includes `reader_response` in the plan. Explain the deciding misread or agreement and whether the provisional choice changed. The lock preserves the dissent. The coordinator controls isolation. The software checks the files, not the reader's independence. Do not invent a reader if none is available.

After these checks B writes `plan.json`. Explain any missing history and allow rejection of all sources. The following example shows the fields. Match the target bounds to the selected option.

```json
{
  "selected": "two",
  "style_evidence": "What actual spacing, type and color choices survived?",
  "history_delta": "What did history change beyond the pre-search idea?",
  "reverse": {
    "one": {"alone":"Reading", "removed":"Loss", "answers":false, "verdict":"Reason"},
    "two": {"alone":"Reading", "removed":"Loss", "answers":true, "verdict":"Reason"},
    "three": {"alone":"Reading", "removed":"Loss", "answers":true, "verdict":"Cost"}
  },
  "first_read": "Which objects should readers follow first, and why?",
  "alternative": "Which other organization is plausible and what would it cost?",
  "tradeoff": "Which reading wins the space and which becomes harder?",
  "preference": null,
  "preference_reason": "Explain the relevant scope or the reason to abstain.",
  "scene": {
    "lead": "E01",
    "entry": {"source": "Visible starting object", "target": "Its counterpart and position"},
    "operation": {"source": "Marks that reveal what happens", "target": "How the new objects visibly change or compare"},
    "consequence": {"source": "What becomes visible", "target": "Where that reading emerges in the new work"},
    "source_box": [0.18, 0.19, 0.64, 0.92],
    "target_box": [0.12, 0.24, 0.55, 0.94],
    "without_labels": "What could an unprompted reader follow before reading numbers?",
    "secondary_home": "Where will the secondary reading go?"
  },
  "consulted": {
    "E01": {
      "decision": "use",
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

Account for each requested record with `use` or `reject` and `composition` or `detail`. Choose the lead among compositions actually used. If none fit, set `scene` to `null` and supply `no_scene_reason`. Detail-only borrowing and rejecting every example remain valid. The three roles can share a single coordinate system or occupy different parts of one object. They never prescribe a panel count or perspective. For each box mark the region that carries the operation as `[left, top, right, bottom]` in fractions of the full image, measured from its upper left. Choose bounds from this drawing. The sample bounds above have no special meaning.

Run `python3 scripts/rehearse.py plan "$run" B`. When a scene transfers, the same designer now opens `compose.json`, the named full image and `source-focus.png`. Trace the selected marks through to the terminal object. With no fit, preserve the failed alternatives. If none answers the question, keep the incomplete round and start a fresh private run. Never change a locked region to improve its verdict.

For a distributed operation, the selected rectangle can cover nearly the entire drawing. Inspect what remains. If the mask leaves a blank page, record the result as inconclusive for local attribution. For a claim about one mark, preserve the lock and export a separate, same-size copy with just that mark omitted. Check whether a reader can still identify the exact input set and the destination. A [worked example](cases/fixed-references/README.md) separates the need for a footprint from the need for a full stack.

Copy the selected files unchanged as `figure.png` and `figure.pdf`. Save `choice.md` with an external caption, limits, recognition and alternative costs. A also saves all three options and the editable source. Record substantive differences and preflight corrections separately. If the paper needs only a table or a sentence, report that outcome without claiming a complete visual comparison.

```sh
python3 scripts/rehearse.py freeze "$run" A
python3 scripts/rehearse.py freeze "$run" B
# Also freeze B-old when prepared.
```

### Compare the two actual finalists

After freezing A and B, use a **different** reader for the last comparison. Even the best option within B can lose to the unaided design.

```sh
python3 scripts/rehearse.py finalists "$run"
# Give only final.reader to a fresh reader. Use the same schema for its two visible codes.
python3 scripts/rehearse.py readback "$run" final
```

Keep the final read in `final.readback.json`. In ordinary trials the comparison includes the unaided A and the current B at equal physical extent. A transfer trial compares A with the separately nominated borrowing. B-old is diagnostic. Keep its independent judgment separately. The report may favor A, B, a tie or neither. If a primary reading fails, identify it before any fresh drawing. Do not rewrite either frozen selection. Distinguish a change proposed by history from the first idea surviving a challenge. For papers, compare the final LaTeX placement and its caption as well as the uncaptioned art.

## C and independent review

```sh
python3 scripts/rehearse.py reveal "$run" --original "$local_page" --locator "$paper_version_figure_page"
```

Only after every freeze, disclose the original to the reconstruction designer. Inspect the artwork and its page, reproduce the viewing order with editable sources and the same data, then inspect the export at paper size. Preserve drafts and explain differences. Keep the original outside Git. The reveal receipt records the file hash and locator.

Give a fresh reader randomized anonymous proofs including the paper, A, B, C and B-old when present. Lock their spontaneous first read before providing the caption, source or numerical checks. Keep the focus crops out of that reading. Then compare the declared `source-focus.png` with `B.focus.png`, extracted automatically at freeze from the previously declared target region. Inspect both full images as well. Did the reader see the operation, just its result, or something else? Record a missing or misplaced operation without moving the box. Matching pixels, a plan or an attractive crop cannot establish understanding. Identify the choices A also made unaided, B's gains or regressions, and what C still needed to learn. Never require B to win. A single pair cannot separate library effects from designer variability.

If the drafts converge, report the convergence. If the chosen analogy promised a spatial operation that disappeared from B, preserve both freezes and consider an explicitly labeled diagnostic variant. Do not count that extra pass in the A/B comparison.

Keep the paper and C side by side on the main local PDF page. Add an equally scaled A/B comparison with the consulted examples, any misses and their actual effects. Compare artwork to artwork. Inspect the source page for separately placed graphics and page text. If the boundary is uncertain, record that uncertainty. For independently captioned panels, export each graphic separately and omit the page labels on both sides of the artwork comparison. Never imitate subcaptions with hard-coded text in the report. Preserve an intact source page for contextual review.

For example, Real NVP Fig. 2 on PDF page 4 has two separate graph objects. Keep only the variables and operations in each drawing. Use two LaTeX subfigures with template-generated lettering and editable captions. Open the individual exports, then the compiled placement. Change one subcaption and verify the graphics stay identical. For aligned traces, place row identities in the caption if their order is enough. Retain any keys or scientific labels whose absence would make the mapping ambiguous. Keep frozen trials intact and label later corrections separately.

After disclosure, C gets a copy of the common files. Make three same-size, editable drawings in `C/options` with the same names and formats as A. Use one to reconstruct the published reading, two to examine a specific tradeoff, three to combine or depart. Source-specific colors, faces and marks can override common defaults for fidelity. Name any unexpected PDF face and the affected role in `font-exception.md`. Open every export and keep the first drawings before revision. A probe can lose. Show the source beside C-one in the private PDF regardless of which C was selected. Show all three options for **every** arm with their costs, the selected A and B, and any reverse check. Keep figure captions outside the portraits. Read the final PDF page by page.

Add `selected` (one, two or three) and `choices` (each key with nonempty `change` and `cost` strings) to C's review. Copy both selected files unchanged into `figure.png` and `figure.pdf`. The close command checks these files and the physical width and height against A. Prior manifests without a common packet retain their old replay path.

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

## Same library, different first drawing

On 15 December 2026, three independent contexts received one synthetic spectrum at 440 × 185 pt. Each drew once. Order `n = 0,…,6` has two Gaussian lines of unit height and standard deviation 0.19 GHz at `102 + 10.4n` and `108 + 9.6n` GHz. The question asks how accounting for a nominal step of 10 GHz explains the shrinking gap. All three used 0.01 GHz samples. The prior and revised procedures both used the same catalog at `1256f6a`. This comparison changes the design instructions. It is separate from B-old, which varies the library snapshot.

- A aligned the spectrum with a graph of two offsets. The gap was easy to spot.
- The prior B independently chose the [fold](cases/cycle-fold/review.md). Each row of aligned peaks retained its absolute origin. Readers could add it back.
- The revised B chose the same precedent. Before rendering, the designer framed the displaced traces in the historical example and allocated a region to moving one pair of peaks. The first drawing showed the two positive advances, a backward shift and the two small residuals. A [channel study](../studies/channel-sum/recipe.json) contributed repeated identifiers. The spectrum requires no subtraction of intensities.

Two independent model readers saw anonymized PNGs in opposite orders without code, captions or the brief. Their copies matched the frozen drawings. Both chose A spontaneously and the prior B after receiving the question. Both saw the shift in the revised B and questioned the unexplained change to a zero origin.

The [single-item check](../docs/selection.md#carry-the-operation-into-the-first-drawing) was added **after** that failure. A separate proof kept the shifted pair on the 120–130 GHz scale. A fresh model reader recovered the shift and residuals, but needed the caption for the meaning of the order and nominal step. Keep the earlier display for direct verification. Reserve the expanded transition for teaching the alignment. No target paper, human preference, comparative verdict on the correction or milestone credit.

### When a published illustration contains no lettering

For a wordless C option, inspect the source boundary and the rendered export. Store a row keyed by the option name in `C/wordless.json` with the PDF `sha256`, `source_boundary` and `render_check`. The narrow check accepts a simple Matplotlib PDF with an empty indirect font dictionary. It cannot establish that outlined letters or raster text are absent. Check the actual image and the separate caption. A and both B arms keep their first-draw checks. See [the walker study](cases/joint-futures/README.md).

## Learn a composition without giving a slot the last word

For new comparisons of whole arrangements versus local treatments, use this branch of the transfer experiment after `inspect`, in place of the sequential `adapt` and nomination steps. Keep the other route for historical replays. Do not compare outcomes from different procedures as if randomly assigned.

1. Use `prepare --transfer`, freeze A normally, lock B's unaided first drawing with `intent`, and inspect requested precedents as above. A designer without the other arm sees the full released examples, including controls. At page width, describe the answer visible before reading the small labels. Where does the eye start, which objects share a position or scale, and how can a reader check the hardest exception? Identify what disappears when the ordering or alignment disappears. Do not credit what the first drawing already provides.
2. Record `B/route.json` before either edit. Use strings for `source` (one inspected visual ID), `source_read` (actual path through the source), `invariant` (the relationship across tasks), `already`, `exception` (checked against the complete data) and `limit` (what to discard and why). The `whole` and `detail` objects each contain `change`, `prediction` and `undo` strings. Map the overall grouping, comparisons and supporting evidence into new coordinates in one job. In the other, retain the original arrangement and apply the most promising local treatment from the same source. Each gets a real chance to win. Stop and log no fit if no source supports this comparison.
3. Run `python3 scripts/rehearse.py diverge "$run" --seed 319`. Assign north and south to separate fresh designers, one directory each. Neither receives the other plan, drafts, numbered positions or an instruction to improve a preceding option. Counterbalance dispatch across tasks and allow the same revision budget. Record any differences in time or exposure. The initial drawing necessarily precedes both and is not a randomized treatment.
   Use `--from-source` for a fresh composition. This withholds the initial art, code and `already` field from the whole designer. The detail designer still needs the initial for a local change. Keep all descriptions of that draft in `already` and audit the other text for leakage before dispatch. Plan from the scientific comparison and the source. Identify what to hold together, what changes between views and what can disappear. The planner still knows the first drawing. Different exposure is deliberate and cannot isolate the effect of seeing a reference. Omit the flag for a matched edit experiment.
4. Each job retains `draw.py`, `figure.{png,pdf}`, `without.{png,pdf}` and `choice.md`. Actually compare the unchanged scales, information, lettering, counterfactual and placements. Where regrouping requires moving a heading or key, state what moved. If an undo is identical to an earlier option, report the convergence. Do not perturb identical pixels to make an apparent competitor. Run `python3 scripts/rehearse.py seal "$run"`. Its receipt records both treatments and their controls without selecting a winner.
5. Use the role map in `branches.json` privately. Issue one identical-resolution proof per reader. For instance, from the repository with the two job paths in `whole` and `detail`:

```sh
python3 scripts/ordered_read.py issue "$run/views" --seed 27 --ppi 144 \
  --question "$run/A/problem.md" --image "A=$run/A/figure.png" \
  --image "initial=$run/B/options/one.png" --image "whole=$whole/figure.png" --image "detail=$detail/figure.png"
python3 scripts/ordered_read.py issue "$run/removal" --seed 31 --ppi 144 \
  --question "$run/A/problem.md" --image "whole=$whole/figure.png" --image "undo=$whole/without.png"
```

The four permutations present each drawing in each position once and each ordered adjacent pair once. Two designs use reversed orders. Send each fresh reader only one rN folder. Open the numbered images in order. Record a concrete answer and cost for every view in `verdict.json`, e.g. `{"answers":{"1":"…","2":"…"},"preferred":["1"],"reason":"…"}` for a pair. Multiple preferences tie and an empty list abstains. Run `python3 scripts/ordered_read.py read "$run/views"` and similarly for removal. Inspect raw and decoded votes, first answers, accuracy and order before making any claim. A matched reversal tests only what actually changed. Counterbalancing does not eliminate individual preferences, differences in work time or carryover beyond adjacent positions. No automatic ranking, release of target papers or milestone credit follows from this procedure.
