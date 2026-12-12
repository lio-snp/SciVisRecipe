# Does the input still matter?

[Brief and data](brief.json) · [Actual retrieval](selection.json) · [Source](draw.py) · [Settings](resolved.json) · [PNG](figure.png) · [PDF](figure.pdf) · [SVG](figure.svg)

**Caption.** In this toy structural model, setting the gate to 1 removes its incoming dependency on the input. With the same input of 3 and the same output rule, the output changes from 9 to 4. The direct path remains in both worlds.

## Agent review · 2026-12-12

| Dimension | Finding |
|---|---|
| Scientific fidelity | The original gate equals 6. The clamp replaces its rule. The output still adds input and gate, so changing the input after clamping would change the output. No empirical effect is estimated. |
| Argument | Following the upper bypass on each row shows why disabling one dependency fails to eliminate all input sensitivity. |
| Perspective | Matched intervention is eligible because the structural rules and fixed input are specified. A numerical difference bar could show the change in output but would hide which incoming edge was cut. |
| Reference transfer | [02](../README.md#inspected-references) keeps corresponding operations aligned across two predictors. Here both rows share positions and ports. The causal interpretation comes only from the stipulated rules. |
| Compression | One shared output equation below the rows. A cross occupies the former dependency's position. No extra network boxes. |
| Text and formula | The conclusion gives a standalone reader the point. Checked the do operator and output signs. The heading exports as STIXTwoText, the conditions as ArialMT and the math as DejaVu Sans including oblique variables. |
| Placement | At 252 × 132 pt the first version's two horizontal arrowheads collided with the y glyphs. Shortening each result to its value and moving the common rule below restored clearance in all three formats. The cross survives at 336 px in gray. |
| Preference | One regular conclusion is justified by the standalone use. The repeated conditions stay short. No owner rating. |

**Future use.** Preserve unchanged paths when explaining a structural intervention. The relocated equation is a local revision. Without a defensible model, follow [the shift decision](../shift/review.md).
