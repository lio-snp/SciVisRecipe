# How a shared vector can support two different outputs

I opened the two publication pages below as images on 12 December 2026, checked each caption and matched both PDF hashes to the [atlas](../../knowledge/inspections.json). Both sources are link only. Reuse rights are unverified. The drawings here use synthetic arrays and original geometry. Source typefaces, point sizes and stroke widths were not measured.

## Following a patch into a vector

[Dosovitskiy et al., *An Image is Worth 16×16 Words*, Figure 1, PDF p. 3](https://arxiv.org/pdf/2010.11929v2#page=3) · `vit-1` · SHA-256 `8ce7b83971a14508ca711a27c875c9b6914c4f6767cf3150fb1ca6c07aa056d6`

**Visible evidence.** At lower left, nine tiles from one photograph recur in a strip. Arrows pass from that strip through one long projection bar to numbered embeddings. An asterisk and small note mark an extra embedding at position zero. The line to the classifier emerges at that end of the encoder. A separate drawing across a dashed divider expands the encoder into two residual paths. The caption identifies the additional trainable token. The page text below describes the patch projection and positions.

**Interpretation.** The difficult part is recovering which pieces of a spatial input become sequence positions and which position has a different origin. Repetition of the *content* of each crop makes the reshape recoverable. The count and order would be ambiguous with identical tile icons. The broad projection bar compresses a repeated calculation. The encoder inset spends detail on normalization order and bypasses, where identical input and output shapes would hide an architectural change. The gray fill ties the short and expanded versions of the encoder together. Thin outlined units and dark arrows preserve the flow over light fills. Spacing and the dashed rule let the inset sit close without reading as a subsequent stage. Small digits identify individual slots while the larger module name identifies the whole block.

**Mathematical binding and removal test.** The nine patch positions correspond to nine projected patch vectors. The starred zero is the additional classification input. The plus signs in the inset bind the two residual additions to specific endpoints. Removing the zero slot would make the output path appear to select the first image tile. The small mark has greater explanatory value here than a detailed drawing of the classifier.

**Transfer.** Use the correspondence when a representation has a known order. In our [context](context/figure.svg), the frame around tile 2 and the repeated pixel pattern explain how the count in the second vector position arises. In the [full drawing](full/figure.svg), the same count feeds both heads. We replace the learned projection with sums over a binary mask, use one-based row order and add no token. A shuffled or overlapping patch scheme would require its own address map.

## Reading a route and its coefficients together

[Chu, Pai and Ma, *NESTOR*, Figure 1, PDF p. 2](https://arxiv.org/pdf/2610.31818v1#page=2) · `nestor-1` · SHA-256 `bbcf944c6a1d010a89336e78fee1dc7eaea2e928ed0190e4efca170a198f4651`

**Visible evidence.** Block 3 opens into a four-column view. The fourth column opens into a route with a router, expert boxes and a sum. Pale wedges span these changes of scale. The column weights sit on the sloped arrows into the upper sum. The fourth column, its expanded operator and the fourth small grid at right share purple. The caption distinguishes two active columns out of four and two active experts out of four. It identifies the right-hand grids as causal attention maps.

**Interpretation.** Two selection decisions occur at different levels. A uniform stack would hide their nesting. Faint unused branches retain the denominator while the repeated layers fit inside a dashed outline with a multiplier. Darker edges and outlines make the active route followable. Pale fills group the operation and give the connecting wedges less visual weight than the arrows. The open space between views and larger scale labels below them let smaller edge labels stay close to the arithmetic. A second grid identifier helps recover identity even when the hue is difficult to see.

**Mathematical binding and removal test.** The column weights indexed by token and column attach to edges arriving at a sum. The expert weights attach to a different sum inside column 4. Removing either set of labels would leave the selection visible but make the two weighted combinations easy to confuse. Removing inactive columns would hide the alternatives available to that token.

**Transfer.** In our [full drawing](full/figure.svg), the expanded coefficient rows share a column index with the count vector. Column 2 shows how the same five pixels can enter one logit positively and a depth estimate negatively. The two arrows from the shared vector separate the uses of these coefficients. A solid path terminates in the returned logits. Dashed branches reach the depth estimate and the two loss operands. This borrows index continuity and local coefficients. Both heads run during training, with no sparse routing or attention. The comparison works when the inputs truly share coordinates. Separate projections or stop-gradient paths require explicit extra operations.
