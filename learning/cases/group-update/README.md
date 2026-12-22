# Where do signed contributions first meet?

[Schlichtkrull et al., Fig. 2, p. 3](https://arxiv.org/pdf/1703.06103v4#page=3) · [Study](study.json) · [Application](probe/figure.pdf) · [External caption](probe/caption.txt)

**Observation.** The right miniatures record which way original edges point. The left branches all converge on one update, including outgoing neighbors. The red state takes its own route. Blue and green encode input and transformed states. The authors describe a normalized sum. [Equation 2](https://arxiv.org/pdf/1703.06103v4#page=2) permits other normalizers. The example here chooses the size of each neighborhood.

**Correction.** A2 and B2 independently used an incidence fan over a computation. B retrieved five logical records in two rounds. The causal-path question prompted a trace from result back to every operand. No layout was supplied. Brackets make a four-member set count once. The old state bypasses the means. The reader liked A for arithmetic and B for one update, though the path from the old state is lengthy. C1 recovers the original overview and its compact vector metaphor. The repeated colored blocks stay in the historical exercise. C2 pairs two local graphs with named sets so each direction can be checked. C3 omits adjacency for a smaller calculation. The reader preferred the original for the general rule and B over C2 for this specific update.

**Construction.** [Ten neighbors](data.json) yield four means after type-specific maps, in order 2, −1.5, 1 and −0.5. Add 0.5 times the old state 2 and apply ReLU once. The resulting 2 happens to equal the old state. That coincidence is poor evidence for a drawing that labels only endpoints. The diagram uses the two represented relations only.

## A different question

[Two guilds](probe/brief.json) affect one patch. Preserve the group boundary until each mean has a coefficient. The local term 1.5 plus 2.4 and −2.8 gives 1.1 before the final floor. Changing the competitive coefficient to −2 exercises a negative total. There is no directional incidence evidence. Only the retained state and the two sets enter the transfer. A within-group floor, duplicate members or an incomplete partition would change the interpretation. Abstain.

```sh
p=learning/cases/group-update/probe
python3 scripts/find.py --query 'Can neighboring groups offset each other before saturation?' --inspect group-update --inspect nested-draws
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/transfer.py "$p/brief.json" --out /tmp/patch-reduction
python3 scripts/find.py --task "$p/missing.json" --json
```

The [receipt](probe/selection.json) records a deterministic two-group specialization of typed flow. Do not generalize the mean or zero floor to all graphs.
