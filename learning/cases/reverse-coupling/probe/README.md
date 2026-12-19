# Recover an instrument signal from a transmitted pair

[PNG](figure.png) · [PDF](figure.pdf) · [SVG](figure.svg) · [Caption](caption.txt) · [Editable inputs](brief.json) · [Drawing code](../../../../scripts/transfer.py)

The method question is how a receiver can recover a signal without saved settings. A scalar equation suffices to compute the answer. The two aligned paths show something additional. Both settings are available again on receipt, and each inverse operation must undo its own forward operation in reverse order.

## Source and change of setting

On 19 December 2026 I opened the page raster of [Dinh, Sohl-Dickstein and Bengio, Fig. 2, PDF p. 4](https://arxiv.org/pdf/1605.08803v3#page=4), checked the caption and read equations (4) and (5). The paired directed graphs preserve the first component and branch from it into two operations on the other. Diamonds identify endpoints. Forward and inverse traversals run in opposite vertical directions. Artwork rights are unverified. The source is linked only.

The synthetic transmitter uses a different law. For a dimensionless pair, the gain is **1 + 0.5p** and the offset is **2p**. At pilot p = 3 they evaluate to 2.5 and 6. On the upper path the signal 8 becomes 20 after scaling and 26 after translation. On the lower path start at the right. Read the unchanged 3, recompute both settings, subtract 6 and divide 20 by 2.5 to recover 8. Dividing 26 first and then subtracting 6 would yield 4.4. Omitting either branch would leave a setting with no visible source.

## Reproduce from the repository root

Use a fresh output directory. The last command should fail before creating any artwork.

```sh
p=learning/cases/reverse-coupling/probe
q='How can a receiver recover a signal without storing the corrections?'
python3 scripts/find.py --query "$q"
python3 scripts/find.py --query "$q" --inspect reverse-coupling --inspect shared-context
python3 scripts/find.py --task "$p/brief.json" --json
work=$(mktemp -d)
python3 scripts/transfer.py "$p/brief.json" --out "$work/drawing"
python3 scripts/find.py --task "$p/missing.json" --json
python3 scripts/transfer.py "$p/missing.json" --out "$work/withheld"
```

[Selection record](selection.json) captures the input hash and projections of actual command outputs. On c956681 the unnamed brief selected only typed-flow. The same composition and score now support the specific bound graph. The other inspected precedent distributes a shared summary to local addresses. That operation alone gives no inverse.

Change pilot, signal or slopes in the brief to reuse the synthetic linear settings. [Removing the received pilot](missing.json) preserves the generic composition but withholds the drawing. A changed pilot, zero or negative gain, a missing dependency or a changed operation order also blocks this example. Unit gain and zero shift are excluded here because one visible step would collapse. The source uses an exponential parametrization. Our positive-gain check applies only at the supplied pilot.

## Local review on 19 December 2026

I knew the expected result and inspected the native PNG, the PDF at 144 dpi in color and 96 dpi in gray, and the SVG at 336 px width. The initial offset text floated away from the arrow. Moving both settings to a consistent 5 pt from their branches made their owners visible. At 252 × 152 pt the lower arrowheads, minus and division dots remain distinguishable in grayscale. The PDF embeds STIXGeneral regular and italic for the all-math graph. The SVG uses outlines. The caption supplies traversal names. Long operands require reflow.

[Resolved inputs](resolved.json) record the academic settings and both independently evaluated parameter pairs. A second local run reproduced all three exports byte for byte. This exposed exercise supplies no independent reading, physical print check, author approval or evaluation of retrieval quality.
