# What changes the gain and what carries the signal?

[Squeeze-and-Excitation Networks, arXiv v1, Fig. 1, PDF p. 2](https://arxiv.org/pdf/1709.01507v1#page=2) sends the same tensor into a compact global descriptor and along a direct route to the output. A short weight vector corresponds to the planes of a full volume. Shape labels and operator symbols belong to the form at (89.934, 632.436, 510.058, 719.806) in PDF points. The block name belongs to the page caption. The source face is unverified. The original artwork is not distributed here.

## What changed after looking

I expected a multiplication diagram alone to explain the block. The original communicates spatial collapse by changing the size of the object on only one branch. A1 and B1 both made the operation explicit, sacrificing the dimensional overview. The independent reader preferred B1 before and after captions. Its labels explain which maps bypass pooling. A1 uses larger samples and labels the incoming scalar more precisely. B1's arrow carries the vector symbol where a channel subscript would be clearer. Its masked region covered almost everything. A later check hid only the direct line, leaving the weight calculation intact but the local operand hard to trace.

B reviewed five logic records only. Shared context, crop and join, channel sum, causal reachability and window scaling supply different checks on identity and dependence. B2 compared equal means and B3 displayed all products. Neither explained the source of the gates as directly as the pre-search fork. The reader's preference cannot be credited to retrieved artwork.

C1 keeps four color identities across a short descriptor and a volume. Width letters initially collided with the perspective edges. These strips are historical evidence only. C2 isolates one slice but equal color can imply an unchanged value. C3, our choice for a worked example, shows the actual attenuation of channel 2 at six sites using one intensity scale. Retain the source for a dimensional overview.

[Brief](problem.md) · [Synthetic maps and matrices](data.json) · [Frozen choices and review](study.json). The generator fixes four 2 by 3 maps and two matrices. No randomness. Channel means are (2, 1, 1, 1). ReLU gives (1.5, 1) and the independent sigmoids yield gains of approximately (0.818, 0.269, 0.622, 0.378). Both peaks in map 2 go from 2 to about 0.538. The full vector enters the mapping, but particular gains can ignore some inputs. Here map 4 can affect gain 2 and map 1 cannot. This corrects an overbroad reading of the preliminary caption. No input-to-feature transform was measured.

## Transfer to audio control

![A common controller adjusts each local track](probe/figure.png)

Three invented waveforms use a common scale. Each row and column of the matrix follows sorted track IDs. Apply a sigmoid to the matrix times the mean-square vector. Multiply each original track by its own scalar. Perturbing B changes A's gain without adding B samples to A. The bracket groups the products because an arrow ending above the first one looked specific to A. A truncated coefficient row blocks rendering. A mixer that combines waveforms needs another operation. Use three to 32 synchronized samples per track and one-character identifiers.

## Replay

Start at the repository root. The [selection record](probe/selection.json) compares the same brief at baseline and after binding. The eligible composition and score stayed fixed. These are in-session synthetic exercises. No external validation or author acceptance.

```sh
p=learning/cases/track-gains
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py)
cmp "$p/data.json" "$work/art/data.json"
python3 scripts/find.py --query 'Does the joint controller also mix the individual waveforms?' --inspect track-gains
python3 scripts/find.py --query 'Does the joint controller also mix the individual waveforms?' --source-notes --inspect se-control-route
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/transfer"
python3 scripts/find.py --task "$p/probe/missing.json" --json
```

The editable reconstruction writes three clean PNG, PDF and SVG sets under `art/options`. Keep captions in the host document. The reusable transfer comes from the structured entry point. Only that reviewed illustration is available as a visual precedent.
