# First reading

I recognized PointNet, especially the familiar blue and cream diagram in L and M. I cannot identify the provenance of individual images. I read them in K, L, M, N order.

- **K.** I saw the chair and orange row first. The local point survives the pooling detour because its feature is kept separately and joined to a repeated global vector. The channel highlights explain the max well. The bottom sentence reads clearly, though “given labels” made me read the colored chair as ground truth. The two auxiliary nets took a second pass. Crisp, slightly crowded teaching figure.
- **L.** The blue classification pipeline dominates. The two dashed paths explain where the segmentation head gets its 1088 inputs. I had to infer the broadcast and briefly read the dashed T-Net callouts as additional computational branches. Conventional, clean technical schematic with small rotated labels.
- **M.** I saw essentially the same two networks as L, with the same strengths and ambiguities. The text and thin edges look rougher at this size. I prefer L for reproduction.
- **N.** My eye followed the red feature straight across to the part scores, then down to the green max and back up to the joined rows. Permuting points preserves the global descriptor and permutes point scores with them. I initially wondered whether the circled point beside the chair was detached. The two equations make the intended distinction precise.

**Preference — N.** I would use it in a paper explaining pointwise prediction. The uninterrupted row path, repeated green block and two equations let me verify the argument quickly. K is a close second and explains channelwise pooling more explicitly. L and M foreground the classification architecture most clearly.
