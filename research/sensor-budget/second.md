# Second read with captions and synthetic data

**I would retain L with its caption for this manuscript.** My image-only choice was N because its headings identify the two conditions immediately. L’s caption supplies that missing mapping, Smooth on the left and Burst on the right. L also marks and labels every scheduled budget, including 35% and 65%, which matters for locating the reversal. In M and N, unmarked bends correspond to genuine observations at those two budgets, while the ticks at 25% and 75% have no observations. M makes the comparison harder by splitting the methods across axes. I would still put the family names on L if the figure might circulate separately. The vertical scales differ, so I would compare the two methods within each panel and read values from the ticks when comparing across panels.

This is a second judgment after seeing the proposal, captions, brief and data. It is not an independent blind preference.

## Evidence check

The table has 28 synthetic values forming 14 complete pairs. Each family has one Scout and one Grid value under the same pair ID at each of seven budgets. The brief specifies the same complete field within a pair. The supplied summary values let me check pair IDs and budgets, but I cannot independently recompute errors from raw fields. The horizontal axis is the percentage of sensors read. The vertical axis is absolute reconstruction RMSE over the full field in millivolts (mV), with lower values preferred.

| Sensors read | Smooth, Scout / Grid (mV) | Burst, Scout / Grid (mV) |
| ---: | ---: | ---: |
| 10% | 6.6 / 7.5 | 3.5 / 4.2 |
| 20% | 4.1 / 5.0 | 2.4 / 3.1 |
| 35% | 2.3 / 3.0 | 1.8 / 2.04 |
| 50% | 1.3 / 1.9 | 1.42 / 1.23 |
| 65% | 0.72 / 1.1 | 1.04 / 0.71 |
| 80% | 0.28 / 0.51 | 0.45 / 0.31 |
| 100% | 0 / 0 | 0 / 0 |

**Results wording.** In these synthetic fields, reconstruction RMSE fell with every increase in the tested sensor budget for both methods. On Smooth, Scout had lower RMSE at all six partial budgets. On Burst, Scout had lower RMSE at 10%, 20% and 35%, while Grid had lower RMSE at 50%, 65% and 80%. Scout’s 0.24 mV advantage at 35% became a 0.19 mV advantage for Grid at 50%. Both methods reached 0 mV on both fields at 100% readout.

The last observed Scout lead on Burst was at 35% and the first observed Grid lead was at 50%. The connecting segments do not establish a precise crossover, behavior at untested budgets or a continuous response. The full-readout tie is a boundary case. There are no replicates or uncertainty estimates to support significance, repeatability or a general recommendation for real sensor fields.
