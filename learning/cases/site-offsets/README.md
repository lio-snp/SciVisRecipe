# What changes when nine sites can move independently?

[Dai et al., Deformable Convolutional Networks, v1, p. 2, Figure 1](https://arxiv.org/pdf/1703.06211v1#page=2) poses a geometric problem before Figure 2 shows where the offsets come from. I inspected the four Forms in the left column. The letters below them belong to page text. Keep each field separately exportable. No permission to redistribute the original is assumed.

## What changed

A2 links one corner through all four neighborhoods. B3 follows the same three indices. The fixed, scaled and tilted rows are straight, the unconstrained row bends. A single site could never show this loss of alignment. E07 (index correspondence) and E03 (symmetry) contributed reasoning alone. The only opened historical picture, E37, offers simultaneous positions on trajectories. There is no clock here. [Frozen choices and withheld alternatives](study.json) distinguish that rejection from a missed retrieval.

The independent model reader preferred A for introducing one shift, then C1 for explaining the whole operation after seeing the question. I retain C1. The paper leaves each former location behind the new sample, which both mesh solutions fail to do for all nine sites. C2 shows the bent row without the full neighborhood. C3 shows only a corner and the center. C1 reduces grid weight and suppresses the shortest arrowhead after review. Its center shift is still hard to measure. Use the coordinates for exact lookup.

**External caption.** The synthetic fields show fixed sites, free offsets, unequal scaling and a separate scaling with rotation. The green reference stays registered to the blue samples. Each example uses the same spatial unit. Neither time nor performance is encoded.

Use the four separate C1 exports with the host template as in [placement.tex](placement.tex). The numbered letters and prose live there. The strip is for comparison. The synthetic generator uses explicit positions and a 32-degree rotation, with no random draws.

## A different problem

[Which stars move together?](probe/brief.json) One alternative adds the same offset to each point. The other multiplies each coordinate by 0.092 times its squared radius to obtain its offset. The origin remains stationary only in the second case. [Rendered comparison](probe/figure.pdf) uses rings instead of a background lattice. [Removing one endpoint](probe/missing.json) must block the drawing. For crowded sites or intersecting links check identities at final size. If only distributions are known, show distributions.

## Replay

Start at the repository root. The [selection record](probe/selection.json) compares the same brief at baseline and after binding. The eligible composition and score stayed fixed. These are in-session synthetic exercises. No external validation or author acceptance.

```sh
p=learning/cases/site-offsets
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py)
cmp "$p/data.json" "$work/art/data.json"
python3 scripts/find.py --query 'Where does a shift affect all nine stars equally?' --inspect site-offsets
python3 scripts/find.py --query 'Where does a shift affect all nine stars equally?' --source-notes --inspect dcn-sampling
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/transfer"
python3 scripts/find.py --task "$p/probe/missing.json" --json
```

The editable reconstruction writes three clean PNG, PDF and SVG sets under `art/options`. Keep captions in the host document. The reusable transfer comes from the structured entry point. Only that reviewed illustration is available as a visual precedent.
