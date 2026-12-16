# Reading the ablation example

A figure is useful because the ordering of errors changes in time. A single
event score would obscure an interval in which the full trajectory falls
below the reference while the ablation stays near it.

**First reading.** Both traces follow the peak. The lower plots subtract the
same hourly reference, putting zero at agreement. The ablated trace often
falls farther below zero during the event, rises well above zero later,
and lies near zero during a subsequent dip in the full trace. The event
hours alone therefore miss some substantial differences in this record.
These patterns do not identify what caused the later deviations.

**Choice.** Keep the record intact above. Give the short event more horizontal
space below and show every subsequent hour alongside it. Both lower plots use
identical vertical limits. The cost is a change in hours per unit of width,
so slopes and durations must be read from the ticks. Overlap in the overview
makes it a locator for the raw levels, with the signed errors doing the
close comparison. The warm background identifies the known intervention.

**Alternative.** Stack a level plot over a signed-error plot, each with one
linear horizontal axis spanning hours 0–399. This preserves vertical alignment
and makes elapsed time comparable everywhere, including before the event.
Only about 16 points of horizontal space would remain for the intervention,
making the two error traces difficult to separate there.

## Proposed external caption

Synthetic hourly trajectories for the same illustrative one-epoch checkpoint
with the time-specific decoder (Full) and without it (Ablated). The type A
intervention multiplies the unperturbed reference by 3.05 at hours 168–191
inclusive. Below, the signed errors share a vertical scale, with the event
expanded horizontally. The ablation overshoots after the event, while the
full trajectory undershoots around hours 312–335. This single example uses
no measured series or trained-model outputs and provides no uncertainty
estimates or evidence of learning speed.
