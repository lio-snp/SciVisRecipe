# Transit forecast review · 13 December 2026

## Scope and exposure

The coordinator reopened Xu and Xie's [Fig. 4 on p. 8](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=8) and [Fig. 5 on p. 9](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=9) before adapting them. See the [inspection and rights record](../../learning/cases/width-at-target/spci/README.md). No paper images are included here. The example addresses a different scientific question. A separate agent constructed the synthetic input. The coordinator translated it into the two structured briefs with knowledge of both precedents. This is an exposed application exercise.

A fresh model reader received only the anonymized PNGs and neutral captions in random order M, K, Q. It had no brief, code, author, paper name, answer key, data or previous chat. Its first reading was frozen before the independent numerical check. The coordinator saw all versions.

* **M**, paired local measures. The reader saw the two large deficits and the width increases near them. It read approximate minima of 53% and 40%, noticed the common central dip and warned that a reader might mistake the window end for the instant of failure.
* **K**, stacked methods. It preferred the shared vertical alignment for identifying the missed observations, including the central cluster. Some hollow circles touch the edges. Preserve the caption's open-circle rule and use the stored bounds to classify borderline cases.
* **Q**, side by side. The reader read both counts and widths correctly and would use this compact alternative for an overview. Compression obscures neighbors near the trough. The [decision](decision.json) retains K for tracking and Q for comparison.

The reader then saw the question and CSV, computed the counts independently and finally inspected the two original paper figures. It still favored K for signed misses and M for local cost. It identified the repeated observation path and method-local summaries in Fig. 5. The source compares several horizons. K holds one lead and adds common axis limits and open misses. M retains the paired axes and coverage-only guide from Fig. 4. One event cannot support its multiple datasets or shading across trials.

## Numerical check

Bounds are inclusive. Widths are in percentage points of undimmed flux. “Above” means an observation higher than the upper bound. At target time t both forecasts were issued at t − 1 minute.

| Time range, inclusive | Fixed hits | Mean width | Phase-aware hits | Mean width | Miss direction |
| --- | ---: | ---: | ---: | ---: | --- |
| −70 to +70 | 114/141 | 0.180000 | 131/141 | 0.250638 | Fixed 17 above and 10 below. Phase-aware 8 above and 2 below. |
| Ingress, −39 to −25 | 9/15 | 0.180000 | 15/15 | 0.353588 | Six below for Fixed. |
| Brightening, −4 to +10 | 9/15 | 0.180000 | 10/15 | 0.220008 | Six and five above. |
| Egress, +25 to +39 | 7/15 | 0.180000 | 14/15 | 0.353588 | Eight and one above. |

The 127 complete windows end at −56 through +70. The first reading's minima occur outside the prespecified endpoints. Fixed reaches 8/15 at −24 to −20 and 6/15 at +40 to +42. Both reach 9/15 at +5 and +6. A window centered on +3 ends at +10. Phase-aware is wider at every point and both forecasts have the same center. Separating the effect of timing from general widening would require a width-matched control.

## Revisions and placement

1. The [initial line order](drafts/initial.png) hid the dashed path at ties. Move it above the solid path and add the nominal tick on coverage alone. A [conditional review check](../../knowledge/feedback.json) now follows the rolling view with zero score adjustment. Exact ties remain difficult in grayscale.
2. Filter invisible locator ticks during the page check. Keep decimal places consistent on a scale. The compact and stacked bands preserve identical y limits. The row alignment costs 113 more points of page height.
3. After the first reading, change the diagnostic x labels to include “Window end” through the lesson's drawing settings. The coordinator inspected the revision. The anonymous first reading applies to the [prior wording](drafts/before-clock.png). The stacked and compact PNGs stayed identical. The [diagnostic decision](diagnostic-decision.json) covers the updated wording.

The screen proofs use 504 × 263 pt for K and 504 × 150 pt for Q and M. PDF and SVG exports use STIXGeneral Regular with a minimum text size of 7.5 pt. The serif preset requests STIX math. These figures use no equation glyphs. Method names, counts, widths and axis labels remain inside. No plot headline or embedded paper caption is needed. PDF color, grayscale, SVG and PNG proofs retain the same shapes. Single-column checks at 252 pt keep method rows and move the two diagnostics to a vertical stack. There is no physical print, user approval or controlled efficacy result.

## Selection checks

The same two briefs at `6693478` both deferred with a replicate-spread requirement. The revised entry point returns two prediction-band layouts and one rolling diagnostic, with review still required. Removing `clock_alignment` withholds both band proposals. Replacing predictive bounds with SD cannot supply a tracking task. The [existing SD example](../coverage-spread/README.md) keeps its own route. The [regression](../../tests/test_visual_lessons.py) verifies the effect of a changed lesson on image pixels and stale-review rejection. Hashes and tests establish implementation behavior alone.

## Panel identifiers

On 13 December 2026 the owner objected to the colored method names above the panels in `459c18b`. The earlier blind reading concerns that version. The two panels lack a separate key, so each keeps its direct method name in the same ink as the axis text. The bands still carry method color. A subcaption that already names a method can make the label redundant.

Local review covered both arrangements in color and grayscale, PNG, PDF and SVG. The changed PNG pixels were confined to the identifiers. The rolling diagnostic's drawing and input data were unchanged. The preference applies to the lettering. Acceptance of the revised figure remains open.

### Default after 71a2970

The owner subsequently asked to remove the entire header by default. The two current proofs omit the method and numeric row above each panel and reclaim the space. Keep the accompanying caption with the artwork. It names the methods in panel order with their covered counts and mean widths, including in grayscale. For a standalone comparison where the caption cannot travel with the plot, `comparison.reading.panel_header=true` restores the neutral row from `71a2970`.

On 13 December 2026 the coordinator reviewed the 504 × 235 pt stack and 504 × 137 pt compact alternative in PDF, grayscale, SVG and PNG, and a 252 pt single-column stack. The earlier first reading predates this change. The optional stacked header reproduced the previous PNG exactly. The rolling diagnostic retained its original proof.
