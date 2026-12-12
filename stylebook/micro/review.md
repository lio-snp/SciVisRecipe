# Local preview review · 2026-12-12

**Scope.** The 50 diagrams in this directory are editable SVG sources. Each shows one local relation using original synthetic inputs. Guidance and links to the L2 object catalog live in [micro.json](../../knowledge/micro.json). The five existing IDs in [components.json](../../knowledge/components.json) identify concrete examples as well as the gallery sections. Each is counted once. The section names do not add assets.

**Reference boundary.** Before drawing, I opened rasterizations of the repository examples at 800 px wide. In *residual-shell* keyed marks join a trace to a point, in *spectral-filter* a length sits beside its vector, in *patch-router* a selected tile persists through a detail view, and in *habitat-links* the condition is bound to an edge. These illustrate identity, quantity, magnification and conditions respectively. The examples do not determine a universal heading or font. These observations concern the local examples only. No third-party original was inspected or reproduced for these sketches.

**Inspection.** I rendered every preview with librsvg at its native 300 × 120 CSS pixel dimensions and examined contact sheets in color. After revision I inspected all 50 in color and grayscale. A stencil center needed an open ring, a graph center needed stronger emphasis, the tangent needed the analytical slope, and one gain label crossed the other curve. The second pass exposed mismatched horizontal levels in the hysteresis sketch and weak grayscale contrast around the changed pixel. I corrected both SVGs and reopened both in color and grayscale. The two sweep arrows now follow their plateaus, and the outline can be traced around the changed cell in both crops.

For an arithmetic check, the pooled-rate example has six filled circles in eight and one in two, yielding seven in ten. In the denominator example two filled circles remain as the eligible count falls from eight to four. The enlargement changes a 36 × 30 extent into 90 × 75 while preserving relative positions.

**Limits.** A local screen inspection does not establish a print result, independent review, owner acceptance or efficacy. The thumbnails use editable live text with a CSS font fallback. Recompose labels using the chosen publication typography when adapting a diagram. Carry the synthetic disclosure into the caption if a sketch is shown as an illustration.

To edit a pattern, change its SVG and update the matching record, including accessibility text where relevant. Run the following from the repository root. The index builder now refreshes typography from each text role. Keep authored spans and accessible labels synchronized. See the [live type review](../../docs/preview-type.md) for the latest placed checks.

```sh
python3 scripts/micro.py
proofs=$(mktemp -d)
for src in stylebook/micro/*.svg; do
  rsvg-convert -w 300 "$src" -o "$proofs/$(basename "$src" .svg).png"
done
```
