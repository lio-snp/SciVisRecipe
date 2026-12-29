# Which failures have an indistinguishable mean error against one target?

[Shape and Time Distortion Loss for Training Deep Time Series Forecasting Models · Fig. 1 · PDF p. 2](https://arxiv.org/pdf/1909.09020v1#page=2) · Introduction. Repeat one drop in three aligned plots. The rounded MSE stays fixed while the forecast smooths, shifts or misses the target level. The same blue path and sampling clock persist. A local key and a light grid orient each independent comparison. A short gap in time and a long offset give different shapes. The two score lines are pixels inside each plot. The subcaptions and explanation below are separate page objects. The original stays with the authors. Redistribution rights were not established.

## What changed after looking

A1 puts the tied aggregate beside each shape. A missing marker is intentional. One continuous trace carries all 121 points. The first idea repeated the score and used adjacent frames. The aligned strips and foreground observations in E16 suggested spending the whole width on time instead. E33's overlay trial helped identify where the coincident reference and shallow drop were hardest to separate. The typeface, spines and legend frame came from the shared settings.

Prefer A1 to foreground a rounded tie. Use longer registered strips for a direct estimate of lag. B3 adds the registration of E16 after the E33 overlay trial. Shared typography and axes are not retrieval effects. The source also uses a second objective. No STDL score or preference is inferred for these synthetic series. See the [frozen alternatives, costs, masking checks and unranked retrieval](study.json). A separate model reader saw six graphics in random order before reading the source page and synthetic data. Prior familiarity is possible. All 121 samples give MSEs between 0.0617583148 and 0.0617583150. The reference falls at 50, the delayed series at 58.

## When to use this lesson

Repeat the reference under a common scale. Show each competing trajectory separately and put a shared score in the caption unless the scores themselves differ. Complete ordered common times, a shared varying target, the exact aggregation and distinct paths with nonzero matched errors. Use two identifiable strokes and one key. Retain every vertex without per-vertex symbols. Check coincidences under the reference dashes.

Equal loss does not imply equal utility. Do not connect through missing support or compare a temporal penalty whose convention is unknown. Use residuals if the task asks when the error changes sign. Use a table if only the aggregate survives.

## Application

![Synthetic thermometer readings. Compare a late rise, a compressed peak and a positive offset at matched sample MSE.](probe/figure.png)

[Brief](probe/brief.json) · [Before and after](probe/selection.json) · [Caption](probe/caption.txt) · [PDF](probe/figure.pdf) · [SVG](probe/figure.svg). Run from the repository root.

```sh
python3 scripts/find.py --task learning/cases/matched-loss/probe/brief.json --json
python3 scripts/transfer.py learning/cases/matched-loss/probe/brief.json --out "$(mktemp -d)/figure"
```

Replace `brief.json` with [the incomplete or incompatible request](probe/missing.json) to check the withholding path.

## Rebuild the three post-reveal alternatives

Use the [synthetic task](problem.md) and the current academic appearance packet. The [data generator](generate.py) and [drawings](draw.py) do not require the source artwork. [Placement](placement.tex) is an article proof. The captions remain manuscript objects. The first option studies the source layout. The other options deliberately vary the reading task or amount of internal labeling.

```sh
out=$(mktemp -d)/study
python3 scripts/first_draw.py "$out"
cp learning/cases/matched-loss/generate.py learning/cases/matched-loss/draw.py learning/cases/matched-loss/*.tex "$out/"
(cd "$out" && python3 generate.py && SOURCE_DATE_EPOCH=0 python3 draw.py && pdflatex -interaction=batchmode -halt-on-error placement.tex)
```

[Study and limitations](../../runs/2026-12-29-02.md). All demonstrations are synthetic. The reader reports are model judgments. No author endorsement, human experiment or paper performance claim.
