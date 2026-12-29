# What moved and what was replaced when one field underwent independent interventions?

[SpecAugment: A Simple Data Augmentation Method for Automatic Speech Recognition · Fig. 1 · PDF p. 2](https://arxiv.org/pdf/1904.08779v1#page=2) · Method. Four vertically aligned, nearly wordless full-width strips repeat one acoustic signal. A deformation changes the spacing of ridges, then two independent replacements have perpendicular support. One intensity map makes the background texture and the constant-filled spans comparable. The blank gutters keep masks apart without adding arrows. All four images contain only the field. The manuscript identifies their order and meaning. The original stays with the authors. Redistribution rights were not established.

## What changed after looking

A1 maps four source positions to their outputs with arrows. A constant mask and a true value of zero have the same color. Before retrieval the plan was a full-width stack with an undirected registration cue. E47 suggested checking one exact reverse read. Option two tested its side-by-side path and matched rings. Option three turns the pair vertically to make both frame addresses visible on a common horizontal scale, with one address arrow and no marks on the signal. The two mask checks retain E19's coordinate discipline.

E47 supplied the reverse lookup in B2 and B3. It is valid for one address. The reader preferred A1 for the moving pattern. Choose C1 only beside the row descriptions, or add row names for standalone reading. The original has no embedded type. Only the manuscript assigns row order. Synthetic structure, intervention areas and intensity distribution differ. See the [frozen alternatives, costs, masking checks and unranked retrieval](study.json). A separate model reader saw six graphics in random order before reading the source page and synthetic data. Prior familiarity is possible. All edits independently start from the same 64 by 384 array. Read output 250 at input 194. Bands 23 to 33 and frames 149 to 198 are set to zero in separate variants.

## When to use this lesson

Show the entire base once. Register each independent variant to that base with fixed limits and a common extent. Distinguish moved structure from replacement. A shared source array, known monotone read map, support convention, explicit replacement value and a common scale. Align thin rasters on one clock. Give labels to rows when order is ambiguous, keep them external when the caption suffices.

An altered field alone cannot establish an improvement in recognition. Never show cumulative transformations as independent, or zero replacement as missing measurement. For a precise correspondence label one source and destination. For quantitative change add a signed difference scale. Keep masks separate from the values.

## Application

![Synthetic line scan. An interpolated displacement moves a ridge, while replacement removes five columns of the original.](probe/figure.png)

[Brief](probe/brief.json) · [Before and after](probe/selection.json) · [Caption](probe/caption.txt) · [PDF](probe/figure.pdf) · [SVG](probe/figure.svg). Run from the repository root.

```sh
python3 scripts/find.py --task learning/cases/field-interventions/probe/brief.json --json
python3 scripts/transfer.py learning/cases/field-interventions/probe/brief.json --out "$(mktemp -d)/figure"
```

Replace `brief.json` with [the incomplete or incompatible request](probe/missing.json) to check the withholding path.

## Rebuild the three post-reveal alternatives

Use the [synthetic task](problem.md) and the current academic appearance packet. The [data generator](generate.py) and [drawings](draw.py) do not require the source artwork. [Placement](placement.tex) is an article proof. The captions remain manuscript objects. The first option studies the source layout. The other options deliberately vary the reading task or amount of internal labeling.

```sh
out=$(mktemp -d)/study
python3 scripts/first_draw.py "$out"
cp learning/cases/field-interventions/generate.py learning/cases/field-interventions/draw.py learning/cases/field-interventions/*.tex "$out/"
(cd "$out" && python3 generate.py && SOURCE_DATE_EPOCH=0 python3 draw.py && pdflatex -interaction=batchmode -halt-on-error placement.tex)
```

[Study and limitations](../../runs/2026-12-29-02.md). All demonstrations are synthetic. The reader reports are model judgments. No author endorsement, human experiment or paper performance claim.
