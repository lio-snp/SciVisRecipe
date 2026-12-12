---
name: scivisrecipe
description: Find a missing scientific relationship in a paper, inspect references, draw an editable figure, render it, compare the proofs and record revisions.
---

# Make a research figure

Use paths relative to this file. Work in the paper's authorized output directory. Keep personal drafts, source screenshots, credentials and unlicensed art outside this repository. A digest helps find files. It cannot establish that you saw a reference or completed the figure.

## 1. Fix the claim and scale

Read the surrounding paper, captions and existing figures. Write the one inference the reader cannot yet make. Record placement, final width in points or mm, available inputs, sample identifiers, units, selection rule and evidence class. Separate calculations, measurements, illustrations and hypotheses. If the existing view already answers the question, explain why. Respect a request for proposals only.

Use [the paper guide](docs/survey.md) and [the seven dimensions](knowledge/index.json). For example, from this directory run

```sh
python3 scripts/find.py --position introduction --role expose_failure --object time_series
python3 scripts/find.py --reference user-ref-11
```

Open the returned full recipe, its parents in [the seed catalog](knowledge/recipes.json), [feedback](knowledge/feedback.json), [design tokens](knowledge/design.json), actual rendered example and review. Read the corresponding source code to understand how identities and dimensions are preserved. An index hit alone is insufficient.

## 2. Look at the source figures before drawing

Choose a small set by scientific relationship. Resolve IDs in [the reference register](knowledge/references.json). Open the publication page or authorized original **as an image**. Check the locator against its caption. Record date, actual version and page, visible structure, a relationship to borrow, what would be misleading to copy, and rights status. Record an unavailable image as unseen. If possible inspect another relevant source and identify it explicitly. Never label an audit transcription, URL, text extraction or someone else's inspection as your own viewing.

## 3. Compare perspectives

Offer two different ways to expose the same relationship, such as tracing a single forecast first or starting with joint error geometry. Choose using the claim and the evidence. Specify the main scene, reading order, spatial allocations, correspondence versus transformation, coordinates, local equations, missing data and alternative. Reserve details of fitting and calibration for Method when the introduction only needs the failure.

Select the section profile and a compatible layout in [the design guide](docs/design.md). Record resolved fonts, sizes, strokes, markers, fills, arrow meanings, formula bindings and gaps at placement scale. Use frames to group related operations, color to preserve identities and density for genuine structure. Matched panels, strong color and nested boxes can be appropriate. Keep the manuscript caption and review notes outside the artwork.

## 4. Draw and render

Create an editable source and a recipe alongside it. Use the same input throughout linked views. Compute counts, transforms, equations and mappings where possible. Preserve measured observations exactly. Identify synthetic data in the artwork or caption. For a local rehearsal use a fresh destination, for example

```sh
python3 scripts/render.py residual-shell --out /tmp/scivis-proof
```

This regenerates the documented example. For new work build the requested figure with the paper's data and a new source. Export PNG, PDF and SVG at the intended dimensions. Preserve aspect and physical type size. Check the PDF page, fonts and SVG rendering independently.

## 5. Inspect, revise and record

Open the actual proofs in color and grayscale at placement size. Compare with the selected reference images and the intended reading order. Follow a specific example across every view. Check scales, denominators, arithmetic, uncertainty, overlap, arrow endpoints, equation glyphs, contrast and redundant encodings. Write down what failed and why. Edit the source, regenerate all outputs and reopen them until the issues are resolved or explicitly reported. Keep a dated [review record](knowledge/reviews.json) linking the exact files, references, profile and limitations. Report which inspections could not be done.

For catalog changes, use a new variant ID with parents. Preserve previous recipes, index the new variant, record feedback and freeze the reviewed inputs and outputs by checksum. See [review practice](docs/review.md). Run `python3 scripts/validate.py` and the relevant tests. Deliver the figure, editable source, recipe, caption, reproduction command and actual visual findings. Reserve acceptance for the owner's decision and efficacy for controlled evaluation.
