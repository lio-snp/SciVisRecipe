# Which draw repeats?

[Original page](https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf#page=5) · [Checkpoint](../../runs/2026-12-21-01.md) · [Problem](problem.md) · [Synthetic data](data.json) · [Frozen evidence](study.json)

## Read the boundary as part of the law

Blei, Ng and Jordan, *Latent Dirichlet Allocation*, JMLR 3 (2003), Fig. 1, p. 997. Follow the horizontal path. The first boundary admits a new mixture. The second admits a new assignment and word. The same mixture feeds every position in a document. Another input from above reaches only the observed word. The source caption explains repetition. Equation (4) supplies a document-specific length. The prose contrasts a single cluster choice per document.

**Counterfactual.** Move the topic outside the inner repeat. Now a document could still emit many different words, but the topic could no longer change within it. Moving the mixture inside instead would lose its shared identity. Draw each proposed boundary through the dependency structure mentally before adding labels. Check where each label lands after rendering.

**Context.** With the derivation already on the page, leave local probability laws in the manuscript. In a standalone teaching figure a short law by each node and explicit fixed inputs can be worth the extra ink. If the question is about a particular realization, expand two assignments. In the hand-built first document the probability of topic 2 together with sun at position 2 is 0.35 × 0.60 = 0.21 conditional on the mixture and matrix. The marginal probability of sun is 0.275. Road is possible under either topic. The second document draws the same topic twice. Repetition need not imply change.

## Try an unrelated input

Can the same recording contain sounds from different sources despite a common mixture? Inspect the unranked questions before requesting precedents. The requests below replay a deliberate choice. Reuse the two boundaries only if the new evidence actually describes both levels. The other candidate, a sensor with an approximate inverse, needs a return path that this task lacks.

~~~sh
p=learning/cases/nested-draws/probe
python3 scripts/find.py --query "Does using a common recipe force every event in a batch to have the same origin?"
python3 scripts/find.py --query "What changes between sounds in one recording?" --inspect nested-draws --inspect shared-latent
python3 scripts/find.py --query "What changes between sounds in one recording?" --source-notes --inspect lda-scope --inspect aevb-plate
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/transfer.py "$p/brief.json" --out "$(mktemp -d)/proof"
python3 scripts/find.py --task "$p/missing.json" --json
~~~

![Two synthetic recordings under one sensor law](probe/figure.png)

[External caption](probe/caption.txt) · [Input](probe/brief.json) · [Counterexample](probe/missing.json) · [Selection](probe/selection.json) · [Resolved proof](probe/resolved.json) · [PDF](probe/figure.pdf) · [SVG](probe/figure.svg) · [Editable renderer](../../../scripts/transfer.py)

Two recordings contain three and two events. Counts are conditioned on. This synthetic structural example needs no fitted model, numeric outcome or seed. The first draft used an unnecessary ellipsis for two groups. The reviewed proof writes both indices. Fixed inputs are bare symbols. A single diagonal connects the sensor matrix to the shaded class. The separate caption identifies each variable. A fixed source within a recording fails the binding, even with the same generic composition score. Correlated events, posterior updates, different sensor matrices and observed research data need separate review.

The new check uses structured evidence supplied by the caller. An agent chooses what to inspect. Neither a wording change nor a paper name supplies a missing scientific assumption. No general ranking, personal preference or visual quality score changed.
