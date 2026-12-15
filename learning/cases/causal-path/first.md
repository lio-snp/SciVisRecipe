# First reading of the five methods illustrations

I would keep **2** for a methods section explaining which observations can affect a prediction and how the residual connection works. I could check the claim by following the numbered sites, and the text tells me when the shortcut changes. If the paper's main contribution were the internal implementation of the block, I would favor **4**. My close second for teaching the receptive field is **1**.

I looked at the images in numerical order at the supplied size. The later ones had the benefit of everything I had already learned. I recognized a temporal convolutional network from the dilations and skip connection. The yellow strips in 4 and 5 look familiar from the Bai, Kolter and Koltun TCN paper. I suspect 5 is the published illustration and 4 a close redraw, based on the time labels and the shortcut legend. That is a guess from visual memory. I cannot establish provenance, and I did not recognize a specific source for 1–3.

## 1

The first thing I saw was the purple column running down to the answer at 10. Then I followed the heavy green route from input 0 through 0 and 2 to output 10. That was a very quick demonstration that a distant observation can get there. The boxed zeros made it easy to distinguish padding from an observed value at time zero. On the right I can follow 6 through 8 to 10, then see the input at 10 added back. The two stages are both at dilation one, so I read this as a separate example, not an expansion of the entire left stack.

I had to count back up to the axis to check intermediate positions. “Individual” briefly made me wonder whether these filters were independent. The dark path seems to be one example, though the key only explains membership in the larger set of paths. Equal channels is clear. The unequal-channel case is left open. This is the one I would pick for explaining just the actual zero values used at the left boundary.

## 2

I read this from the orange 10 at the top back to 2, 6 and 10. From 2 I could go back to 0 and then to the first observation, or to the padded site at −2. I could check a middle example just as easily, such as 5 → 6 → 6 → 10. The brackets separate the eleven real observations from the four nominal positions before the start. The right half lets me compare the transformed path 6 → 8 → 10 with the direct path from 10 to the plus sign. I understand that the projection is conditional on mismatched channels.

The price of the numbers is quite a lot of ink. The grey area took a second pass. I read −4 and −3 as positions in the theoretical span, with no need to evaluate those two inputs if the missing intermediate site is set to zero. I would put that distinction in the caption. A negative number inside the circle initially looked like a value. I eventually read all circle numbers as time indices. The stage description is small enough that I would check it at final print width.

## 3

This gave me the fastest single story. The orange route goes from 0 to 2, stays at 2, then jumps to 10. Arrowheads settle the direction. On the right orange now marks the identity path. I briefly looked for an identity on the left as well. The title gave me the coverage claim immediately, though I had to align dots with the axis to verify it.

The dashed connections from −4, −3 and −2 into a hidden site at −2 made me wonder whether the method actually applies a filter out there or inserts a zero at that layer. Those operations can differ with a bias. The sum is clear, but I cannot tell what happens if the channels differ. I would use this for a quick explanation with a caption addressing those assumptions.

## 4

I first saw three views at different scales. The blue end cells identify the last time step. The center is especially useful. I can follow two repetitions of convolution, weight normalization, ReLU and dropout, and the optional projection on the parallel branch before addition. On the right I can follow the five consecutive inputs from T−4 through T into the last output, including the direct green route from T.

It took longer to match thin blue edges to cells on the left. The dotted lines and white cells have no obvious key, and the ellipsis prevents me from checking an exact sequence length from the labels alone. The center text is the part I would worry about losing in a narrow column. I would keep this one for a full-width architecture overview if the reader needs the operator order and general notation alongside the example.

## 5

At first this looked like 4 again. The right legend helpfully connects the possible 1 × 1 convolution to the green shortcut. The middle still gives me the best account of operator order. But the five slots on the right now read as the beginning and end of a sequence with an ellipsis. I cannot tell at a glance that the leftmost contributing sample is exactly four steps back. The sequence notation in the middle also starts at 1 while the input strip starts at 0. I spent time reconciling those conventions. The faint secondary paths and dense labels at the top add effort without helping me verify the example. I would choose 4 over 5 for this use.

These judgments concern what I could read from the supplied images. I did not test print reproduction, inspect a caption or implementation, or verify the identity of any source.
