# One-step interval width and marginal coverage

## Editorial choice

I would use **A** at full width in the results section. It puts the width separation on Electric and Wind and the close Solar pair in the same view as their differing coverage. I would keep the supplied [measurements.csv](measurements.csv) for exact lookup of all 18 reported rows, both trial SDs and the unavailable value. B is an alternative for a section organized around individual method comparisons. Printing both in the main text would repeat most of the evidence.

## Suggested results text

SPCI had the smallest reported mean width on all three series. Its mean coverage was 93% on Electric, 91% on Solar and 95% on Wind, all above the nominal 90% target. Relative to EnbPI, the narrowest other method on each series, the reductions were about **31% on Electric** (0.22 vs 0.32) and **58% on Wind** (2.65 vs 6.38). EnbPI averaged 91% and 93% coverage on these series. **Solar was a close comparison** in width (47.61 vs 48.95, about 3% narrower), and EnbPI averaged only 88% coverage there.

The apparent Solar gain depends on the comparator. AdaptiveCI had the smallest alternative width among methods whose rounded mean coverage reached at least 90% on Solar. Relative to its 56.34, the reduction was about 15.5%, but AdaptiveCI averaged 96% coverage versus SPCI's 91%. This descriptive filter changes the question and does not establish equal coverage. No practical threshold was supplied. The Electric and Wind gaps warrant attention on magnitude alone.

## A — Coverage against native width

**Caption.** One-step interval means over three independent trials. Leftward points indicate narrower intervals within a series. The dashed line marks nominal 90% marginal coverage. Blue diamonds show SPCI and orange circles show EnbPI. The headings give the approximate reduction from EnbPI's mean width to SPCI's. Whiskers show one trial SD on each available axis. Electric DeepAR lacks a reliable width SD.

Each series needs its own width axis. A shared vertical scale keeps the target and the extent of variation comparable. Highlighting the narrowest rival by width across all rows retains the subtarget Solar result. The measured quantities occupy the two axes, so the reader can see when a narrower interval accompanies a different coverage level. The text explains why the Solar comparison changes with the choice of rival.

**Cost.** The horizontal scales have different spans and start above zero. Use the numbers for ratios and compare horizontal locations only within a panel. Several small SDs fit inside their markers. The Wind cluster needs carefully placed labels, and this arrangement should be checked again if the data change.

## B — Ranked comparisons by series

**Caption.** Methods are ordered by mean width within each series. Dots and whiskers show mean marginal coverage and one SD across three independent trials. The dashed line marks 90%. Each bar shows the percentage by which SPCI's mean width is lower than the width on that row. All reductions are approximate ratios of rounded means.

Mean widths retain native units. The bars put all 15 relative comparisons on a common scale and keep the denominator visible in each row. The two Solar comparisons can be read directly. The SPCI row has no comparison bar. The orange row always marks the narrowest alternative. In this version the prose should point out the Solar width SDs of 1.33 for SPCI and 3.38 for EnbPI, alongside their 1.34 mean difference.

**Cost.** B uses 128 more vertical points than A. Width variation remains in the source table. Long bars emphasize comparisons to the widest methods, which can overstate the practical case for SPCI if readers skip the closest competitor. Rank order varies across series.

## Evidence limits

- The percentages use 100 × (1 − mean SPCI width / mean comparator width), rounded to one decimal from the supplied values. The reported means themselves were rounded. Recovered digits and trial-level ratios are unavailable.
- Trial SDs describe variation across three trials. They cannot establish significance, equivalence, a guarantee of reaching the target, or uncertainty for a paired difference here. A rounded 90% alone is particularly ambiguous.
- A fairer comparison at equal achieved coverage would need other operating points or a defined calibration procedure. No such data are supplied. The consequences of misses and acceptable width differences are unknown. Time-local or conditional coverage cannot be checked.

## Reproduction and exposure

Run `python3 draw.py` with Python 3.10+ and Matplotlib beside the CSV. The script uses DejaVu Sans, retains SVG text and emits two PDF, SVG and 288 dpi PNG sets. I checked the PDF media boxes and SVG view boxes at 482 × 227 points (A) and 482 × 355 points (B). The PNGs are 1928 × 908 and 1928 × 1420 pixels. I inspected both PNGs, moved tight labels in A, clarified its comparison heading and removed an ambiguous reference label in B, then checked both revised images at two pixels per point. No physical print, independent reader test or original-publication comparison was performed.

Only the supplied brief and CSV informed the scientific content. I did not search for a source, inspect other designs, consult a drawing skill or access outside project files for this task. I saw the assignment and general workspace instructions. This is a designer preference, with no evidence of reader performance.
