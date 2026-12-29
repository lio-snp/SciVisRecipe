# Small contrasts that change a figure choice

The three examples below use constructed inputs and the second source-informed layout in each directory. Each directory also renders two alternatives. The source studies come after the independent choices in the [five-problem comparison](../../runs/2026-12-29-03.md). These examples are available for inspection. They are neither blind controls nor approved visual defaults.

## Same moments, different geometry

![Registered small multiples showing a pair of rings and perpendicular bands](calibration/preview.png)

[Matejka and Fitzmaurice, Fig. 1, p. 1](https://www.justinmatejka.com/publication/same-stats/same-stats.pdf#page=1) suggests reading distributions before their shared statistics. Find H and I, then F and L. A repeated circle can reveal a common center or look like a second ring. Use equal physical units for each direction. [Problem](calibration/problem.md) · [Placement decisions](calibration/notes.md)

## A tie between two reversals

![Conditional choices, signed difference and number of eligible trials aligned by class](recognition/preview.png)

[Geirhos et al., Fig. 12, p. 21](https://arxiv.org/pdf/1811.12231v3#page=21) aligns observers by category. [Fig. 4, p. 6](https://arxiv.org/pdf/1811.12231v3#page=6) explains the conditional measure. Compare the same category across absolute levels, signed changes and eligibility. Use fewer columns when the denominator is fixed and the only question is the sign. Colors and shapes identify groups here. Check that the shared key still works in gray. [Problem](recognition/problem.md) · [Placement decisions](recognition/notes.md)

## Reappearance after an interruption

![Separate forecasts on registered, synthetic particle images with space for excursions beyond the edge](tracking/preview.png)

[Harley et al., Fig. 4, p. 14](https://arxiv.org/pdf/2204.04153v2#page=14) separates tracks by method against a common view. The synthetic example leaves room for an estimate outside the field of view. Trace S across the upper edge and back. Positions during the interruption are estimates. [Problem](tracking/problem.md) · [Placement decisions](tracking/notes.md)

## Try the examples

From the repository root, use the first-draw environment and LaTeX. The scripts write three editable SVGs, PDFs and PNGs under each temporary output directory. Each placement uses the second PDF and supplies its caption outside the artwork. Fonts and renderer versions can affect pixel identity.

```sh
out=$(mktemp -d)
for name in calibration recognition tracking; do
    demo="learning/cases/reading-contrasts/$name"
    work="$out/$name"
    python3 scripts/first_draw.py "$work"
    cp "$demo/generate.py" "$demo/draw.py" "$demo/placement.tex" "$work/"
    (cd "$work" && python3 generate.py && python3 draw.py && pdflatex -interaction=batchmode -halt-on-error placement.tex)
done
```

Start from the scientific problem, write down the difficult pair and choose relevant observations from the unranked list. The following example opens a record explicitly after discovery. Use `moment-planes`, `conditional-cues` or `reacquired-point` to inspect the other sources. The paper links identify what was read. The repository contains only original synthetic material for these exercises.

```sh
q=$(cat learning/cases/reading-contrasts/tracking/problem.md)
python3 scripts/find.py --query "$q"
python3 scripts/find.py --query "$q" --inspect joint-futures
python3 scripts/find.py --query "$q" --source-notes --inspect reacquired-point
```
