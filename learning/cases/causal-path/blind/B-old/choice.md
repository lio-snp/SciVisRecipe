# Why give this computation space?

Yes. A width of 15 positions alone leaves two questions open. Are all offsets represented, and does the bypass move a value along the time axis? At this scale a reader can check both by tracing actual connections.

## First read

Follow the dark teal path at left from observation 0 through positions 0 and 2 to output 10. The three jumps are 0, 2 and 8 time steps. The surrounding paths fill in the other ten observed inputs. The purple column holds time fixed as the layer changes. In the separate block at right the input at 10 branches once, and both paths end at one addition. The dark teal path brings in input 6 through position 8.

## Alternative and cost

A single bracket over 15 positions plus a boxed block diagram would save vertical space. It would leave gaps between reachable times and the origin of the skip operand to the reader's arithmetic. The explicit connections cost line crossings. The figure limits these by drawing dependencies for one output and cropping the second example to the relevant suffix.

## Scientific check

Three taps at dilations 1, 2 and 4 give offsets a + 2b + 4c, with each digit in {0, 1, 2}. The first two filters cover offsets 0 through 6. Shifting that interval by 0, 4 and 8 covers 0 through 14. At 10, the nominal window spans −4 through 10. Only 0 through 10 are observations. In a finite implementation the filter at dilation 2 reads a padded zero at previous-layer index −2, so that branch stops there. The diagram shows the zero reads actually needed, without creating fictitious activations before time zero.

In the independent block, stage two at 10 reads stage one at 8, 9 and 10. Their combined support is 6 through 10. Each stage applies dilated causal convolution, weight normalization, ReLU and dropout in order. Equal channel counts permit a direct shortcut. Only unequal counts require a 1 × 1 projection. The drawing ends at the sum, before the activation described in the text. No trained weights, observed memory or performance estimates enter either computation.

## Proposed external caption

**Causal reach and same-time residual addition.** Left, three successive three-tap filters preserve the eleven time positions. Filled sites can influence output 10. Open sites are other sequence positions, and squares are zero reads at the indicated layer. Dark teal traces one path from the earliest contributing observation. Purple follows address 10, whose value can change from layer to layer. Right, a separate two-stage block with dilation 1 and equal channel counts adds its input at 10 to its transformed value at 10. Only the relevant suffix is shown. Reach describes possible dependencies and places no lower bound on learned memory.

## First-render inspection

The PDF page measures 486 × 140 points. The PNG measures 1458 × 420 pixels at 216 dpi. In one inspection of the PNG, labels and paths stayed within the page, and both operands of the plus were visible. The lines leading from the right block's inputs 7–9 cross. The lack of junction marks at crossings matters here. Purple denotes the time index but also colors the bypass, so the label “Identity” carries part of that distinction. The legend does not explain the heavy example path, which depends on the caption. The nominal left edge at −4 is only derivable from the taps. No physical print or independent reader check was performed.

## Exposure and recognition

I saw the problem, question list, four supplied images and records (E05, E12, E13 and E14), preferences, and the E12 crop. In E12, column 6 retains its address as the pair 1 and 7 produces +6. The draft borrows aligned addresses and an emphasized example from that reading. E05 and E14 informed the operation and common origin of the branches. The architecture is recognizable as a familiar temporal convolution pattern. I did not consult an external source, recognize a specific source drawing from the supplied references, or see other candidate drafts. This is one first render.
