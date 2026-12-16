## First reading

The same two cycles occur at different levels and amplitudes. Follow the marker at query 3 from each input to its attention row. Standardizing each window gives one common profile. Supplying the corresponding mean and spread separates the profiles again. A figure is useful here because it shows which temporal peaks survive the loss of window identity.

The diamond for C identifies the window starting at sample 120. Its local sample 3 is global sample 123, with value 1.15. At local key 3 the selected row gives 0.14454926, 0.20206942 and 0.26433165 in treatment order. The last value differs from its raw counterpart. The final profile is the supplied conditioned array, with no rescaling of weights.

## Alternative and tradeoff

A strip of the complete sequence above nine larger maps would preserve the gaps between windows and give every query more space. Aligning the three selected windows instead makes shape, location and scale directly comparable. The right-hand plots give one query most of the explanatory work. The smaller maps retain the remaining queries, and the start indices retain the link to the full sequence. The curves coincide in the middle readout because all three standardized arrays are identical.

## External caption

**Local statistics distinguish windows with the same waveform.** Three synthetic 24-sample windows are aligned by local time. The table reports their zero-based starts, means μ and population standard deviations σ. Each map shows attention from query time (rows, increasing down) to key time (columns, increasing right) under the indicated treatment. Triangles mark query 3. The profiles on the right show that row on a common scale, with the vertical guide at key 3. Standardization makes the maps coincide. Supplying each window’s μ and σ alongside its standardized samples makes the attention patterns differ again. A fixed function generated these illustrative affinities. They provide no measure of forecasting accuracy.
