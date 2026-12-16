# When the same waveform leads to the same attention

## Decision and first reading

A figure earns this space. An equation explains why the standardized waves coincide. Seeing the same dark bands recur down the middle column shows that the coincidence extends to **which times attend to which other times**. Compare the upper and lower windows first, then check the intermediate one. With local statistics supplied, the bands grow sharper down the right column. The resulting patterns still differ from the original raw maps.

## Two arrangements

1. **Aligned window rows, chosen.** Each row holds the actual two periods on a common vertical scale, local statistics and all three maps. Reading across fixes the time interval. Reading down fixes the treatment. The center column repeats the full map so the equality can be checked at every time pair. The cost is a small cell size and a relatively faint raw column on the shared scale.
2. **A full timeline above three key profiles.** Highlight the three intervals of the 144-sample signal. Below it, overlay the three windows' key weights for the first crest query in each treatment, using shared axes and direct labels. This gives more room to see the small differences and establishes where the intervals came from. The single query cannot show agreement across all queries and an overlap would hide two of the standardized lines.

## External caption

**How local statistics change temporal attention in a synthetic example.** Each row shows two periods of the same waveform at a different level and spread. Dashed lines indicate window means and shading spans one population standard deviation on either side. The maps show probabilities from a fixed function, with query time increasing downward and key time increasing to the right. All nine maps share one scale. Standardization makes the three maps identical. Supplying each window's mean and standard deviation alongside the standardized values gives distinct maps again, with sharper peaks in the last window. This example illustrates a possible effect and provides no evidence about learned attention or forecast accuracy.

## Checks and first-render limits

Run `MPLBACKEND=Agg PYTHONDONTWRITEBYTECODE=1 python3 draw.py` with Python, NumPy and Matplotlib. The JSON supplies the series, start indices and all nine maps. The script checks shapes, row sums, the shared range, equality of the standardized maps and distinctness within the other two treatments. For example, the weight at relative query and key index 3 is 0.072, 0.085 and 0.145 in raw order, 0.202 in every standardized window, and 0.128, 0.178 and 0.264 after conditioning.

The first export has a 385 × 144 pt PDF media box and a 1155 × 432 px PNG at 216 dpi. One PNG inspection showed readable headers and an obvious repeated center pattern. The first two raw maps are visually close. The first input wave sits low within its row on the common vertical scale. Query and key directions rely on the external caption. No edits to the drawing followed inspection. Print and reader comprehension were untested.

## Exposure

I recognized the general forecasting problem of losing local statistics through standardization. I did not identify a particular source image. The inherited conversation included general project and figure-design context, so this was not a context-free blind trial. I used only the supplied problem and data as design inputs, without consulting other materials, prior images or other designers.
