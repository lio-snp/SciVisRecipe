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

## Test the operation separately

The [replay](../../runs/2026-12-29-03.md) had three important dissenting examples. The local alternatives below are the earlier selected **A**, **A** and **B-old**, respectively. Original synthetic data and complete candidate images were available. Each `contrast.py` renders a matched omission as well. The screen comparisons motivate a test, with no claim of human approval. The papers associated with two of the problems were withheld from the original designers.

| Inspect | Full drawing | Matched omission | Try it when |
| --- | --- | --- | --- |
| `local-change` | [Conditional shares](recognition/contrast.png) | [No local signs](recognition/control.png) | A tie could be mistaken for a missing second value. Check the operand order and the denominator. |
| `paired-readout` | [Resonance](resonance/contrast.png) | [No signed readout](resonance/control.png) | The figure has to support exact paired lookup as well as the shift. This original local example has no target paper. |
| `separate-at-time` | [Tracking](tracking/contrast.png) | [No sampled instant](tracking/control.png) | Paths overlap but time and path identity both matter. All three predictions leave the field at some point. Only S is outside at frame 12. |

Use the same clean work directory procedure as above, with `recognition`, `resonance` or `tracking`. Copy `generate.py` and `contrast.py`, then run them in that order. Outputs are `contrast` and `control` in PNG, PDF and SVG. The omission retains its location, scales, data and placement. In tracking the corresponding legend entry also disappears. Inspect the whole example before using a crop. Borrow the binding or comparison only when the new data support it.

### Change in a measurement or in a decision?

[Grouped by outcome](transition/contrast.png) · [Ordered by change](transition/control.png) · [Source and two placements](transition/contrast.py). Run `python3 scripts/first_draw.py "$work"` in an empty temporary directory as above. Copy the files `transition/{contrast.py,data.json}` there and run `python3 contrast.py` from that directory. Both exports have the same dimensions, units, values and endpoint labels. The control repeats the outcome at each row, since the group headings would no longer apply. This tests the grouping and its necessary labels together.

The two readers of the anonymous latency pair preferred the independent original here, even though both other readers preferred the borrowed labels within the history arm. Identify the three entrants, one exit and two persistent misses. A large improvement can miss the limit and an exact arrival qualifies. This is an original constructed example. Avoid sorting a time series or transect into outcome groups if adjacency carries the claim. The ordered task then needs the exact start and end of a run.

### One input, a sharp peak and a broad response

[Shared responses with guides](activation/contrast.png) · [Without guides](activation/control.png) · [Editable source](activation/contrast.py). Use the same instructions as for the transition example, copying `activation/{contrast.py,data.json}`. Identify the triplets 4–6 and 14–16. The position on the response axis is the start of a window, drawn under its center sample. The channel with the taller maximum has the lower average. Both use 22 discrete activations. Filling the traces suggests duration. No integral or causal explanation follows from the fill.

This is the independent A preferred for the vibration question. It became available for later work only after all eight designs were fixed. Both comparison views here share a scale. Removing the guides tests the input correspondence only. There was no separate blind test of this particular removal. Try two aligned plots if overlap hides a peak, and follow the guide to the correct response in each. The two strongest points need not be contemporaneous.

### An interruption is a relationship across two scales

[Aligned sequences](runs/contrast.png) · [Extra step outline](runs/control.png) · [Source](runs/contrast.py). Use the transition instructions with `runs/{data.json,contrast.py}`. Read the long and divided spans first. Look straight down from the gap to shift 11 and compare it with the same column above. A 90% value qualifies. An outline cannot establish continuity between observations. For a held state with known intervals it could be appropriate.

The alignment, lengths and labels were present before search. Two previous model readers preferred removing the borrowed step from the revised drawing. The deletion retains the arrangement. This comparison tests the outline only. The whole arrangement needs a separate transfer check.

### Carry an address through the operation

[Corresponding products](spatial/contrast.png) · [Same products in a row](spatial/control.png) · [Editable renderer](spatial/contrast.py) · [Constructed inputs](spatial/data.json) · [What the readers saw](../../runs/2026-12-29-05.md)

Both examples average the same four values. One shared gain scales every address. Follow P through its own multiplication and through the average. Check which product in the second map gives 7.5. When the computation preserves spatial identity, the intermediate expression can occupy its actual address. Compare the same four labeled products on a line. This remains a small worked example. Do not assume this correspondence when the operator mixes locations. The fractions need attention at reduced size.

Use a new directory for the first-drawing settings. The paper caption stays separate.

```sh
work="$(mktemp -d)/spatial"
python3 scripts/first_draw.py "$work"
cp learning/cases/reading-contrasts/spatial/{contrast.py,data.json} "$work/"
(cd "$work" && MPLBACKEND=Agg python3 -B contrast.py)
python3 scripts/find.py --query "Does a global signal move the strongest response?" --inspect track-gains --inspect spatial-product --json
```
