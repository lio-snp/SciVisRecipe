# How does a requested output site select a different location in an unchanged source field?

[Spatial Transformer Networks, Figure 2, PDF p. 3](https://arxiv.org/pdf/1506.02025v3#page=3) · Method. A short horizontal content route and a second path through the learned transform meet at the sampler. Both start at the input. The blue network stops at the parameters. A green grid operation sends coordinates down to the gray sampler. Tilted side images expose the change of pose. Module names and the variables are embedded. The page caption describes the branch semantics. Only the source link and observations are retained. Rights to redistribute its artwork were not established.

## What survived the comparison

A2 ties a particular address to both images. A backward arrow risks suggesting value feedback. E01 suggested the B2 magnifier. Four neighbors explain interpolation but conceal the address field. B3 retained E07’s index logic without a visual lead. Its center marker lies on the middle stroke. The source and C1 communicate a whole replaceable unit more directly. C3 enlarges the front planes and tracks a different, off-center read at the upper tip.

**Reader.** A for the marked address, B for module order. The paper best distinguishes the whole component. Recognition of the layout is possible. The source splits values from addresses and encloses one replaceable module. B separates lattices but not their relation to the actual stroke. C3 sacrifices the outer module boundary for a traceable read. See the [frozen choices, alternatives, reversal checks and lookup attempts](study.json). A separate model reader made these judgments. Familiarity with the paper is possible.

**Check.** For output g=(0.24,0.48), input p=(0.2108,0.2016) gives about 0.94476. Checked all 2601 samples to 0.000009. All sites were checked with positive y upward, array indices downward and a bilinear gather. The backward address map rotates the sampling lattice. The visible F changes in the opposite sense. The input passes unchanged to the sampler before interpolation.

**Placement.** The first projected faces had dark corner wedges. Clip them to the intended planes. C3 separates the input symbol from the upper branch and shortens the label inside the grid generator. This trades the component outline for a more legible marked read. Each full candidate occupies 300 × 122 PDF points. [External manuscript text](placement.tex) is typeset independently of the drawing. The reproduction is a synthetic exercise. No model was trained.

## A different use

Follow one output site back to a source address. Carry the original value path independently to the sampler and show the result. An explicit pullback, a field, a valid domain, coordinate convention, interpolation or exact sample semantics and one target location. Never reverse the address map or conflate addresses with values. A supplied transform is not evidence that a model inferred it. For a forward scatter show deposits and collisions. When no transform is known, report corresponding landmarks only.

![Synthetic application](probe/figure.png)

An integer detector shift of (5,-3) sends output (11,10) to input (6,13), returning 65.55. No interpolation in this use. Withhold without the shift. [Before, after and missing input](probe/selection.json). Index tracking helps, but a periodic fold does not supply a detector offset. The application is the reviewed visual precedent. The three author-comparison variants stay outside the default pool.

## Replay

Run from the repository root. The generator writes the numerical inputs in a fresh directory. Inspect the PNGs in `options` and the compiled manuscript at placement. The checksums in the record belong to this machine. Font and library changes may change export bytes.

```sh
p=learning/cases/inverse-address
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$p"/placement.tex "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py && pdflatex -halt-on-error placement.tex)
python3 scripts/find.py --query 'Which detector pixel provides a particular registered read?' --inspect inverse-address --inspect cycle-fold
python3 scripts/find.py --query 'Which detector pixel provides a particular registered read?' --source-notes --inspect inverse-address
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/selected"
python3 scripts/find.py --task "$p/probe/missing.json" --json
```
