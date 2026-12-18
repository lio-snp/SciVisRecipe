# From a claim to a composition

The [reuse review](reuse.md) distinguishes scientific analogies from transferable visual arrangements. Read the returned `reuse` and `drawing_policy` before taking a precedent into the first drawing.

Start with the inference. The agent selects precedents, the structured planner checks eligibility, and the pre-drawing record preserves what was actually used. See the [blind controls](../learning/three-stages.md) for learning studies.

Run from the repository root. Use the exact browser when exploring the catalog. Every supplied tag must match. Results are alphabetical. For a seed or pattern, evidence describes compatibility. For an illustration it describes the actual construction.

```sh
python3 scripts/find.py --list --json
python3 scripts/find.py --object time_series --evidence observed_data
python3 scripts/find.py --task evals/tasks/pooled-detection.json --json
python3 scripts/find.py --task evals/tasks/shadow-boundary.json
python3 scripts/find.py --reference user-ref-04
python3 scripts/references.py user-ref-04
python3 scripts/lineage.py sensor-pooling@1
```

## Find a precedent by the reader's question

**Ordinary manuscript work.** Before browsing, describe the inference in language independent of chart type. Name the object that should remain identifiable, the operation or contrast, the likely misreading and the available evidence. Use the original wording, even if it contains no technical terminology.

```sh
q="Why does the apparent benefit shrink if we must commit before seeing demand?"
python3 scripts/find.py --query "$q" --json
# After comparing reader problems the agent can request more than one case.
python3 scripts/find.py --query "$q" --inspect selection-scope --inspect absolute-series
python3 scripts/find.py --query "$q" --source-notes
python3 scripts/find.py --task research/scene-transfer/cycle-fold/brief.json --discover --json
```

The first response is deliberately an **unranked inventory**, identical across phrasings. The agent running this skill performs the comparison. Python reads the catalog and resolves requests without calling an external model. There is no semantic ranking in the shell alone. Compare one explanation of the whole phenomenon with a genuine competitor. Inspect the released visual examples and the scoped logic of withheld cases, state which relationship is preserved and what would falsify the analogy. A case can contribute only a detail. Repeat the lookup or choose none if the first group fails. Report only the relevant findings to the author.

For example, an irrigation authority may choose a gate configuration before or after learning the river flow. The central distinction is which decisions can use that information. A study of choosing a model configuration at each budget can transfer. Two named trajectories alone would conceal the switch. Conversely, if the paper reports one grand mean and standard deviation, the phrase “same phase across different periods” supplies no sample identities. The order cannot be recovered. Do not draw pointwise correspondences.

The local inventory joins scene readings, applied comparison lessons and complete studies from their source records. Add the scientific question to a new view’s `reading`. Write the condition for transfer alongside the actual asset. No synonym groups are required. For wider reference research, `--source-notes` uses the inspection register as a separate inventory. Keep the flag when resolving a paper ID with `--inspect`. Follow its source URL before claiming a fresh observation. For a structured brief, `--discover` and `--inspect` add an independent reading aid. They cannot make an ineligible renderer run.

**Compatibility.** The old list returned by standalone `--query --json` is available with `--lexical --query ... --json` for audits. The exact layer browser, including `--layer papers --query`, remains available. Do not present keyword hits as evidence that an agent chose or used an analogy.

### Carry the operation into the first drawing

State an unaided proposal before search. Read the source's `details.decision` when available. What visual obstruction did this choice remove? Which premises still hold? A filled interval can obscure a second interval. Two thin predictions may need precisely the overlap that separate panels remove. Carry the matched outcomes across both tasks. Let the evidence decide about panels.

For a new drawing compare three equally supported candidates on the same data and canvas. Develop the unaided proposal. Give the strongest compatible arrangement a serious attempt. Preserve current type and use only the released aspects of density and visual hierarchy. Select or recombine the useful elements in a third, materially different approach. Where no precedent fits, document the failed condition and try a competing interpretation. No preference vote or score is assigned by the search.

Look at each proposed main scene alone, then cover it. The first view should reveal the primary relation through to its result. The second should lose that relation. If the reader can still give the full answer, the large element may only support a secondary task. Keep this a design judgment. Compare the lost reading, evidence cost, exact scale and visual character before selecting. A control that already contains a feature cannot establish benefit from retrieval.

Use the project's type profiles and actual font files. Compare line weight, gaps, text density and the role of color to an opened source. Make one choice per semantic role. A light field grouping a whole branch differs from individually dressing every operator. For a motivation or system overview, move numeric lookup outside the artwork unless its arrangement is itself the scientific object. No policy excludes scientific matrices or necessary grouping.

For example, the [sensor exercise](../learning/three-stages.md#what-the-agent-led-replay-caught) showed both neighbors but left the act of regrouping implicit. Keep a traceable sample in the portion being rearranged, show the alignment, then follow the two emerging directions. A short index key can handle verification. When the reader actually needs an address, an indexed map may already do the job.

Before rendering, test a single item on the planned axes. If a peak starts at 133.2 GHz and an arrow subtracts 10 GHz, the arrow should land at 123.2 GHz. Showing 3.2 GHz would require a second operation, subtracting the 120 GHz origin. A correct final formula cannot repair an unexplained intermediate axis.

On the first proof, compare what a reader sees unaided with the planned operation. Report which region carries it or where it disappeared. Use [the rehearsal](../learning/three-stages.md) for independent controls. Ordinary manuscript work can use this visual check without a rehearsal directory.

These routes supply reading material only. For a structured task, feedback compares the whole metric name after folding case, spacing, hyphens and underscores. A leading `average`, `avg` or `avg.` reads as `mean`. Extra qualifiers remain significant. The supplied label, comparison gates and scores are unchanged.

## Navigate the five levels

Use `--layer L1` through `--layer L5` or `--layer atlas` with an optional `--query` substring. Use `--json` for full records. L4 and L5 accept one exact role and one exact perspective from [the visual coordinates](../knowledge/coordinates.json). The [scope ledger](progress.md) includes a worked path. Seventeen general patterns have evidence gates. Three additional patterns require a [structured comparison](body.md). Use `--layer papers` to retrieve paper roles and limits. Their task results link to L4 examples, component specimens and related devices after ranking. The other L4 designs and new L5 plans need manual input checks. The legacy exact browser and `--coverage` describe operational availability. Use the layer browser to explore the wider design space.

## Retrieve a placed example

```sh
python3 scripts/find.py --layer studies --perspective matrix_tensor
python3 scripts/find.py --layer atlas --query "coefficients cancel"
python3 scripts/find.py --task research/spot-registration/brief.json
python3 scripts/lineage.py channel-sum@2
```

The study browser searches the versioned recipes including their scientific descriptions, limitations and feedback. Atlas queries also search the transferred lesson and the named location in the new figure. L4 and L5 expose the original review and link to a placed variant where one exists. The original sketch and the v2 proof have separate histories.

For a task, [study routes](../knowledge/study_routes.json) add a reading to an eligible candidate only when its relation matches, a relevant object overlaps and all additional inputs are declared. A signed reduction is an example of the operational operator map. Its detailed reading uses the illustrated tensor slice. A matrix alone cannot establish spatial registration. The two-head model requires a module and typed ports. The flow example needs ordered states. Subject identity and both signed errors are needed for a mapped decision.

These links have no score and never relax an evidence gate. The [optical example](../research/spot-registration/README.md) keeps the initial selector output before feedback. A replay now adds one image-specific warning. The two eligible views retain their scores and order. The older Golden decisions are unchanged.

## Encode the task

Copy a [brief](../evals/tasks/shadow-boundary.json) outside this repository. The agent is responsible for translating the paper into these fields and checking the declared evidence.

| Field | How it affects a decision |
| --- | --- |
| `claim`, `prior`, `gap` | State the inference, the reader's starting belief and one still unanswered question. The text is carried through for review. The code does no semantic parsing. |
| `relation`, `role`, `objects` | Encode the scientific relationship, argumentative job and focal objects. Use the vocabulary from `--list`. |
| `position`, `audience`, `purpose` | Give the section, reader (`general` or `specialist`) and use (`research` or `teaching`). The latter scopes feedback. |
| `evidence`, `inputs` | Declare one evidence class and the inputs actually available to this claim. For mixed evidence, separate the claims and link them in the inventory. An input token is a promise the author must verify. |
| Optional `focal_inputs`, `known` | Identify the available inputs central to the question and details the reader already understands. Use consistent terms for known questions across the inventory. |
| Optional `existing` | Give each figure an ID, an inspection note and a `covers` list with the exact gap wording. Verify that the existing view applies to these data and this setting. |
| Optional `comparison` | Specify [body readings and losses](body.md). The structured route checks the incumbent before keeping it and can return a table. |
| Optional `presentation` | Describe the first object, tension, basis, available material, density, background, text owners and placement. See the [worked brief](../scenes/rim/brief.json). |
| Optional `lineage` | Give a versioned ID to surface inherited feedback on this specific adaptation. |
| Optional `additions` | Each entry names a component, its distinct question and a binding to an object or required input in the primary view. Check identity and units manually. |

## Interpret a decision

The following is the ordinary layout path. For a comparison, apply the [reading gates](body.md) before retaining or ranking an encoding. Portfolio reuse also requires matching comparison details.

1. **Keep** a view with a declared inspection and matching gap. Otherwise check [patterns](../knowledge/patterns.json) for the requested relation. Require the role, compatible evidence, at least one shared object and every input required by the pattern and its active [components](../knowledge/components.json). The blocked list reports mismatches within that relation. **Defer** if none survives.
2. **Propose** eligible compositions. Score two points per shared object and per matched focal input, one each for section and audience fit, with no feedback score adjustment. Ties use IDs. Promote the highest ranked member of each distinct primary perspective before repeats. These weights are initial heuristics. Inspect the breakdown and compare the actual scientific questions.
3. Read the selected layout's order and gate. Its profile uses the section suggestion when compatible, otherwise the pattern's first compatible profile. The candidate can go directly to [resolve](../scripts/style.py) for a design specification. Choose a local variant and record the rationale. The author still determines geometry and renders the figure.
4. Add a complementary view only for a new question with known inputs and a shared binding. Inspect omissions. In the [sensor case](../portfolio/decisions.md), one column links the network to the matrix from reference 04. The two weights use the term-binding idea from 05. The elementary multiplication is already familiar. There is no photograph to show.
5. **Reuse** a prior proposal within a paper when gap, source, relation and object set match. This exact comparison cannot detect paraphrases. Check that reuse preserves the second reader's needs. Source locators and task-specific binding notes in the [manifest](../portfolio/paper.json) come from the analyst.

Illustrations are separate from proposals. Each retains its own evidence origin and cannot substantiate the new claim. When a use matches an explicit acceptance, that illustration moves ahead of other illustrations only. A rendered demonstration never earns a pattern a ranking bonus.

## Match a reading order after ranking

See [scene selection](scenes.md) and [view conditions](../knowledge/views.json). The optional presentation block binds a reading job to available material and lettering. Apply a view-specific check only to its stated view. The [new versioned applications](../stylebook/index.html#scenes) supplement the existing catalog and preserve the baseline inventory.

## Track knowledge and feedback

`--coverage --json` separates guidance, proposed patterns, inspected component sources, examples, verified transfers and scoped acceptance. A pattern can borrow a local device from a paper in an unrelated domain. A source for matched contrast does not verify a causal inference. Slides and phase maps currently have guidance only. Record a verified transfer in [reviews](../knowledge/reviews.json) with pattern, new task, reviewed version and a review path only after checking its new use.

[Lineage](../knowledge/lineage.json) pins parents as `id@version`. The original bare parent strings mean version 1. Use `adapt`, `compose` or `revise` to describe each link. The patch revision and sensor adaptation are unrendered proposals. They expose the inherited style concern while leaving a local pixel repair on its original version.

Append [feedback](../knowledge/feedback.json) with a unique ID, author, assessed revision, source, dimension, decision, targets and lesson. Scalar scope fields match exactly. List conditions require all listed values. Empty `applies` means all contexts for those targets. A matching nonempty `exclude` suppresses a rule. Set `inherit` only for transferable lessons. Set `adjustment` to zero. Classify use as `owner`, `local`, `check` or `retired`. Preserve explicit rejections as scoped reasons to reselect. An owner acceptance needs an exact version, explicit scope and a matching owner decision in its review. Keep it local to that version.

The [feedback probe](../evals/report.md) now preserves the order. The old speculative penalty is retired. A user finding three examples too regular gives no reason to abandon alignment where direct comparisons depend on it.
