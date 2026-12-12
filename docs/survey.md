# From a paper claim to a recipe

The original *Scientific Figure Design Survey* reported inspecting 22 figures in 15 papers or reports. It used A for direct viewing, B for descriptions or adjacent text and C for discovery leads. These counts and grades describe the survey author's work. Its snapshot of [Fig1-Atlas](https://github.com/pengzhangzhi/Fig1-Atlas) listed 17,563 entries. Treat those entries as leads and open each source figure before adapting it.

The [index](../knowledge/index.json) restores the survey's seven search dimensions and twelve perspective families. It connects the [original planning seeds](../knowledge/recipes.json) with the worked examples. The survey's fourteen proposed patterns and the later audit's fourteen image observations are separate collections. Neither count measures tested recipes.

## Search the catalog

Run from the repository root with Python 3. The search uses the standard library.

```sh
python3 scripts/find.py --list
python3 scripts/find.py --position introduction --role expose_failure
python3 scripts/find.py --object time_series --object sample --evidence synthetic
python3 scripts/find.py --position theory --perspective geometric --object matrix
python3 scripts/find.py --profile architecture --composition sample_led_trace --json
```

All requested tags must match, including repeated flags. Use separate queries to compare alternatives. Hyphens and spaces normalize to underscores. The index records aliases such as `intro`, `dynamics`, `phase_map`, `sample_led` and `framework` within their respective dimensions. Use `--list --json` for the full vocabulary, aliases and guidance. An empty result means no indexed match. Some families offer design guidance without a worked example.

| Filter | Decision it supports |
| --- | --- |
| `--position` | Place the figure where the reader first needs the missing object. |
| `--role` | Specify the intended change in understanding, such as `expose_failure`. |
| `--object` | Identify something drawable, such as a `trajectory` or `matrix`. |
| `--perspective` | Choose what to reveal, such as shape, timing or information flow. |
| `--composition` | Choose how views relate, such as an inset, matched comparison or trace. |
| `--evidence` | Restrict to illustrations using this evidence or compatible seeds and patterns. |
| `--profile` | Look up the [physical design settings](../knowledge/design.json) for that kind of figure. |

Exact results are alphabetical. Use [task selection](selection.md) for ranked alternatives, missing inputs and coverage levels. Seed matches point to the record with that ID in the original catalog. Read its required evidence and failure mode. For example, a conceptual zoom still needs verified module connections. A matching tag cannot establish that the paper supplies them. The CLI also returns linked [feedback](../knowledge/feedback.json) so earlier rejection reasons travel with the design. Open the full recipe, references and render before adapting any example.

## Work through a decision

Suppose a high pooled score hides errors on a small group. Start with `--position introduction --role expose_failure`. Compare the following approaches using the same proposed claim.

* **Matched contrast.** Use `controlled-contrast` to align group outcomes when only matched counts are available. Preserve denominators and sampling conditions. Counts cannot reconstruct individual time paths.
* **Sample first.** Start with a pair of identifiable forecasts when the question concerns the timing of a miss. Mark the same time points in each view. An illustrative pair cannot estimate prevalence.
* **Geometry first.** Use [residual-shell](../examples/residual-shell/recipe.json) when the residual coordinates, membership rule and sample mapping are defined. Keep the local misses prominent and encode group weights in a smaller inset. The synthetic example demonstrates a construction. A measured claim requires new evidence.

Keep the alternatives that answer the question with available evidence. If a required object is missing, identify the needed data or narrow the claim. Adding detail to a diagram cannot resolve that gap.

## Plan the paper as a whole

Run `python3 scripts/portfolio.py portfolio/paper.json` to reproduce the [sensor case](../portfolio/decisions.md). For each main claim, write down the reader's prior belief, current evidence, visible objects, hidden relationship and the figure or passage that already covers it. Use the rows below to choose where a new view earns space.

| Gap in the paper | Candidate view | Evidence check |
| --- | --- | --- |
| The task or failure is hard to picture | One input and its outcome in the introduction or setup | Mark constructed examples and explain selection. |
| An equation hides a change of basis | Couple terms to vectors in theory, as in [spectral-filter](../examples/spectral-filter/recipe.json) | Check dimensions, coefficients and the resulting vector. |
| A routing rule disappears inside a module | Follow patch IDs through dispatch and reassembly in method, as in [patch-router](../examples/patch-router/recipe.json) | Verify the same input determines every intermediate and output. |
| Results show a gain but leave cost unclear | Compare operating points at matched budgets | Report units, measurement conditions and uncertainty. |
| A claim about why something works has only a score table | Expose a state trajectory or compare controlled interventions in analysis | Restrict observational explanations to associations. |
| A claimed threshold lacks support | Overlay a theoretical boundary on sampled settings or show a stress map in limitations | Show unsupported regions and boundary uncertainty. |
| Many settings repeat the same comparison | Summarize effects on aligned scales and move full sensitivity grids to the appendix | Preserve exceptions, denominators and uncertainty. |

Skip a proposed figure if an existing view already answers the question. Reserve the most space for the relationship the reader still cannot see. Keep notation, sample IDs and visual encodings consistent across the resulting set.
