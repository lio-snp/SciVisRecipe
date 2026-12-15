# F · Where does precise position come back in?

Exposure — I read only the three supplied problem statements for this exercise. I saw no source figures, proposed designs or results.

Use a compact methods diagram. Follow the input down to the coarse context features, then back to the central two-class output. Give the four direct paths from saved features to their matching decoder stages equal prominence with the return path. A single enlarged join can explain why the finer features need cropping. Put repeated convolution details in the paragraph.

Check the square side lengths. Two valid convolutions remove four pixels per axis. Saved sides are 568, 280, 136 and 64. Pooling the last gives 32, then the bottleneck gives 28. At each join, crop the saved tensor symmetrically and concatenate channels.

| Saved side | Crop per edge | Up-convolved side | Channels joined | Side after pair |
|---:|---:|---:|---:|---:|
| 64 | 4 | 56 | 512 + 512 | 52 |
| 136 | 16 | 104 | 256 + 256 | 100 |
| 280 | 40 | 200 | 128 + 128 | 196 |
| 568 | 88 | 392 | 64 + 64 | 388 |

The final 1×1 preserves 388×388, leaving 92 input pixels per edge outside the labeled region. Show that footprint on the synthetic input. No predicted mask is needed.
