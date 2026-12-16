## First reading

Trace the upper residual to subtraction. The untouched history and interpolated backcast meet there, while the forecast head adds to a separate running sum. Follow the descending residual between stacks, then read down the aligned future traces to the final prediction.

## Alternative and tradeoff

A larger view of three contributions above the total could give fine bends more space. The expanded block takes priority because it establishes why the two outputs have different destinations. The lower view groups three consecutive blocks per stack and preserves a common time and amplitude scale for all four future traces. The final residual has its own endpoint.

## Object check

For the first block, the last history sample is −0.18266071. It bypasses width-eight pooling and reaches subtraction unchanged, even though its pool window returns 0.07896378. Its next value is −0.18266071 minus the unknown backcast at index 287. At future sample 288, the respective stack contributions 0.27, −0.47535061 and 0.23 add to 0.02464939.

## External caption

**Assembly of a synthetic 192-step forecast.** Each block pools its incoming history residual and uses a single MLP with two learned coefficient heads. Linear interpolation returns the backcast to the history grid and the forecast to the future grid. With history samples 0–287 as the initial residual and a zero initial forecast, nine consecutive blocks subtract backcasts and accumulate forecasts. The three stacks use pooling widths 8, 4 and 1 and respectively 3, 33 and 192 forecast knots per block. The aligned traces show the three stack contributions and their pointwise sum at samples 288–479. Each block supplies one third of its stack contribution for illustration. No held-out samples enter the computation. The example assumes no fitted history values or shared parameters across blocks and makes no claim about predictive accuracy or frequency separation.
