# Review log · 12 December 2026

## Before drawing

I resolved and opened the following public PDF pages as images and checked the printed captions. Both SHA-256 digests matched the [register](../../knowledge/references.json). The original private crops were unavailable. Artwork rights remain unverified. No source pixels are included.

* [NESTOR v1, page 2, Fig. 1](https://arxiv.org/pdf/2610.31818#page=2). In panel a the active blue and purple paths stand out against gray columns. In b the column identities survive the change into small triangular maps. Reuse the identity of the same edge across a spatial drawing and an event. No neural routing or attention quantities enter the graph.
* [Bi-Bridge, CVPR 2026, PDF page 3, Fig. 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Hua_Bi-Bridge_Bidirectional_Diffusion_Bridges_for_Low-Light_Image_Enhancement_CVPR_2026_paper.pdf#page=3). A mountain scene persists across a strip of changing states. Blue and yellow formula fragments have local expansions. Preserve coordinates across the two maps and attach a distance rule to a particular edge. Here the ordering variable is a length, with no drift, time axis or reverse process.

## Choice and first reading

The [paired maps](comparisons/maps.png) show all links in each configuration. Comparing just two maps could miss a merger anywhere in between. The [first linked proof](comparisons/first.png) adds an exact count sweep but compresses the last jump to 4.4 pt. In the 96 dpi grayscale proof, the green and black legend strokes looked alike. B overlapped its southern edge. The map left the dashed edge unexplained.

An independent agent saw only the first color and grayscale proofs and the spatial alternative. The agent recovered the interval with effort and requested direct plateau labels, an explicit endpoint convention and an explanation of the dashed gap. The review carries no owner decision.

## What changed

* The chart now shows 128–264 m, with 29 pt per count. The preceding merger at about 127.28 m falls outside that window. The full count sweep remains in the first proof and the executable source.
* The interval is printed above the shading. Open markers show the value just before each event. Filled ones show the count at the threshold. The full event sequence determines both plateaus.
* A–B and L–M recur on the chart. The B label moved 7 pt left. A second proof still crowded the A–B annotation. Moving it up separated it from the isolate label.
* The returning reviewer could read the interval and both jumps on the third proof, but dashes still had two meanings. The final pass uses squares for isolates and circles for components. Only the absent spatial link is dashed.

## Verification

An independent agent recomputed the whole sweep with partition merging. The drawing code traverses the graph at each distinct squared distance until connection. Of the 276 pairs, 33 qualify at 140 m. The two groups are A–L and M–X. Another 39 links enter within those groups before 240 m. L–M, between (520, 300) and (760, 300), is the unique shortest of the 144 cross-group pairs. Its inclusion brings the edge count to 73. The graph changes throughout the interval even though its component count stays fixed.

The final PDF is 504 × 192 pt. The 300 dpi PNG is 2100 × 800 px. I opened the final PNG, the SVG via librsvg at 1008 px, and Ghostscript PDF proofs at 144 dpi in color and 96 dpi in grayscale. At 672 px width the two drops, open and filled endpoints, dashed gap and A–B placement remain distinguishable. The 7.5 pt supporting labels are small. Recompose for a narrower column. No print, color-vision or reader study was run.

## Feedback replay

The [brief](brief.json) has no recipe ID or history hint. The same command on an archive of 113b5e5 and on the updated package gave the following results.

| Run | Topological proposal | State sequence | Applicable pattern feedback | Illustration |
| --- | ---: | ---: | --- | --- |
| Before drawing | 8 | 4 | None | None |
| After review | 8 | 4 | graph-threshold-readout | habitat-links |

The numbers are heuristic fit scores. The feedback changes an inspection instruction, so its ranking adjustment is zero. The graph lesson applies when a state change involves a graph, connectivity and a filtration. The 7 pt B repair stays on version 1. A separate regression check removes the graph and verifies that the advice disappears. The [paper inventory](paper.json) includes a version link to demonstrate inheritance independently of the fresh brief.

This is a locally reviewed use of existing components on a new problem. It adds a worked topological example. It provides no controlled evidence of improved output quality or user preference.
