# Sparse pooling on a sensor network · figure decisions

Planning exercise on the [synthetic draft](draft.md).
Proposed views have no acceptance or transfer rating.

## Shared notation

- Sensors 1, 2, 3 in that order. Label sensor 2 with the same ring in every view.
- B has region rows and sensor columns. Preserve the 2 by 3 orientation.
- x is the sensor vector and y is the regional vector. δ changes only x₂.
- Sensor 2 uses blue and a ring. Regions use text IDs. Do not recolor measured intensities.

## Propose · shared-input · method

One sensor contributes to both regional averages.

Reader prior — The regions could pool disjoint sensors.

Gap — Which connections make the two regions share a reading?

Evidence — synthetic, draft.md, Method, B and x.

History · sensor-pooling@1 · style fit — The three demonstrations still feel too regular for the intended research style. Keep the correctness checks. Do not treat these examples as style targets or forbid symmetry.

History · sensor-pooling@1 · paper typography — For paper figures prefer regular local labels over repeated heavy sentences and gray second lines. Retain useful identifiers, meaningful stage headings and standalone takeaways.

**indexed-coupling** — Highlight an indexed entry and follow its two indices into the corresponding link or observable pattern.

Read architecture / indexed_pair in this order — named rows and columns → selected entries → corresponding links.

Pair the two nonzero cells B₁₂ and B₂₂ with the two links from sensor 2. Keep both rows visible and write ½ on each link. The incidence pattern is the question. A zoom of one multiplication would hide the shared column.

- user-ref-04 · matrix — Expose a selected relation inside an indexed array. Name axis order, shape, units and slice. Preserve signed versus unsigned scales. Distinguish masked entries from zero.
- user-ref-04 · mapping — Recover a source object after a change of representation. Carry indices through permutations. Show one-to-many links explicitly. Use an unheaded leader for identity.
- user-ref-05 · term — Which entries of B weight that reading? Use the paper's symbol and sign. A term must identify a particular object, edge, state or region with the same units.
- Omit operation — already covered or known.
- Omit sample — missing inputs.
- Alternative (geometric) — Bind the operand and the changed output to the term responsible for that change.
- Alternative (multiscale) — Expand the selected transformation at its parent location. Return each output to its named destination.
- Alternative (information flow) — Trace directed dependencies between ports. Distinguish supervision if present.

Show index permutations explicitly. A nonzero entry alone does not establish influence.

## Propose · propagation · theory

A change δ at sensor 2 adds δ/2 to each regional output.

Reader prior — Sharing alone does not specify the magnitude.

Gap — How does a perturbation propagate to the two outputs?

Evidence — theoretical_result, draft.md, Method, perturbation identity.

**operator-map** — Bind the operand and the changed output to the term responsible for that change.

Read theory / equation_map in this order — object → operator → result.

Carry the sensor ring from the network to δe₂. Bind the second column of B to the two equal increments (δ/2, δ/2). Omit the unchanged readings and refer back to the network for topology.

- user-ref-02 · operation — Make the transformation visible at its interface. Match dimensions and units at each port. Draw shared parameters once or key every reuse. Distinguish repeated calls from independent weights.
- user-ref-05 · term — Explain one symbol by pointing to its operand or action. Use the paper's symbol and sign. A term must identify a particular object, edge, state or region with the same units.

Separate an algebraic action from its empirical consequences.

## Keep · averages · experiment

The example produces outputs 3 and 6.

Reader prior — The averages might agree.

Gap — What are the two regional averages?

Evidence — synthetic, draft.md, Method, B and x.

Refer to Figure A. Gap already covered.

## Reuse · recap · analysis

Both rows use the same sensor.

Reader prior — The reader knows the pooling rule.

Gap — Which connections make the two regions share a reading?

Evidence — synthetic, draft.md, Method, B and x.

Refer to shared-input. Same gap, evidence, relation and objects.

## Defer · outage-effect · analysis

Removing an edge might improve outage robustness.

Reader prior — A shared edge could also provide redundancy.

Gap — What changes under the edge intervention?

Evidence — hypothesis, draft.md, Results and questions, final sentence.

No eligible composition. Resolve the listed gaps or narrow the claim.
- matched-intervention — unsupported evidence type, causal_model, intervention, matched_conditions, target
