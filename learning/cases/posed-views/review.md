# Why show two requested viewpoints?

[NeRF, Fig. 1, PDF p. 2](https://arxiv.org/pdf/2003.08934v2#page=2) · [Final](full/figure.pdf) · [Layout](draw.py) · [Geometry and rasterization](mesh.py) · [New exhibit](../../../research/scene-transfer/posed-views/applied/figure.pdf)

## What changes between the opening and the method?

The separate [reader](blind/reader.md) and [designer](blind/choice.md) received the same [sanitized question](blind/problem.md). The [freeze](blind/figure.pdf) devotes its center to a field and one viewing wedge. It explains how a camera queries the scene. The choice costs most of the supplied viewpoints and the second target. The source makes the outcome legible first. A dense square of hundred small inputs precedes pale cameras and a translucent drum kit, then two large views with different occlusions. Remove one and it is easier to mistake a new view for an enlargement. White space separates arrows from camera outlines. The original has richer occlusion cues in its hardware. Its caption states the optimization and rendering assumptions. The rays, loss and network can wait until Fig. 2 and the supplement.

## What was redrawn

Use one asymmetric mesh and a deterministic software depth buffer. Redistribute 100 poses over an upper hemisphere with equal-area heights and golden-angle spacing. The source describes random capture. The contact sheet order here has no statistical meaning. Compare the wing marking, fin, engine and wheels. The camera frusta project the same directions used to generate the thumbnails. The faded central illustration is a guide, never a supplied reconstruction. The two target directions (31°, 12°) and (−132°, 28°) lie 5.427° and 6.694° from their nearest input, checked by the coordinator on unit vectors. Both are direct renders from the same mesh. There is no optimizer, test prediction, or performance evidence.

The [draft](draft/figure.pdf) gave the center almost full opacity. The [reviewed proof](reviewed.pdf) lightened far cameras and reduced the model opacity from 0.93 to 0.58. A was the paper, B the freeze and C this reviewed proof. The [first reader](first.md) recognized the original without a key, caption or code. B better explains a particular ray. C works as a short introduction. The [second reading](second.md) caught a scientific risk. Copying the paper's optimization label implied an experiment. The final revision names the shared scene and requested views. This last wording received coordinator review only.

At 349 × 91 PDF points the study embeds Cmr10 at 7.8 pt. The SVG outlines text and embeds four rasters. The PNG is 1745 × 455. Ghostscript grayscale at 115 dpi and an independent SVG render retain the two silhouettes. Tiny thumbnails establish count and diversity only. The paper's art stays local. Redistribution rights unverified.

## Application

The [museum task](../../../research/scene-transfer/posed-views/brief.json) changes the geometry, number of poses and requests. A lens, finder and tripod carry identity through the 64 observations. The reviewer checked the distinct directions. The new [caption](../../../research/scene-transfer/posed-views/applied/caption.txt) reports nearest angular separations. It is still hard to locate an exact missing angle by eye. If that is the claim, show explicit pose coordinates or an enlarged camera detail. This exercise is exposed and carries no owner acceptance.
