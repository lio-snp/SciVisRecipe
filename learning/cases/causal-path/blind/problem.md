A methods section needs to explain how a length-preserving sequence network uses distant history without reading the future, and how a residual update retains information at the same time index. Should the paper spend space on an illustration? Provide a representative design for the available 486 × 140 PDF points and explain what it would let a reader check.

Use this deterministic synthetic structural example only. There are 11 observations x_0 through x_10. Each causal filter with three taps uses the previous layer at t, t−d and t−2d. Inputs before zero are zero padding. Consider the output at time 10 after three successive individual filters with d=1,2,4 in that order. Explain how much of the observed input can reach it. Structural reach is not measured memory.

Separately, the repeatable residual block has two successive stages at the same d, each applying a dilated causal convolution, weight normalization, ReLU and dropout in that order. Add the result to the block input at the same time, using a 1×1 projection only for unequal channel counts. The text supplies the post-sum activation. Make it possible to follow the concrete update at time 10 for a block with three taps, d=1 and equal channels. The three individual filters above are not three such blocks.

There are no trained weights, external samples or performance numbers. The manuscript owns the caption and equations.
