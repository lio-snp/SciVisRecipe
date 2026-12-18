# What changes when the choice of run is fixed?

![Three levels of choice on the same radius grid, with a single family key](figure.png)

**Manuscript caption.** Synthetic certified accuracy out of 500 cases. From left to right, select the best run at each radius across all scales, select the best run at each radius within each scale, then keep the designated run at each scale. Family A has two runs per scale and family B has one. Each pair of curves drops to zero at its scale limit. Labels identify those pairs. The first two views select on the displayed aggregate counts.

[Salman et al., Fig. 2, p. 7](https://proceedings.neurips.cc/paper/2019/file/3a24b25a7b092a252166a1641ae953e7-Paper.pdf#page=7) supplies the order of comparisons. The [source study](../README.md) and [reconstruction](../full/figure.png) preserve the earlier design. All nine [constructed runs](../blind/packet/synthetic.csv) retain their original 401 settings and denominators. The designated IDs belong to this illustration only. No publisher artwork is included.

The revision extends the left plot to radius 4 to align all three axes and show the final zero tail. Blue solid and black dashed curves identify the same two families throughout. The first proof put the last scale labels across the right frame. Anchoring them inward cleared the boundary. Near ties still require the values. At radius 0.25 and scale 0.50, the optimum for A is 272/500, its fixed run is 239/500 and B remains at 249/500. The script checks this reversal.

Run `python3 learning/cases/selection-scope/current/draw.py` from the repository root. An optional output directory keeps the checked files intact. The source reuses the original study's count checks and applies the shared first-drawing packet. The drawing agent reviewed PNG, SVG and color and grayscale PDF proofs at 504 × 156 pt on screen. The PDF embeds ArialMT and STIXGeneral Regular and Italic. Owner approval and print legibility remain open.
