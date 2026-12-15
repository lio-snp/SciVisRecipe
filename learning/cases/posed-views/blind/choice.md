# View synthesis from posed observations

A graphic earns its space here because the distinction between new content and a change of viewpoint is spatial. A reader can check the same airframe, roundel, propeller and landing gear across views before encountering any method details.

## Alternatives

1. A contact sheet of observed images with one empty cell replaced by a proposed view makes the visual prediction task obvious. It leaves the role of camera pose ambiguous and could be read as image interpolation in an ordered sequence.
2. **Selected.** Connect three observed views to their actual locations on a single upper hemisphere. Emphasize one other location and its bundle of rays, with a larger simulated target alongside. The central airplane gives a common frame of reference. The formula belongs to that scene. The caption carries the fitting condition so the figure does not turn into a training diagram.

## External caption

**Novel-view synthesis.** Given 100 RGB images of a static object and their camera poses on the upper hemisphere (three views shown), fit one continuous field using only agreement with those images. The field maps position **x** and viewing direction **d** to density σ and color **c**. Integrating along rays from a different pose gives the requested view (green). All images here are procedural illustrations of one toy biplane. The simulated target is illustrative and does not show a prediction from a trained model.

## Exposure and scope

The only task-specific source consulted was the supplied problem.md. No paper, outside image, project contents, experimental data, training or inference informed this design. The illustrations use one hand-authored mesh and an orthographic depth-buffer renderer. The large central view represents the scene content. The camera geometry, spiral placement and ray bundle are schematic. Occlusion of some pose markers by the object is intentional.

## Proof and reproduction

Run `python3 draw.py` with NumPy, Matplotlib and Pillow installed. The first PNG showed clipping at the left of the heading and a tangent between the propeller and the horizon. I shortened and shifted the heading and raised the central plane by 5 TeX points. I inspected the revised 1718 × 722 px PNG and a reduced 574 × 241 px screen proof. The three observed poses, one query, connecting lines and equation remained distinguishable. The actual PDF MediaBox measures 343.711 × 144.458 PostScript points, equivalent to 345 × 145 TeX points. Text and geometry are vector elements in the PDF, with raster aircraft rendered from the editable source. No paper print or reader test was performed.
