# How far can one local operation reach?

[Radford et al., Fig. 1, page 4](https://arxiv.org/pdf/1511.06434v1#page=4) embeds the complete generator as one raster. Spatial extent grows while channel depth contracts. Dashed guides live inside that progression. The paper caption stays outside. The v2 record in the catalog is prior observation of the same work. Only this first complete reconstruction counts.

## Two questions with different evidence

The overview needs tensor shapes. Exact overlap also needs kernel, stride, alignment and boundary treatment. With the invented padding convention, an input coordinate i reaches 2i − 2 through 2i + 2, clipped at the output edge. The output extent doubles. The source page does not establish that exact padding convention. Illustrative shapes do not encode physical volume, learned weights or output quality.

One repeats the source's translucent supports. The guides are schematic, not a continuous pixel trajectory. Two expands one transition. Three, the selected reconstruction, puts two interior sites below the overview. For (1,1) and (1,2) the overlap is five rows by three columns. The detail no longer has direct links to its parent. Shortening the final prism cleared clipped labels during review.

The independent reader preferred B for the marked first operation and a clipped edge example. A also explains overlap, with a diagonal pair sharing nine sites. B's two neighbors share fifteen. They instantiate different positions under the same rule. Reverse tracing and an intersection exercise were tried and rejected. The selected arrangement predates retrieval. See the [study](study.json).

The [survey probe](probe/brief.json) reverses the change of scale. It traces one final site to an exact 8 by 8 patch through three disjoint twofold reductions. The lower labels describe the whole representation. Blue numbers apply only to the footprint. Refuse this construction for overlapping kernels or unknown alignment.

## Replay

Start at the repository root. The [selection record](probe/selection.json) compares the same brief at baseline and after binding. The eligible composition and score stayed fixed. These are in-session synthetic exercises. No external validation or author acceptance.

```sh
p=learning/cases/tile-support
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py)
cmp "$p/data.json" "$work/art/data.json"
python3 scripts/find.py --query 'How far does a coarse site reach in the original survey?' --inspect tile-support
python3 scripts/find.py --query 'How far does a coarse site reach in the original survey?' --source-notes --inspect dcgan-support-v1
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/transfer"
python3 scripts/find.py --task "$p/probe/missing.json" --json
```

The editable reconstruction writes three clean PNG, PDF and SVG sets under `art/options`. Keep captions in the host document. The reusable transfer comes from the structured entry point. Only that reviewed illustration is available as a visual precedent.
