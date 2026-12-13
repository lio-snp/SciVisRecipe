# Selective risk at matched coverage

## Is a figure worth the space?

Yes, if this is a results question in its own right. A table can handle exact lookups and the broader comparison. The figure lets a reader see that absolute risk climbs steeply near full acceptance while the difference between the methods can fall. A table alone would suffice for a single operating point.

## Two designs

1. **Risk trajectories with aligned differences, selected.** Put each population in its own panel. Use the same vertical risk scale and the same horizontal distance per five percentage points of coverage. Below each panel put the difference at each measured coverage on a separate zero-based axis. The two rows answer different questions. The lines show the cost of accepting more inputs. The bars reveal differences as small as 0.15 percentage points, which occupy only 1.4 pt on the upper scale.
2. **Paired-dot rows.** Order the coverage settings vertically, with two horizontally separated symbols joined by a short rule on each row. A shared 0–7% horizontal risk scale would make each pair a self-contained comparison and handle the tie with a single marker. At about 150 pt of plotting width per population the smallest difference would span roughly 3 pt. Overlapping symbols could obscure the ordering, and tracing the growth of risk would require following each symbol down successive rows. I would choose this version if individual settings were the main concern.

## Manuscript caption

Selective risk as a function of coverage in two synthetic test populations. Coverage is the percentage of inputs accepted. Selective risk is the percentage of accepted inputs classified incorrectly. Joint learns acceptance and prediction together. Score thresholds a confidence score. Lines connect the reported settings to guide the eye. Bars show the risk of Score minus that of Joint in percentage points (pp) at the same coverage. Joint has lower reported risk at each sampled setting below full acceptance. Diamonds mark the ties at 100% coverage.

## Evidence and limits

The largest observed gap in A is 0.48 percentage points at 90% coverage. In B it is 0.29 at 95%. The first reported coverage differs, so B begins at 80% and has a shorter panel. The paired values may involve different accepted inputs. The summaries permit neither inference about individual errors nor claims about statistical significance. Values between measured settings are unknown. The input contains only synthetic examples.

## Render and review

Run `MPLCONFIGDIR=/private/tmp/mpl-ind-design14 MPLBACKEND=Agg python3 draw.py`. The editable source reads `../packet/synthetic.csv` relative to the script. I checked the PDF page box at 390 × 140 pt and the PNG dimensions at 1950 × 700 pixels (360 dpi). I inspected the initial raster and the resized final proof in `preview.png` (780 × 280 pixels at 144 dpi equivalent).

In the initial raster, the blue circles hid part of the orange triangles at low coverage. The 0.5 tick for B almost touched the horizontal guide for A. I reduced the symbols and strokes, increased the gutter, and made more room beside the difference label. In the final proof I could follow both traces, locate the two shared endpoints, and read the coverage ticks and lower bars. The early markers still sit very close together. The separate bars carry those comparisons. This was screen inspection only, without a printed proof or reader study.
