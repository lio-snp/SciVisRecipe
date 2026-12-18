# Two risk curves at the same operating points

![Two populations with seven and five tested settings and ties at full acceptance](figure.png)

**Manuscript caption.** Synthetic selective risk among accepted inputs, for populations A (left) and B (right). Squares denote joint selection and circles denote thresholding by score. At full coverage the nested marks represent ties at 6.82% and 3.56%, respectively. Segments connect the tested settings. The populations use different scales. Match heights within each panel. At equal coverage the accepted inputs may differ.

[Geifman and El-Yaniv, Fig. 2, p. 7](https://proceedings.mlr.press/v97/geifman19a/geifman19a.pdf#page=7) motivates the paired readings. The legacy [source study](../README.md) and its [reconstruction](../full/figure.png) remain available for provenance. This revision uses the same [12 synthetic rows](../blind/packet/synthetic.csv). It makes no claim about the published methods. No publisher artwork is included.

The first preview obscured three small gaps at low coverage. Increasing the panel height and sizing the marks against the smallest gap retained the true coordinates. Each exact tie gets a circle inside a square. A single key serves both populations. In A, the score-minus-joint gap falls from 0.48 percentage points at 90% to 0.39 at 95% before closing.

Run `python3 learning/cases/operating-points/current/draw.py` from the repository root. An optional output directory keeps the checked files intact. The source applies the shared first-drawing packet and reads the sampled-pair marks. The drawing agent checked PNG, SVG and color and grayscale PDF proofs at 440 × 190 pt on screen. The PDF embeds ArialMT. There is no mathematical text. Owner approval and print legibility remain open.
