# Depth comparison • reference-informed reconstruction

## External caption

**Depth and error with and without identity shortcuts.** Each panel compares 18 layers (cyan) with 34 (red) under the same training schedule. The left panel uses direct connections only. The right adds parameter-free identity shortcuts. Thin lines show training error and thick lines show validation error. Lower is better. One horizontal unit represents 10,000 updates, with schedule changes at 15 and 30. Late in training the deeper direct model generally has higher error on both measures, though its training curve occasionally crosses the shallower one. With shortcuts the deeper model has lower late error on both measures. Each configuration has one synthetic trajectory. These illustrative data provide no estimates of uncertainty or general performance.

## Recognition and source

This is an informed reconstruction after the source reveal. I recognized the plain versus residual depth comparison from He et al., *Deep Residual Learning for Image Recognition*, [arXiv:1512.03385v1, page 5, Figure 4](https://arxiv.org/pdf/1512.03385v1#page=5), between Tables 1 and 2. I inspected both the supplied page rendering and the chart crop before drawing. The reveal identifies the inspected figure crop by SHA-256 `1fc1d41787cef826f140eb349c8f47e34804aac77c81e88203058535b9b04a8a`. I did not independently hash the source PDF. Reuse rights for the source graphics were not verified. No source pixels or digitized observations are included here.

## Visual correspondence and changes

The original puts two open, equally scaled axes side by side. Both carry dashed horizontal guides and compact framed legends in the lower left. The same colors identify depth across panels. The two labels near each plateau reverse vertical order on the right, making the direction change visible without a panel title. The paper caption explains line weight. The schedule is visible in the concurrent drops and is specified in the external caption here.

The editable Matplotlib drawing uses all 138 points in each of eight supplied series without smoothing, simplification, or endpoint replacement. The higher synthetic starting errors require a 20–80% scale instead of the source crop’s approximate 20–63% range. This compresses the late gaps. The 468 × 184 pt placement also has a taller aspect ratio than the source crop. The legends use the task’s direct and shortcut names in place of the paper’s model names. The color and stroke settings approximate the observed design. Thin 0.35 pt and thick 1.52 pt paths carry the two measures, with 7.6 pt axes, 8.2 pt labels and 8.9 pt legends in Times New Roman. STIXGeneral is an explicit alternative if Times New Roman is unavailable.

## Reproduction and checks

Run `python3 draw.py` with Matplotlib and NumPy. The script reads the adjacent `data.json` and writes both files alongside the script. The checked build used Matplotlib 3.9.2, Times New Roman embedded as TrueType, a single 468 × 184 pt PDF page and an 1872 × 736 px PNG at 288 dpi.

I inspected the PNG and PDF rasterizations, including the 96 dpi placement preview and a 144 dpi enlargement. The first pass left little room beneath the low red training series. I moved the near-end labels slightly right, reduced their size from 8.4 to 8.2 pt and shortened the final right-panel tick to clear the red label. A geometric check also found the lower-left legends partly covered the 10 ticks, so I lifted the boxes 2 pt. The revised label and legend boxes clear the data paths and inward ticks. The measured content bounds at 288 dpi are (4.32, 3.00) to (463.00, 181.02) pt from the lower left. The schedule changes align 54.27 and 108.55 pt from the left spine of each panel.

The pale cyan is hard to read on white at small sizes, and some tightly neighboring thin and thick traces overlap. This preserves a limitation of the original encoding. The check covers screen previews only. It establishes neither print legibility nor the effectiveness of a design workflow.
