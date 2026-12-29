# Which distinct local windows contribute to one global classification decision?

[Convolutional Neural Networks for Sentence Classification · Fig. 1 · PDF p. 2](https://arxiv.org/pdf/1408.5882v2#page=2) · Method. Two offset planes lead to several maps with different valid lengths. Their reduction yields a short vector and a smaller output. Three colored outlines show the same filter at different positions. Dotted edges connect windows to responses. The oblique vector changes the shape of the representation after pooling. Words occupy rows. Brackets assign embedded descriptions to whole stages. The caption and numbered equations are separate. The original stays with the authors. Redistribution rights were not established.

## What changed after looking

A2 aligns the response with the input word and names the value. Finding a near tie across adjacent horizontal strips takes effort. The unaided horizontal stems required a mental transpose. After inspecting E48, I kept one column per response field with a common scale and put the actual reduction directly beneath it. E19 and E10 motivated the registration and boundary details.

The reader kept B2. A common scale and directly aligned reduction transfer from E48. Averaging over area does not. At the classifier, distinguish response height from signed contribution. The placement caption makes that distinction explicit. Original widths and image planes clarify architecture. The synthetic C2 trace singles out one window, leaving other operations to the manuscript. See the [frozen alternatives, costs, masking checks and unranked retrieval](study.json). A separate model reader saw six graphics in random order before reading the source page and synthetic data. Prior familiarity is possible. All 26 responses and the 0.648901 positive probability agree. The highest activation contributes about minus 0.834 to the positive logit margin.

## When to use this lesson

Keep candidate positions registered with their input windows. Trace one winner for each filter and carry all winners to the real readout. Full ordered input, kernel definitions, stride, padding, activation, distinct maxima, coefficients and a decision threshold. Keep the two response scales shared. Give each maximum one small mark and carry its coefficient outside the data frame.

A peak alone has no class polarity. A single global maximum, tied winners or overlapping windows need a different explanation. For a reader asking which phrase won, label the winning spans directly. Retain the full response field when alternatives are close.

## Application

![Synthetic vibration inspection. Two separate response maxima determine one threshold decision.](probe/figure.png)

[Brief](probe/brief.json) · [Before and after](probe/selection.json) · [Caption](probe/caption.txt) · [PDF](probe/figure.pdf) · [SVG](probe/figure.svg). Run from the repository root.

```sh
python3 scripts/find.py --task learning/cases/peak-route/probe/brief.json --json
python3 scripts/transfer.py learning/cases/peak-route/probe/brief.json --out "$(mktemp -d)/figure"
```

Replace `brief.json` with [the incomplete or incompatible request](probe/missing.json) to check the withholding path.

## Rebuild the three post-reveal alternatives

Use the [synthetic task](problem.md) and the current academic appearance packet. The [data generator](generate.py) and [drawings](draw.py) do not require the source artwork. [Placement](placement.tex) is an article proof. The captions remain manuscript objects. The first option studies the source layout. The other options deliberately vary the reading task or amount of internal labeling.

```sh
out=$(mktemp -d)/study
python3 scripts/first_draw.py "$out"
cp learning/cases/peak-route/generate.py learning/cases/peak-route/draw.py learning/cases/peak-route/*.tex "$out/"
(cd "$out" && python3 generate.py && SOURCE_DATE_EPOCH=0 python3 draw.py && pdflatex -interaction=batchmode -halt-on-error placement.tex)
```

[Study and limitations](../../runs/2026-12-29-02.md). All demonstrations are synthetic. The reader reports are model judgments. No author endorsement, human experiment or paper performance claim.
