# A methods figure for two paths to the same pixel

A graphic is warranted. The reader has to match four pairs of intermediate tensors and distinguish shrinking a feature map by convolution from cropping its saved counterpart. Reading a list of operations requires keeping both branches in memory.

## Decision

I considered a shape ledger with one row per resolution, separate columns for saved, upsampled, concatenated and decoded tensors, and a final margin diagram. It would make checking individual numbers easy, but the dependency of each up-convolution on the next deeper decoder stage would have to be reconstructed from row order.

I chose a folded data path. A downward route builds context, each horizontal route preserves local detail, and the upward route returns context to the matching merge. Edges carry matched tensor shapes and the merge output shows the summed channel count. The crop symbols preserve the fraction retained within each saved map. Uniform operator boxes keep the tiny bottleneck readable. A separate ruler locates the output in the input, since the final border is different from the crop on any one skip. The diagram omits textures and sample masks because the question is about geometry and sources. An example prediction would suggest information the paragraph does not supply.

## External caption

**How context and detail meet in the pixel classifier.** Labels give spatial extent squared × channels. At each level the saved encoder map is center-cropped by the indicated number of pixels on every edge. Its shape then matches the up-convolved map arriving from below. C concatenates their channels before the next convolution pair. For example, two 392² × 64 maps produce 128 channels, then the valid convolutions yield 388² × 64. The 1×1 projection preserves this extent and returns two class scores at each position. Repeated valid convolutions leave a central 388 × 388 field, 92 pixels inside each input edge.

## Exposure

The only scientific input was the supplied problem.md. I did not consult any external reference, project source, other proposal, or prior figure. The drawing uses vector geometry and quantities derived from the paragraph. It contains no microscopy data, training results or sample predictions.
