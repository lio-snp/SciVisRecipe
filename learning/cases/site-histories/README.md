# Which sites agree without a direct connection?

[Graph WaveNet, arXiv v1, Fig. 1, PDF p. 1](https://arxiv.org/pdf/1906.00121v1#page=1) places an entire waveform inside each vertex. The caption asks how to model dynamic features given the graph. The introduction distinguishes observed connectivity from dependencies the graph can miss. The drawing has no lettering. We located the standalone form at (360.899, 484.729, 512.103, 576.000) in PDF points. No scale or meaning for different disk sizes and fills was verified. Source art stays outside this repository.

## What changed after looking

Both independent designers already nested traces inside nodes. A1's numbers made the three inputs of site 6 easy to name. Sites 4 and 8 have opposing overall trends, with exceptions such as a joint rise from 7 to 8. The anonymous reader kept A1 after seeing its caption. B1 clarifies the time range but asks the reader to count tiny segments to check a change from 1 to 2. Its midpoint line marks 6. E07 (cycle folding) lacked a periodic premise. E22 (translation sweep) gave B2 a common axis that squeezed the curves. E36 (group update) gave B3 a convergence point at the expense of the outgoing paths. The final B layout predates retrieval.

The paper needed a general picture of a graph signal. Exact times, site numbers and the selected pair belong only to the more specific synthetic exercise. C1 reconstructs that general picture with curved arrows and illustrative fills. Its unequal disks rescale the waveforms. An inverted initial layout clipped a disk. Two passes corrected orientation, clearance and curvature. C2 keeps equal scales without category colors, our choice among the C options. C3 highlights the contrasting pair but separates them. With only a short arrow hidden in B1 a branch disappears while all nine histories remain. That diagnostic was added after reveal.

[Brief](problem.md) · [Deterministic synthetic input](data.json) · [Frozen choices and review](study.json). The generator samples a sinusoid and a cosine at thirteen instants per site, rounded to three decimals. No random seed or measured outcomes. No lettering in C. Explain the supplied directions and illustrative encodings in an external caption.

## Transfer to vibration monitoring

![Five stations with shared time and amplitude scales](probe/figure.png)

A and C match, with a peak at second 2. They are linked only through B, whose own peak occurs at second 6. Pulse timing alone cannot create a direct connection. The drawing requires a junction with two incoming and two outgoing neighbors. It preserves the supplied clock, including unequal intervals. The thin horizontal marks use a common minimum. The placement supports three to 32 samples and one-character identifiers. It does not estimate similarity or learn adjacency. The [incomplete control](probe/missing.json) lacks one C reading.

## Replay

Start at the repository root. The [selection record](probe/selection.json) compares the same brief at baseline and after binding. The eligible composition and score stayed fixed. These are in-session synthetic exercises. No external validation or author acceptance.

```sh
p=learning/cases/site-histories
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py)
cmp "$p/data.json" "$work/art/data.json"
python3 scripts/find.py --query 'Can separated sensors agree despite a missing direct route?' --inspect site-histories
python3 scripts/find.py --query 'Can separated sensors agree despite a missing direct route?' --source-notes --inspect gwn-node-traces
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/transfer"
python3 scripts/find.py --task "$p/probe/missing.json" --json
```

The editable reconstruction writes three clean PNG, PDF and SVG sets under `art/options`. Keep captions in the host document. The reusable transfer comes from the structured entry point. Only that reviewed illustration is available as a visual precedent.
