# Could a single configuration draw this curve?

[Salman et al., NeurIPS 2019, Fig. 2, p. 7](https://proceedings.neurips.cc/paper/2019/file/3a24b25a7b092a252166a1641ae953e7-Paper.pdf#page=7) · [Page reading](../../runs/2026-12-15-01.md) · [Recipe and source hashes](recipe.json) · [Working application](../../../research/delivery-window/README.md)

## Reading

![Synthetic reconstruction of three selection rules](full/figure.png)

**External caption.** Synthetic certified fractions over 500 constructed cases. The source's legend text identifies the roles of A (“Ours”) and B (“Cohen et al.”). Left shows the highest fraction at each radius, middle the highest at each radius within a scale, right one designated configuration per scale. A has two configurations per scale and B has one. No method was trained or evaluated. Keep this caption attached when viewing the reconstruction.

**What the authors specify.** Figure 2 delegates the three conditions to the caption of Fig. 1. The right-hand panel uses *representative* models. I could not establish their IDs or the selection split from those captions. This study fixes an ID by construction. The denominator is all cases. Each run has its own certified-correct count. Selecting a run at a radius never grants the ability to pick a different run per image.

**What I see.** Two largely separated paths occupy the first short axis. Three colored pairs occupy each of the longer axes. Blue changes duty from method to scale. A dotted counterpart can rise above its solid partner close to zero on the right. Abrupt terminations give a visible reason for a different scale to take over. The longer horizontal range of the last two panels means equal horizontal offsets need not represent equal radii. The dense keys sit above most marks. The plot has no internal headline. The surrounding paper supplies the dataset, the scope of each panel and the tabular lookup.

**What changed in my judgment.** The [independent design](blind/designer/choice.md) put a difference against zero at the center. It answered the question of sign well. I would have used that as the entire result. The paper first establishes what remained attainable, then shows how much choice that result allowed. At synthetic radius 3.5 a ten-point lead means 14.4% versus 4.4%. A gap alone cannot reveal how low both levels have fallen. Dropping the middle view conflates moving across scales with moving between runs at one scale. Dropping the right view hides a genuine reversal. At scale 0.50 and radius 0.25, A's optimum is 272/500, its designated run 239/500 and B 249/500. The choice of run changes the answer at identical radius and scale.

Keep the original order for attained accuracy. For a paragraph asking specifically where the lead reverses with an absolute table beside it, the [contrast](blind/designer/figure.png) is a useful rival. Its scale strips break ties and its top dashed line can still change scales. A gap chart would need both qualifications. A sign reversal alone cannot establish a statistically reliable difference.

## Design record

- A coordinator saw the reference. Two separate fresh contexts received [the task](blind/packet/problem.md) and [synthetic CSV](blind/packet/synthetic.csv) only for the question. The [reader](blind/reader/choice.md) and [designer](blind/designer/choice.md) were separate. Their outputs and the [editable candidate](blind/designer/draw.py) were [frozen](blind/frozen.sha256) before disclosure. Prior recognition from the subject cannot be excluded.
- The [generator](make.py) draws truncated exponential lifetimes for part of each run, places a mass at 3.82 times its scale and leaves some cases unsuccessful throughout. It counts survivors at 401 radii from 0 to 4 with step 0.01. This is a synthetic count model with no paired per-image outcomes. Scale changes and tails are constructed. Zero at a tested radius is an observed count.
- The [first reconstruction](draft/figure.png) used 0.55 pt lines. Fine dots merged early and the axis text was tight. In the [revision](full/figure.pdf) I reduced strokes to 0.41 pt, adjusted label spacing and shortened the gap between legend samples and text. The [SVG](full/figure.svg) uses outlined type. The PDF contains DejaVu Sans with matching math. Source PDF glyphs inside the plot support approximately 3.85 pt ticks and 4.4 pt labels. The colors are visual matches. This 385.15 × 95.04 pt study preserves the source's small type and repeated legends for comparison. Those keys still compete with subtle crossings, especially in gray. Do not use the type size as a publication default.
- A fresh reader saw three anonymous crops in shuffled order (seed 15122026, which happened to yield original, frozen contrast, revision) at 288 dpi before captions, code, provenance or expected answers. The legend text remained visible. The [first read](first.md) was locked before [disclosure and numerical checks](second.md). The reader preferred the contrast for reversals with a table, and the level view for attained performance. The contrast uses 390 × 146 pt, more height and larger labels. Real and synthetic traces also differ. This comparison cannot isolate visual style. No human study, user endorsement or print check.

## Use and counterexample

When a family can change member across conditions, keep the same metric, cohort and eligibility rule while changing the freedom of choice. Show the full level under each rule. Explain the selection split and pool sizes beside the plot. Put all winning IDs, tied choices and failures in a keyed table. For a single population with two rules, [the executable example](../../../research/delivery-window/README.md) omits the middle level because no intervening scale exists. The [lesson](../../../knowledge/relationships.json) remains a candidate. An ID strip, nested three-level optimization and validation-selected values on a separate test set remain outside that adapter. A table of aggregate maxima cannot establish a fixed trajectory.

## Reproduce

From the repository root with Python 3.11, NumPy 1.26.1 and Matplotlib 3.9.2, verify the frozen material first. Generate new files outside the case.

```sh
c=learning/cases/selection-scope
(cd "$c/blind" && shasum -a 256 -c frozen.sha256)
d=$(mktemp -d)
mkdir -p "$d/blind/packet"
cp "$c/make.py" "$d/"
python3 "$d/make.py"
cmp "$d/blind/packet/synthetic.csv" "$c/blind/packet/synthetic.csv"
MPLBACKEND=Agg SOURCE_DATE_EPOCH=0 python3 "$c/draw.py" "$d/draft" --draft
MPLBACKEND=Agg SOURCE_DATE_EPOCH=0 python3 "$c/draw.py" "$d/full"
```
