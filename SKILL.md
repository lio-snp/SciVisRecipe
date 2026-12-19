---
name: scivisrecipe
description: Plan a scientific figure portfolio, select and combine evidence-compatible views for a paper claim, inspect references, draw editable figures and review rendered proofs.
---

# Make a research figure

Use paths relative to this file. Work in the paper's authorized output directory. Keep personal drafts, source screenshots, credentials and unlicensed art outside this repository. A digest helps find files. It cannot establish that you saw a reference or completed the figure.

For a learning study, follow [the three stages](learning/three-stages.md) **before** giving material to a designer. The coordinator reads the paper. Separate fresh designers make A from the scientific problem alone and B from the same problem plus filtered earlier examples. Lock B's choices before drawing and freeze both proofs before C sees the target. At checkpoints also freeze a designer using the prior library. The ordinary manuscript workflow below remains available without a control experiment.

Before reading older examples apply [the reuse review](docs/reuse.md). The coordinator checks `python3 scripts/reuse.py --inventory`. Follow current scoped author decisions. A `visual` release permits only the named arrangement. For `logic` use the invariant and failure case without opening historical artwork. Structural diagrams show bindings only. Keep incompatible source choices in the faithful comparison. Never transfer them into a new default.

Before the first mark follow [the common author defaults](docs/first-draw.md). For a new free-form drawing run `python3 scripts/first_draw.py NEW_FOLDER`, work next to the two emitted files and apply the resolved settings before creating artists. Ordinary renderers use the same default through the resolver. For a staged study use `prepare` instead. The coordinator alone reads the guide and the target until disclosure. Do not send source examples or guide links in the control packet. Never count the shared visual baseline as a benefit of retrieval.

Before drawing, replace each proposed panel with one sentence. If that preserves the inference, keep the sentence. For every alternative remove redundant insets, detached lists of transformed values and plots that force the reader to map identifiers back to the main scene. Preserve native coordinates, actual competition and necessary intermediate observations.

## 1. Read the paper and decide whether a figure is needed

Read the surrounding text, experiment plan, available outputs, captions and existing figures. For each claim, state the reader's prior belief, one missing visible relationship, what the section needs to establish and what can be assumed familiar. Check sample IDs, units, transformations, denominators, available inputs and evidence class. Record placement and physical width. Separate calculations, measurements, illustrations and hypotheses.

**Search by the inference before selecting a layout.** You are the retrieval agent. In your own words record what the reader must infer, what must stay identifiable, what changes, which mistaken conclusion is tempting and what the data actually support. Keep the original question intact. For a learning study use only the filtered sequence in [three stages](learning/three-stages.md). For ordinary work follow [agent discovery](docs/selection.md#find-a-precedent-by-the-readers-question).

1. Run `python3 scripts/find.py --query "THE ORIGINAL QUESTION"`. Compare unranked reader problems by analogy. Look across fields. Consider a different organizing idea and a superficially similar case whose assumptions might fail. Never treat order or vocabulary overlap as a recommendation.
2. Repeat with `--inspect ID` for each candidate. Open released images and follow source pages for observation. Keep a withheld example text-only. In ordinary work use the returned `first_drawing` comparisons to choose a conditional operation and a reason it could fail. Locate it in the rendered result. If the examples miss the mechanism, widen the search with `--source-notes`. Map actual objects, relationships, and lost readings. Seek another precedent or abstain if the mapping fails.
3. Before opening the precedents, record your own proposal. For a new figure compare three actual drawings at the same placement. Develop the independent idea, test a substantial precedent and combine or depart from specific arrangements. Inspect each primary region alone and with it removed. Can the reader follow the intended relation through to its consequence? Reject or demote a source that only helps the secondary reading. Keep the independent proposal when it wins. See [decision and first proofs](docs/selection.md#carry-the-operation-into-the-first-drawing).
4. Resolve current type first. Transfer compatible spacing, line hierarchy and color functions from visual precedents. Compare them to visible historical examples. Use the resolved text and math faces, audit actual PDF resources and inspect glyphs at placement. Do not silently default to DejaVu Sans, pastel modules with matching dark outlines or an inset lookup table. See [the evidence contract](learning/three-stages.md#three-rendered-options).

For a manuscript, follow [the paper guide](docs/survey.md). Build a private inventory like [this example](portfolio/paper.json), including sources, existing coverage, unresolved questions and shared identities. For a single claim use a [structured brief](evals/tasks/shadow-boundary.json). Translate the actual evidence into inputs before looking at candidates. Run the appropriate entry point from this directory.

```sh
python3 scripts/portfolio.py portfolio/paper.json
python3 scripts/find.py --task evals/tasks/shadow-boundary.json --json
python3 scripts/find.py --coverage
```

Substitute the paper's own file for the example. Inspect the returned decision and [selection rules](docs/selection.md). Cross-reference a sufficient existing figure, consolidate repeated questions, or identify the specific evidence needed to proceed. Respect a request for proposals only. When the claim warrants a figure, continue through rendering and review.

For quantitative body claims, read the [paper-level precedents](docs/paper-roles.md) and open the source pages and captions. Identify the separate jobs of the table, main figure, diagnostic and appendix. Translate the claim, prior and gap into [comparison requirements](docs/body.md) before choosing marks. Preserve the incumbent as a candidate. Record paired units, variable order, denominator identity and switches, eligibility, precision and uncertainty. Inspect the lost readings and scoped vetoes. Follow a table or deferral decision. A legacy metric layout alone leaves the encoding undecided.

For a new body comparison, supply `comparison.reading`. Separate what has to be visible first, nearby labels or support, the neighboring caption, a keyed table and source verification. Test the original's useful reading against at least one meaningful alternative when available. Inspect L4 and L5 guidance, then run `python3 scripts/body.py BRIEF DATA --preview OPTION --out FOLDER` for each supported proposal. Use the [worked comparison](research/optimization-path/README.md) and [handoff instructions](docs/body.md). Preserve names, samples, switches and effective units across the parts. Author unsupported plans explicitly. A convenient renderer earns no preference.

After validating the data, give an independent reader images and captions only. Record the spontaneous reading and comparison with the original and references before asking for any specific numbers. Then test exact effects, qualifications, exceptions and interpretation against the source and table. Keep disagreements and limitations. Record why the chosen proposal fits this paragraph, then use `--decision FILE` with a fresh output folder. Retain the draft, recheck the revision at placement size and write scoped feedback. Keep user approval separate from both reading phases.

For a [learned comparison](docs/body.md#apply-a-lesson-to-a-new-comparison), inspect `plan.lesson`. State what stays fixed, what changes, where the difference will be visible and why the source left something out. Check the actual records against that rule. Run `python3 scripts/body.py BRIEF DATA --preview-all --out FOLDER` to render eligible automatic proposals without naming a layout. Compare a local tracking question with the [windowed diagnosis](research/transit-forecast/README.md) before compressing both into one average. Keep predictive bounds separate from variation across repeated trials.

When writing back a new lesson, complete [the daily review](docs/reuse.md#review-a-daily-change), then run the same unnamed brief before and after the change. Inspect what actually changed in the export, then remove a necessary input and check for inappropriate reuse. Record the version, source location, selection, bound data, visible consequence, limits and counterexample. A source hit or a checklist alone supports discovery. Mark unimplemented work pending and keep practice tasks out of independent evaluations.

For an opening or a crowded placement use [the scene decisions](docs/scenes.md). Record the concrete entry, visible tension and basis, dominant scene, available materials, expansion and compression, and expected visual transfer. Add `presentation` to the brief as in [the rim comparison](scenes/rim/brief.json). Inspect the returned views and lettering after checking the evidence decision. A lookup, an existing figure or a missing measurement may end the drawing task here.

When identical event readings hide motion, check both limits and the path inside each gap. When an inverse depends on a retained component, recompute every setting at the receiver. For these two [synthetic applications](docs/scenes.md#bind-a-new-synthetic-example), run the ordinary selector with the supplied samples. Only a current visual review and one eligible bound view permit `python3 scripts/transfer.py BRIEF --out NEW_FOLDER`. Keep the external caption with the proof. If the binding fails, report the missing evidence.

For a change of coordinates, requested viewpoint or model join, identify the invariant first. Compare locating a particular item with explaining a transformation of the whole record. Inspect the paper, the frozen alternative and where the two readings disagree. Supply only verified `presentation.observables` and rerun the ordinary task selector. For an explicit historical reproduction only, use `python3 scripts/scene.py --replay BRIEF DATA --out FOLDER` as in the [three worked applications](research/scene-transfer/README.md). Verify the caption against the actual indices, poses or tensor shapes. State when a simpler aligned lookup wins.

For an operating sweep, distinguish the two methods you want to follow from a comparator that changes with eligibility. Recover the planned settings by population before joining observations. Compare the [sampled-pair study](learning/cases/operating-points/README.md) with its [use on sensor budgets](research/sensor-budget/README.md). Check which exceptions the table preserves and whether a reported crossover is merely an interpolated crossing.

Ask which configuration actually supplied each point. A family can lead by choosing anew at each setting even when a fixed member trails. Check what information was available at selection time. Compare [the published three levels of choice](learning/cases/selection-scope/README.md) with the [two-rule application](research/delivery-window/README.md). Preserve observed zeros, leave unavailable choices blank and keep ties in the table.

## 2. Look at the source figures before drawing

For a body figure, compare how the same observations are followed through different conditions. Inspect the linked source, reconstruction and limits. Ask what would disappear if you reduced a sequence to averages. The [interval study](learning/cases/width-at-target/spci/README.md) separates local conditions, TeX subcaptions and the full caption. Carry the source's choice to omit a headline when labels suffice. A relationship match suggests a precedent and supplies no missing measurements or ranking points.

Choose a small set by scientific relationship. Compare the reader problems in [the atlas](docs/atlas.md) with `python3 scripts/find.py --query "THE ORIGINAL QUESTION" --source-notes`. Open the listed version and inspect it yourself. Use [the resolver](docs/references.md) to locate sources such as `python3 scripts/references.py user-ref-04`. Read the [observations](knowledge/references.json) separately from [prior adaptations](knowledge/adaptations.json). Open the publication page or authorized original **as an image**. Check the locator against its caption. Record date, actual version and page, visible structure, a relationship to borrow, what would be misleading to copy, and rights status. Record an unavailable image as unseen. If possible inspect another relevant source and identify it explicitly. Never label an audit transcription, URL, text extraction or someone else's inspection as your own viewing.

Preserve failed searches. The optional `--lexical` command replays the historical keyword baseline. Keep it out of design decisions and blind packets.

## 3. Compare perspectives

Compare scientifically distinct perspectives when evidence supports them. Explain which inference each enables and what it loses. If only one is justified, give the limiting reason. Separate what the reader should see first from context, supporting evidence and details that can be omitted.

Use the [visual handbook](stylebook/index.html) alongside task retrieval. Use a structural SVG for geometry only. Follow the L5 plan to an L4 reading order, an L3 local relationship and its L2 objects. Resolve L1 from the active profile. A proposed plan requires fresh checks of all evidence and inputs. Compare an alternative that changes what the reader can infer. See [examples of decisions to draw, keep or defer](golden/README.md).

Check the [scope of the old diagram](stylebook/studies/audit.html). A local device can suffice for a local claim. For a larger argument, inspect the returned `visual_guidance.studies` or search `python3 scripts/find.py --layer studies --query "shared"`. Use [the historical studies](stylebook/studies/index.html) for explicit archival inspection. Never restore withheld pictures to a live design packet. State which supporting view earns space. Avoid repeating both sizes in the paper.

For each source, separate observation, interpretation and adaptation. Identify the hidden relationship, what the authors expand and compress, which object persists, where detail belongs and how stroke, fill, spacing, scale and color divide the work. Identify the operand of any equation. Say what a reader would lose if one detail were removed. Describe the condition for reuse, the exact location in the new drawing and how to verify it. Leave unmeasured type metrics unknown.

Choose [components](knowledge/components.json) for the missing relation. Specify an actual object or operation, its inputs, output, coordinates, identifiers and invariants for each. Bind formula terms locally. Name the additional question each secondary view answers and how the same object links back. Compress familiar steps. Record the visible reference feature, the new application and the transfer limit separately. If borrowing from a worked illustration, open its recipe, parent history, source, proofs and review. Filter [feedback](knowledge/feedback.json) by task and version. Keep the demonstrations' unresolved style preference visible.

Decide separately whether the reader needs an identifier, condition, object name, stage label, equation, local callout, evidence note or one stand-alone conclusion. Drop repeated top sentences and gray second lines when the same information is visible locally. Preserve scope, units and evidence status. Leave the manuscript caption to its template. Choose a compatible layout, publication width, type profile, palette and marks in [the design guide](docs/design.md). Use the resolved specification for typography, semantic connectors, marker state and fills. Keep entity identity consistent across the paper. Choose frames, color, alignment and density according to scientific meaning. Preserve native image intensities and signed quantitative scales where relevant. Keep the manuscript caption and review notes outside the artwork.

Identify each text owner before choosing a boundary. Compare an open treatment with the proposed group in a dense scene. Trace modules through their ports, distinguish a function from its surrounding operation and keep explanatory groups out of the computation. Check the reference’s material, visual weight, empty space and lettering against the actual location in the new drawing.

Leave panel headers off by default. For ordinary Cartesian comparisons use four thin spines and a lightly outlined shared legend when needed. Keep endpoints clear of the frame. For independently captioned subfigures, export separate bare assets. Let the manuscript generate letters, subcaptions and the figure caption. Keep these out of plot code and manual report overlays. When order suffices, draw only the axes, data and necessary keys and generate the caption from the actual row or column order. Add a neutral header only when the specific comparison would otherwise be ambiguous, for example in a standalone figure. Preserve axis labels, units and essential scientific annotations.

## 4. Draw and render

Create an editable source and a recipe alongside it. Use the same input throughout linked views. Compute counts, transforms, equations and mappings where possible. Preserve measured observations exactly. Identify synthetic data in the artwork or caption. For a local rehearsal use a fresh destination, for example

```sh
python3 scripts/render.py residual-shell --out /tmp/scivis-proof
```

This regenerates the documented example. For new work build the requested figure with the paper's data and a new source. Export PNG, PDF and SVG at the intended dimensions. Preserve aspect and physical type size. Compare requested faces with skipped candidates, actual PDF subsets and SVG glyphs. Check Greek letters, signs, scripts, fractions, units and inline math in [placed proofs](docs/typography.md). Use legacy only to replay archived artwork.

## 5. Inspect, revise and record

Read the scene once without solving the equations. Check that the dominant object delivers the section’s argument. Record prior exposure to the code and expected answer for each reviewer. Open the actual proofs in color and grayscale at placement size. Compare with the selected reference images and the intended reading order. Follow a specific example across every view. Check scales, denominators, arithmetic, uncertainty, overlap, arrow endpoints, equation glyphs, contrast and redundant encodings. Write down what failed and why. Edit the source, regenerate all outputs and reopen them until the issues are resolved or explicitly reported. Keep a dated [review record](knowledge/reviews.json) linking the exact files, references, profile and limitations. Report which inspections could not be done.

For catalog changes, add a versioned variant and pin its parents in [lineage](knowledge/lineage.json). Preserve previous recipes, index the new variant, record feedback and freeze the reviewed inputs and outputs by checksum. See [review practice](docs/review.md). Run `python3 scripts/validate.py` and the relevant tests. Deliver the figure, editable source, recipe, caption, reproduction command and actual visual findings. Reserve acceptance for the owner's decision and efficacy for controlled evaluation.
