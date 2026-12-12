# v0.1 scope and evidence ledger

12 December 2026 · Local working edition · No stable release or full owner acceptance

## Five continuing goals

1. **Knowledge infrastructure.** Preserve identities, provenance and versions. Link every reading to a locator and every adaptation to its inputs. Keep a navigable visual library alongside the operational selector.
2. **Visual assets and Stylebook.** Make compatibility and tradeoffs visible. Review rendered combinations in the actual paper environment.
3. **Agent visual reasoning validation.** Decide whether another figure earns space, identify the missing relationship and compare different ways to expose it. Preserve an inspectable decision even for omissions.
4. **Autonomous learning and feedback.** Discover candidates, inspect publications, extract bounded ideas, deduplicate, adapt, render, review and promote only with evidence. Maintain feedback scope across revisions.
5. **Stable release validated on real research.** Rehearse on authorized papers, establish transfer and capture explicit acceptance. A repeatable build alone cannot meet this goal.

## Inventory and next batches

At 7a0907d the repository held one base palette and an alternate preset, no independently selectable complete typography profile, 10 role tags, 16 perspective tags, 11 mixed components, 17 proposal patterns, seven seeds, four worked constructions, four public figure inspections and 14 separate audit transcriptions. Habitat supplied a worked transfer. Prior selector tests and the pilot supply no Golden count here. The table counts the current checkout, including those earlier items only where qualified.

| Unit | v0.1 minimum | Present and maturity | Count shortfall | Evidence and next quality gate |
|---|---:|---|---:|---|
| Palette families | 6 | 6 rendered combinations | 0 | [Same threshold task](../stylebook/palettes/figure.svg). Verify color vision and print on the target medium. |
| Typography profiles | 4 | 4 rendered with text and math | 0 | [Font proofs](typography.md). Repeat in a second venue and font environment. Historical controls excluded. |
| Paper roles | 15 | 15 defined and used by L4 | 0 | [Coordinates](../knowledge/coordinates.json). Test the five additional roles against new briefs before enabling automatic selection. |
| Visual perspectives | 20 | 20 defined and used by L4 | 0 | [Compositions](../knowledge/compositions.json). Check whether agents distinguish local change from a full state sequence. |
| Visual primitives | 80 | 80 rendered miniature specimens | 0 | [L2](../stylebook/primitives/index.html). Check [browser fallback](preview-type.md) in the target environment. |
| Micro-patterns | 50 | 50 rendered local relationships | 0 | [L3](../stylebook/micro/index.html). Check identity under permutation on unseen material. |
| Composition patterns | 30 | 30 illustrated, 20 with operational input gates | 0 | [L4](../stylebook/compositions/index.html). [Three require a comparison brief](body.md). The remaining 10 need positive and missing-input cases before ranking. |
| Figure recipes | 30 | 4 reviewed worked bundles and 26 proposed plans with editable sketches | 0 plans | [Plans](../stylebook/recipes/index.html) and [worked bundles](../README.md#worked-constructions). Three sketch families now have a separate placed variant. Seven short seeds excluded. |
| Deeply read reference figures | 100 | 114 source-inspected across 26 PDFs | 0 | [Readings](atlas.md). Verify eight audit-only sources and one tentative match if originals become available. |
| Agent Golden cases | 10 | 10 executed and locally reviewed | 0 | [Five synthetic drawings, four omissions and one public-data figure](../golden/README.md). Recheck omission decisions independently and run a matched comparison. |
| Complete visual Stylebook | 1 | 1 browsable working edition | 0 editions | [Offline HTML](../stylebook/index.html). Check narrow layouts and print with an external reader. Acceptance open. |

The [scene extension](scenes.md) makes three additional versioned applications searchable. One measured grouping primitive, four local uses and their embedded alternatives are listed separately from the original inventory. The original targets and 60-item baseline audit remain fixed. No application increments the count of owner-approved designs.

**Counts measure coverage.** A diagram can qualify as a documented design decision while its use in a research paper remains untested. Each ID counts once in its layer. Alias tags, alternate colors, lettered subpanels, named variants, cross-links, audits without a viewed source and repeated exports add zero. A projection glyph and a composition using a projection have different scientific jobs. A drawing in the Golden set contributes no extra recipe count. Full designs accepted by the owner remain at zero. The owner liked the habitat colors and graphical elements. The new lettering, individual figures and package await judgment.

## Visual scope after d1453d1

The [baseline audit](../knowledge/maturity.json) compares each intended reading with the visible marks. Of 30 L4 entries, 13 show a local relation and 17 carry a narrow candidate argument. Of the 30 L5 entries, five were local, 21 were candidate sketches and four had placed proofs. Use the [illustrated audit](../stylebook/studies/audit.html) for the specific gaps. Those labels stay attached to the baseline.

[Four new studies](../stylebook/studies/index.html) add separately reviewed applications to error geometry, tensor slicing, field location and typed flow. Three develop existing L5 sketches and one adapts the earlier residual example to the error-geometry sketch. This leaves 23 of the 26 proposed plans without a full variant. Their simple uses remain available. For example, the confusion example still needs the actual ambiguous crops and the stability example needs a visible alternating sample. A narrow comparison can remain concise.

The [new task](../research/spot-registration/README.md) is an authored transfer exercise. It adds no independent Golden run. Version edges, local feedback and [reviewed checksums](../knowledge/placements.json) preserve the evidence boundary.

## Five layers in use

| Layer | Unit and boundary | Example |
|---|---|---|
| L1 Design Tokens | [Resolved settings](../knowledge/design.json) for color, type, scale, stroke, fill and spacing | Carry a reference color across a change of state. |
| L2 Visual Primitives | [Objects](../knowledge/primitives.json) with an input and invariant | Draw an indexed cell with explicit row and column labels. |
| L3 Micro-patterns | [Local relationships](../knowledge/micro.json) linking objects | Follow one matrix cell to an edge using the same indices. |
| L4 Composition Patterns | [Complete reading paths](../knowledge/compositions.json) with suggested L3 links | Put the matrix and graph in correspondence to expose direction. |
| L5 Figure Recipes | [Adaptive plans](../knowledge/applications.json) and the four worked bundles | Choose the port-direction plan when sender and receiver order differ. Recheck the conventions and values. |

[Portfolio reasoning](../portfolio/decisions.md) sits above L5. Paper roles, perspectives and the atlas index knowledge across these levels. The original [component contracts](../knowledge/components.json) still govern eligibility. Their IDs map to L2 (sample, matrix, operation, field, weights, edges) or L3 (mapping, term, zoom, states, contrast). Every [operational pattern](../knowledge/patterns.json) shares an ID with one L4 plan. A proposed L5 plan points to one primary L4 plan. Other possibilities live in its variant notes.

Try the following path. Inspect the original SVGs at each step. The [pointer run](../golden/pointer/review.md) tests a related calculation with its own input order.

```sh
python3 scripts/find.py --layer L5 --query port-direction --json
python3 scripts/find.py --layer L4 --query indexed-coupling
python3 scripts/find.py --layer L3 --query node-to-cell
python3 scripts/find.py --layer L2 --query matrix
python3 scripts/find.py --layer L1 --query manuscript
python3 scripts/find.py --layer atlas --query "attention map"
python3 scripts/find.py --task golden/pointer/brief.json
```

## Promotion and evidence

Discovery can begin with an audit, the Survey, a paper index or a new task. Inspect the exact version, image and caption. Deduplicate on paper, version, figure and the relationship already covered. Keep a changed version linked to its predecessor. Save observed marks separately from interpretation. Compare the adaptation with the existing library, including a case where transfer fails. Record an original sketch or an explicit artwork license. Promote a proposed plan to reviewed only with a complete reproducible bundle, a placement check and a recorded review. Require a scoped owner decision for acceptance. Review new evidence before propagating a lesson and keep case-specific adjustments local. No recurring collection or publication is enabled.

The [coverage transfer](../research/coverage-spread/README.md) adds a reviewed variant of an existing plan. The [three paper maps](paper-roles.md) record paper-level responsibilities separately from individual atlas entries. Neither changes the baseline maturity audit.

The [published ablation task](../research/seed-sensitivity/README.md) exercises secondary analysis of actual research data. The [Golden reviews](../golden/README.md) include a separate agent check of five synthetic drawings. Source-level and independent agent checks cannot substitute for author review, physical print or a blind comparison. The [pilot](../evals/pilot.md) did not establish an improvement. Before making an efficacy claim, assign the same authorized materials, time, tools and output budgets to independent runs with and without the library. Preserve unsuccessful runs, blind the comparison and retain disagreement. Do not use the current artist's revisions as an untreated arm.
