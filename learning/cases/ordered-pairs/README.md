# Follow a pair through a shared transform

[Source, Fig. 1, PDF p. 2](https://arxiv.org/pdf/1506.00327v1#page=2) · [Study](study.json) · [Bare application](probe/figure.pdf) · [Caption](probe/caption.txt)

**For orientation**, let the reader follow one signal to a single intermediate representation and branch from there. A second arrow starting at the first output would incorrectly make the operations sequential. **For a local comparison**, select a pair of inputs, carry the two addresses to each image and reverse them. Keep the image square and its scale fixed. If a single number exhausts the question, a formula may suffice.

**What changed.** A1 gave both full fields most of the space. A3 already followed times 40 and 80 but pushed results to a small right column. B1 kept the fork, B3 used transpose identities. B2 moved the selected pair between the fields. Two marks travel from a curve to an ordered address. The middle key explains which mark selects the row. This borrows the local probes from [the rim](../../../scenes/rim/relief.md) without its surface height. The price is a shallow waveform and rings covering neighboring pixels. It was the reader's choice for inspecting an entry. The source fork remains clearer for the page's overview. C1 preserves this organization. C2 adds a signed scale whose position below the trace is ambiguous. C3 gives the transpose identities alongside the outputs.

**Evidence.** The [problem](problem.md) and [data](data.json) use 160 interpolated signal values after a five-point smoothing step and rescaling to [−1,1]. All samples enter the two square fields. Radius is index divided by length. The arccosine angle stays in [0,π]. The synthetic summation field uses cos of the angle sum. The difference field uses sin of the row angle minus the column angle. For (73,120) and (120,73) the first stays near −0.648 and the second changes from −0.762 to +0.762. The source illustration of Fish has a full-turn trace. Reproducing that appearance would require an additional convention. Do not infer that convention or an error in published results from the graphic. The [source study](../../runs/2026-12-22-reading.md) distinguishes the example and the equations.

## A different question

Does exchanging two sites on a filament change alignment or the direction of rotation? Use the unranked catalog to compare one shared input and repeated addresses with surface responses and channel reduction. The [brief](probe/brief.json) contains 40 synthetic planar tangents in order. They already have directions. No polar conversion or image reduction is needed. The artist selects positions at zero-based indices floor(N/4) and floor(3N/4), without optimizing contrast. Under the declared row-first right-handed convention, sites 11 and 31 give a dot product of 0.39143 and determinant of −0.92021. The reverse gives 0.39143 and +0.92021. Two aligned fields preserve the surrounding structure. An unknown handedness blocks this rendering, even if an unsigned view alone would remain valid. The compact layout supports 4 to 128 sites. Nearly parallel samples can yield a weak contrast. Check the marked values before choosing a takeaway.

![Synthetic row-first products](probe/figure.png)

```sh
p=learning/cases/ordered-pairs/probe
python3 scripts/find.py --query 'Which measurements change when two local directions trade places?'
python3 scripts/find.py --query 'What changes when I exchange the sites?' --inspect ordered-pairs --inspect surface-first
python3 scripts/find.py --query 'Where is the common input?' --source-notes --inspect angular-encoding
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/transfer.py "$p/brief.json" --out "$(mktemp -d)/proof"
python3 scripts/find.py --task "$p/missing.json" --json
```
