# From a claim to a composition

Keep three kinds of evidence distinct. `--query` uses the curated vocabulary and complete alternative concept groups in [relationships](../knowledge/relationships.json), with an explicit ID shortcut. An unfamiliar paraphrase can miss. `--task` checks structured evidence, inputs and components. A placed view can therefore appear even when the short question matched no precedent. Neither path measures whether an earlier example changed the first drawing. For that question inspect the [pre-drawing record and blind controls](../learning/three-stages.md).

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

## Find a precedent by the relationship

```sh
python3 scripts/find.py --query "When coverage falls in a rolling window, does the interval widen?"
python3 scripts/find.py --query "Compare several models' forecast bands over the same trace" --json
python3 scripts/find.py --layer papers --query "How do latency and throughput change over time?"
```

A direct query returns individual figures, matched concepts, a local illustration, a link to the inspection and a transfer limit. Use the paper layer to keep surrounding figures and tables. It also retains literal substring search. The [relationship index](../knowledge/relationships.json) requires every concept in at least one group. For example, monitoring two quantities on the same clock can transfer to server performance. A single average cannot supply that clock. Search uses a small English and Chinese vocabulary. It can miss paraphrases or match a negated phrase. Inspect the source and confirm the relationship before borrowing it.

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
2. **Propose** eligible compositions. Score two points per shared object and per matched focal input, one each for section and audience fit, then add scoped feedback adjustments. Ties use IDs. Promote the highest ranked member of each distinct primary perspective before repeats. These weights are initial heuristics. Inspect the breakdown and compare the actual scientific questions.
3. Read the selected layout's order and gate. Its profile uses the section suggestion when compatible, otherwise the pattern's first compatible profile. The candidate can go directly to [resolve](../scripts/style.py) for a design specification. Choose a local variant and record the rationale. The author still determines geometry and renders the figure.
4. Add a complementary view only for a new question with known inputs and a shared binding. Inspect omissions. In the [sensor case](../portfolio/decisions.md), one column links the network to the matrix from reference 04. The two weights use the term-binding idea from 05. The elementary multiplication is already familiar. There is no photograph to show.
5. **Reuse** a prior proposal within a paper when gap, source, relation and object set match. This exact comparison cannot detect paraphrases. Check that reuse preserves the second reader's needs. Source locators and task-specific binding notes in the [manifest](../portfolio/paper.json) come from the analyst.

Illustrations are separate from proposals. Each retains its own evidence origin and cannot substantiate the new claim. When a use matches an explicit acceptance, that illustration moves ahead of other illustrations only. A rendered demonstration never earns a pattern a ranking bonus.

## Match a reading order after ranking

See [scene selection](scenes.md) and [view conditions](../knowledge/views.json). The optional presentation block binds a reading job to available material and lettering. Apply a view-specific check only to its stated view. The [new versioned applications](../stylebook/index.html#scenes) supplement the existing catalog and preserve the baseline inventory.

## Track knowledge and feedback

`--coverage --json` separates guidance, proposed patterns, inspected component sources, examples, verified transfers and scoped acceptance. A pattern can borrow a local device from a paper in an unrelated domain. A source for matched contrast does not verify a causal inference. Slides and phase maps currently have guidance only. Record a verified transfer in [reviews](../knowledge/reviews.json) with pattern, new task, reviewed version and a review path only after checking its new use.

[Lineage](../knowledge/lineage.json) pins parents as `id@version`. The original bare parent strings mean version 1. Use `adapt`, `compose` or `revise` to describe each link. The patch revision and sensor adaptation are unrendered proposals. They expose the inherited style concern while leaving a local pixel repair on its original version.

Append [feedback](../knowledge/feedback.json) with a unique ID, author, assessed revision, source, dimension, decision, targets and lesson. Scalar scope fields match exactly. List conditions require all listed values. Empty `applies` means all contexts for those targets. A matching nonempty `exclude` suppresses a rule. Set `inherit` only for transferable lessons. Leave `adjustment` at zero for descriptive feedback. Bound a ranking change to a specific pattern and context, record counterexamples and link later evidence when available. An owner acceptance needs an exact version, explicit scope and a matching owner decision in its review. Keep it local to that version.

The [feedback probe](../evals/report.md) changes the order only when an operation is familiar to a specialist. This inference is tentative. A user finding three examples too regular gives no reason to abandon alignment where direct comparisons depend on it.
