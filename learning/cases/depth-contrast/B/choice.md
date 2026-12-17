# Depth and identity shortcuts

## External caption

**Effect of increasing depth from 18 to 34 layers.** At each recorded iteration, we subtract the 18-layer error from the 34-layer error within each condition and split. Positive values indicate higher error at 34 layers, and negative values indicate lower error. Thin lines show training differences and heavy lines show validation differences, in percentage points (pp). Direct networks omit shortcuts. The shortcut condition adds a parameter-free identity route. Vertical dashes mark the shared schedule changes at 150,000 and 300,000 updates. With shortcuts, the deeper network has lower training and validation error, with a larger training advantage late in the run. Without shortcuts, the deeper network has higher error except at one training observation, marked by the open circle at 488,000 updates. These synthetic teaching data represent one illustrative run per configuration under otherwise matched conditions. No model was fitted. The curves provide no estimate of run-to-run uncertainty or evidence of general superiority.

## Decision and limits

I selected **one**. On the same axis, the opposite signs are clear before the reader has to estimate any distances. After the second schedule mark, the thin blue trace moves farther below zero while the heavy blue trace stays near −3 pp. In the isolated region both effects and the brief direct-training reversal remain visible. Removing it leaves the early ordering and detached labels but loses the late evidence. The full figure supplies the split identities, units and times.

The subtraction removes the absolute decline in error. Thin and heavy traces sometimes overlap early. The schedule marks locate known changes and do not establish a causal explanation. The visual check covered the rendered drafts, crops and masks. No independent reader study or physical print test was performed.

## Style and reference comparison

The finished page measures 468 × 184 pt. Times New Roman with STIX math, a 337 pt time axis and 9.5 pt endpoint labels leave space for all four identities and the equal-error label. Warm and cool hues identify the two conditions. Training lines are 0.76 pt and validation lines are 1.62 pt. The open circle singles out a measured exception.

The signed overlay, unequal line weights, direct labels and schedule marks were in the initial independent proposal. I inspected E06, E13, E14, E15 and E16 and tested two alternatives. In **two**, the paired sweeps and persistent identities from E14 and E15, with matched enlargements suggested by E13's decision record, preserve absolute learning curves. The small direct-training reversal remains difficult to distinguish, and the main plots retain the broad ordering when the enlargements are removed. In **three**, E06's signed comparison alternative, E16's individual observations and E13's aligned timing informed a pair of stem plots. They make individual samples visible, but comparing split magnitudes requires moving between two baselines. The comparison clarified the tradeoffs. No historical composition was selected, and the exercise does not establish a benefit from using the reference collection.

## Recognition

The 18- and 34-layer comparison with identity shortcuts recalled the degradation experiment in *Deep Residual Learning for Image Recognition* from the prompt alone. I did not consult that paper's figure or import its data. The plotted values come only from the supplied synthetic series.
