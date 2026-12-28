# What survives when only one side of a comparison is pooled?

[Teed and Deng, RAFT, Fig. 2, PDF p. 6, arXiv v3](https://arxiv.org/pdf/2003.12039v3#page=6) · Method. [Checkpoint 30](../../runs/2026-12-29-01.md) · [Design and review evidence](study.json) · [Transfer](probe/brief.json).

## What the author shows

**Observation.** The first photograph is natural in color. A fan of lines reaches a muted second image. Three equal rectangles follow. The same black points sit inside progressively larger gold, green and blue partitions. These colors separate levels. They do not indicate measured response. The embedded form includes both image identifiers and tensor dimensions. The caption is separate. Source artwork stays with the authors.

**Paper.** Equation (1) defines a dot product per pair. In §3.2 only the target axes are pooled. Fix an image-one site and examine its response over image two. Repeat this for every source site. The caption also mentions maps per image-two pixel. The equation and reduction axes remove that ambiguity. Use explicit side lengths 1, 2, 4 and 8 to avoid confusing a level number with a pooling exponent. Only the first three appear in the diagram.

**Interpretation.** The photograph makes the task legible before the tensor notation. Fixed dots show which positions contribute to the same group. Removing them leaves a series of rectangles with little explanation of how one score arises. Their presence can also suggest that every fine score remains available at coarse resolution. If the reader needs one calculation, expend space on the actual input block and its single mean. If the reader needs to track a pyramid, separate the two roles of scale. A second spatial dimension can encode a count only when explicitly identified.

## Three readings after disclosure

The data are deterministic. The boat moves five feature steps right and one up. A Gaussian component and two periodic components form synthetic descriptors. They are independent of the rendered RGB values. The generator computes all 147,456 dot products and writes the source (8, 8) slice and its disjoint block means. It uses no training, randomness or performance evidence.

1. C1 follows the original fan and three partitions. The frames are original illustrations. All 384 target sites are drawn rather than using the paper's sparser illustrative lattice. The rays illustrate selected pairings. Tuple notation separates the two fixed axes after the draft's dimension labels nearly touched. Small fractions and dense dots still cost legibility.
2. C2 changes only the dot convention. One dot per output makes resolution loss clear but can imply picking the central sample. Keep C1 for block membership.
3. C3 trades the intermediate levels for one numeric score field. The white outline tracks rows 4–7, columns 12–15, counted from zero. Their mean is 0.518327. The peak attracts attention before the operation.

C1 is the reproduction choice. Neither anonymous reader chose it over all the alternatives for the method passage. Use the source as the compact contextual reference. Retain A3 for the local calculation or B2 for a self-contained four-level account. No source images are distributed.

## From the visual idea to a different measurement

[Which identities stay separate when scan positions are combined?](probe/brief.json) The candidate uses the existing method transformation plan. Eight library spectra score sixteen ordered stations. Normalize each spectrum separately and compute all cosine similarities first. Then group consecutive sites from the first station. The row indices and full survey span stay fixed. The columns widen. A narrow peak can fade while its reference remains present. The matrices are the scientific objects. No decorative vector strips or independent per-panel normalization are needed.

![Synthetic spectra compared to a transect at three aggregation widths](probe/figure.png)

The [selection receipt](probe/selection.json) records unchanged composition scores. Before integration, the eligible plan lacked a concrete rendering. The binding now requires complete, nonnegative spectra with positive norms, one common sampling step, three divisible block sizes starting at one, and disjoint means over sites alone. The renderer supports 3–10 references and 6–32 samples. Its first proof put adjacent end ticks too close. Wider gaps and explicit site labels separate them. [Pooling both sets](probe/missing.json) invalidates this view. Show both partitions if the reference identities change. A lookup of one detector value cannot justify all-pairs pooling.

The [unranked discovery exercise](lookups.json) records three phrasings and two rejected analogies. This is an exposed implementation exercise. It has no weight as a new independent test.

## Rebuild

From the repository root, with the configured paper fonts, Matplotlib, NumPy, Pillow and LaTeX available, run the following commands. The two TeX files change the main caption only. This source has no separate subcaptions.

```sh
p=learning/cases/fixed-references
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$p"/placement.tex "$p"/revised.tex "$work/art/"
cp "$p"/interval-marks/drill.py "$p"/interval-marks/sweep.json "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py && python3 drill.py && pdflatex -halt-on-error placement.tex && pdflatex -halt-on-error revised.tex)
python3 scripts/find.py --query 'Which fingerprints stay distinct if I bin matches across the shoreline?' --inspect fixed-references --inspect inverse-address --inspect tile-support
python3 scripts/find.py --query 'What stays separate when I group measurements along a line?' --inspect fixed-references --source-notes
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/transfer"
python3 scripts/find.py --task "$p/probe/missing.json" --json
```

## Separate line exercise

[Rafailov et al., DPO, Fig. 3 left, p. 8, arXiv v1](https://arxiv.org/pdf/2305.18290v1#page=8). The original uses three sampled positions, a horizontal parity line and capped intervals. The paper's question concerns temperature at fixed evaluation conditions. Its neighboring panel follows training instead. Both have independent artwork, internal titles and one external caption.

The [synthetic sweep](interval-marks/sweep.json) keeps a narrow crossing, four series and overlapping illustrative intervals. Both versions use the same limits, 198 × 148.5 pt placement, 1.05 pt curves, 0.69 pt whiskers and a 7 pt legend. Only the 2.6 pt center marker and matching legend glyph change. At 0.70 the means differ by 0.006, less than a point at this placement. The dot centers mask that separation. Keep the caps alone here. The first lower-right key covered one interval, so both controls use an exterior key at the cost of plot height. This is a placement-specific check. No confidence level or empirical comparison is implied.
