# Where does support end?

**Qualitative regression · checkpoint 10 · mixed result.** [Source, Fig. 1, p. 6](https://papers.nips.cc/paper_files/paper/2017/file/9ef2ed4b7fd2c810847ffa5fa85bce38-Paper.pdf#page=6) · [assignment](A/problem.md) · [run](../../runs/2026-12-18-01.md) · [working application](probe/README.md)

![Independent synthetic design with the known cubic, four predictive ranges and separate log half-width traces.](A/figure.png)

The display above is the independent alternative. One model reader preferred it for resolving small spreads. Its lower fill can exaggerate absolute differences. The [source reconstruction notes](C/choice.md) describe a different, single-row design. Neither figure estimates performance here.

## What the source does

**Observation.** Red dots stop partway along the blue cubic. In the left frame the blue curve runs out below a thin gray sliver. At the far right it stays inside much broader gray wedges. The fourth curve looks flatter. Read the ticks before comparing response distances. Gray edges enclose the predictions, with little visual separation for the center. Four small frames use most of the available height for the same object. Color identifies what a mark means across frames. There are no method headings, local summary values or extra width axes.

**Authors' account.** Section 3.2 and the caption identify the twenty noisy observations, truth, predictions and dispersion, then the loss, training and ensemble choices. The authors use this to motivate learned uncertainty and ensemble behavior away from training data. Table 1 below changes experiments and reports real regression benchmarks. Its values cannot populate this example.

**Interpretation and correction.** All three design contexts eventually paid for two rows. In a short qualitative illustration, keeping the full bend of the blue curve is often more helpful. A reader can follow it past the last sample before looking up the method. Without those dots, a flare has no visible relation to where observations end. Without the blue curve, a narrow but displaced envelope can look reassuring. Keep this division when shape is the question. If the task is to compare actual widths, use a common response scale. The fourth source frame spans more units than the first three. If center error is at issue, keep the mean separately visible.

## What survived the competition

| Arm and chosen artwork | Three different readings | What the reader recovered or lost |
| --- | --- | --- |
| [A](A/choice.md) | [Response](A/options/one.png), [signed errors](A/options/two.png), [response and log half-width](A/options/three.png) | Method names and narrow changes survive. A log distance represents a factor. The lower fill and a tiny key are liabilities. |
| [B-old](B-old/choice.md) | [Observed span](B-old/options/one.png), [paired linear spread](B-old/options/two.png), [residuals](B-old/options/three.png) | Guides locate the first and last samples but could be thresholds without the caption. Linear half-width compresses the smallest changes. |
| [B](review/B-caption-typeset.md) | [Raw curves](B/options/one.png), [paired color](B/options/two.png), [shared origin](B/options/three.png) | Color links a profile to its width. The violet tail dominates and the other three widths flatten. Method identity needs the caption. |

[Unaided B](B/intent.json) already repeated the sample with common limits. [Its requests](B/request-1.json) and [recorded reverse checks](B/plan.json) locate the consequential change. E16, a prior SPCI Fig. 5 reconstruction, reinforced dark observations in the foreground. E17, SPCI Fig. 4, prompted the aligned second measure. B rotated two neighboring plots into a vertical pairing and replaced rolling coverage and width with response and pointwise half-width. The [retained region](B/checks/two-only.png) shows both means missing the left tail despite very different spreads. [Removal](B/checks/two-removed.png) leaves no example of a displaced center with broad two-sided expansion. The [older plan](B-old/plan.json) uses the same precedents as E13 and E14. Both arms rejected a view-synthesis example. B-old also rejected marker coding at tested operating points. B declined an event strip without a timed event and kept the parent-plus-transformation analogy only in the third alternative. The examples newly available to B did not drive its chosen composition.

**Source-reading error.** At indices near 700–710 in the earlier synthetic Wind illustration, orange coverage drops while width remains approximately 6.4. B initially inferred a rise in width and B-old placed the crossing too early. The locked plans retain the mistakes. Both designers corrected their reading by following the same color and index through the full historical pair. See their choice notes. Always inspect both endpoints of a borrowed comparison. Do not infer a direction of change from proximity or the story.

## Scientific and visual checks

The [generator](generate.py) uses seed 1831, eighteen uniform inputs plus two fixed outer samples, Gaussian noise of standard deviation 3 and four piecewise constructed profiles on 241 common inputs. Width knots specify three times the standard deviation, with smoothed exterior segments in the last configuration. No fits, raw paper values or scores. The training observations are shared across the synthetic arms only. At x = 6 the true response is 216. The third center is 195 and its upper edge 212. The fourth center is 182 and its upper edge 354. A better center can miss while a poorer one includes the target. An enclosure of this known curve is not a calibration estimate.

The [brief-only reading](review/initial.md) was withheld. The [anonymous reading](review/first.md) and [page-aware review](review/second.md) favored A. [Key](review/key.json). I would keep the original for the short qualitative passage and compare A when the narrower changes matter. If zero width is possible, omit the log display or explicitly handle zeros on a different scale. Use direct labels only if the identity comparison earns their space. The typography, marks and spacing in the earlier figures are context, not defaults. See the [actual PDF faces](font-audit.json). The close C changed heavy tick numerals and uniform frames after inspecting the first proof. The synthetic points cluster differently and its grayscale midpoint remains implicit.

## Reuse

Ask where a prediction opens up beyond a measured region. Request `support-distance` alongside `prediction-bands` and examine the observations. Carry the actual previous measurements into the [instrument example](probe/README.md) only when the two sample roles are known. The renderer implements this particular overlay, with matched limits, and no separate log-width view. It does not infer a latent response, fit a cubic or estimate a training density.

To replay a synthetic design without overwriting evidence, make a scratch directory, run `python3 /path/to/generate.py` there, copy one arm's `draw.py` beside its generated `data.json` and run it. For B and B-old use the second option as the representative. For A use the third. The complete local archive also has preflight drafts, all PDFs, requested history, the C source and the pixel check. The repository omits those redundant files, source art, the close C and private caches. Frozen receipts refer to the original local directories.
