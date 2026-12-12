# Evidence for a figure revision

## Reference inspection

Search [the register](../knowledge/references.json) with `python3 scripts/find.py --reference "matrix"` or an exact ID. Each original record is located by the observation file, its record ID and its original filename. The authorized original library locator stays with the owner. The audit's inspection fields and status describe the earlier observer. None of the fourteen supplied rasters or the rejected screenshot was available here. We used the written rejection in [feedback](../knowledge/feedback.json).

The following publication pages were opened as images before drawing. Each publication view records a PDF checksum, locator, observations and confidence. The [adaptation ledger](../knowledge/adaptations.json) records what each example borrowed and where the analogy ends. Similarity does not verify that an uploaded crop was identical. No artwork reuse rights were established. Follow the links for inspection and keep any local proofs outside the repository.

| Audit ID | Inspected public figure | Design decision |
| --- | --- | --- |
| 11 | [Lee et al., Fig. 1, p. 1](https://arxiv.org/pdf/2603.19158#page=1) | Connect examples to specific locations in one scene. Replace the conceptual landscape with signed residual coordinates. |
| 05 | [Hua et al., Fig. 2, PDF p. 3](https://openaccess.thecvf.com/content/CVPR2026/papers/Hua_Bi-Bridge_Bidirectional_Diffusion_Bridges_for_Low-Light_Image_Enhancement_CVPR_2026_paper.pdf#page=3) | Pair state changes with local mathematics. Leave diffusion-specific terms in their original setting. |
| 02 | [Chu, Pai and Ma, Fig. 5, p. 9](https://arxiv.org/pdf/2610.31818#page=9) | Align rows and values across representations of an object. Recalculate every coefficient for the new example. |
| 04 | [Chu, Pai and Ma, Fig. 1, p. 2](https://arxiv.org/pdf/2610.31818#page=2) | Expand a selected operation and maintain identity between the overview and matrix. Preserve the toy gate's actual branch count. |

## Proof at final width

These commands reproduce the archived bundles. Omit `--style legacy` for new defaults. See the [current comparison](typography.md) for the separate proof set.

[The review manifest](../knowledge/reviews.json) records the environment, measurements and reviewed files. Use the example's `review.md` for the visual observations. Run these commands from the repository root with Ghostscript and librsvg available to reproduce the screen proofs in a scratch directory.

```sh
proofs=$(mktemp -d)
python3 scripts/render.py all --style legacy --out "$proofs"
for dir in "$proofs"/*; do
  gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -dTextAlphaBits=4 -dGraphicsAlphaBits=4 -r144 -sOutputFile="$dir/color.png" "$dir/figure.pdf"
  gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pnggray -dTextAlphaBits=4 -dGraphicsAlphaBits=4 -r96 -sOutputFile="$dir/gray.png" "$dir/figure.pdf"
  rsvg-convert -w 1008 "$dir/figure.svg" -o "$dir/svg.png"
done
```

Open all three proofs and the original PNG. The PDFs have a 504 pt width. At 144 dpi this gives 1008 pixels, and at 96 dpi it gives 672. Screen dimensions depend on the display. These checks do not establish physical print quality, color-vision accessibility or readability at another width. The two smaller views on the right of the motivation graphic needed more space than the initial design heuristic allowed. The main plane takes about 61% of the width and the two traces share its scientific role.

The initial SVG exports used live text. Independent rasterization in librsvg overlapped the math glyphs in all three examples. Switching to vector outlines restored the equations. Edit Python for live labels and use PDF for embedded text. Each source contains its own data construction and calls the page helper in [render.py](../scripts/render.py). The [design resolver](design.md) supplies the text roles, palette, states and connector semantics. Inspect the resulting `resolved.json` alongside the drawing source. Check that correspondence and magnification remain unheaded and operations point to their outputs.

## Opening scenes and local text

[Placement review](scenes.md) extends this procedure to the new image, surface, lettering and crossing proofs. Each scene keeps its initial drafts and export records. Use the independent gray and SVG checks above at the correct column width. File identities live in [the placement manifest](../knowledge/placements.json).

## Study proofs

See [the paired proofs](../stylebook/studies/index.html) and their case-specific reviews. Run the [replay commands](../README.md#reproduce-and-inspect) in fresh destinations. For single-column proofs change the SVG raster width to 336 px. The corresponding PDF width is 252 pt and a 144 dpi proof measures 504 px. Keep the 672 px SVG comparison and the 1008 px PDF comparison for 504 pt figures. PNG height is quantized to whole pixels. PDF MediaBox and SVG viewBox specify the exact page.

The [study manifest](../knowledge/placements.json) pins the editable sources, notes, original sketches and actual exports. After inspecting a revision, check the PDF fonts, SVG outlines, dimensions and visible reading separately. Record the version and local limitations. Update only reviewed entries. Run `python3 scripts/studies.py` to refresh the case and audit pages. Regenerate affected galleries via the [preview guide](preview-type.md) when links change. The validator checks integrity and stale pages. It cannot evaluate a visual argument.

## Keep reviews attached to the right version

1. Start a candidate outside the reviewed collection. Record a versioned ID, parent links, placement, profile, evidence, alternative and limitations. Put new observations and feedback under distinct IDs. Preserve the rejected alternative and the reason it failed.
2. Render, inspect, compare and iterate. Record source page, actual viewing status, local bindings, size, visible defects, changes and remaining limits. A record with a null publication view supplies an audit lead only.
3. Add a reviewed bundle in its own example directory. Include `draw.py`, a complete `recipe.json`, `resolved.json`, the three exports and a dated `review.md`. Index its seven dimensions and link the feedback. Register the measured dimensions, profile, inspected sources and SHA-256 hashes in the manifest after reviewing the exact files. Use `shasum -a 256` or Python's hashlib. Check every affected example after shared renderer or design changes. Different fonts, versions or platforms can change bytes and require a new review.
4. Run `python3 scripts/validate.py` for the offline structural gate and `python3 -m unittest discover -s tests -v` for retrieval, lineage, style behavior and arithmetic. Neither command grants acceptance. Record an explicit dated owner decision with version and scope before marking a reviewed example accepted.
5. Freeze the paper's chosen version in the paper workspace with the recipe ID, revision, design tokens, source, evidence, environment, export checksums, caption and decision. Keep private inputs there. Link a new variant when the scientific setting changes.
