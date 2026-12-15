# Why the skip lands on half a stack

On 2026-12-15 I opened the full second page and a 4× view of [Ronneberger, Fischer and Brox, U-Net, arXiv:1505.04597v1, Fig. 1](https://arxiv.org/pdf/1505.04597v1#page=2) before drawing. The page caption identifies white boxes as copied maps. The source PDF had SHA-256 `a3172b2124f38e260dc2c7ed968d87c31bc94dbc19a42a7ab3dcbd7534319c44`. No reuse rights were verified. The source files stay outside this repository. This is a close, manually composed drawing study of a published architecture. Its values are calculated sizes, with no image data, training or performance measurements.

## What the spacing does

Follow the top row horizontally. The saved stack spans 568 pixels per side. Its dashed central window spans only 392. A long gray arrow carries this window to the white half of a shorter stack. A green arrow arrives under the blue half from a 196-square map one level down. Both sources now span 392, so their 64 channels apiece can sit side by side. Two valid convolutions reduce 392 to 390 and then 388. The teal projection changes 64 channels to two and preserves that last spatial extent.

A single sequence of named stages could show the order of computation. It would hide which part of the saved map survives. Holding each pair on one centerline makes the retained interval directly comparable with the height at the other end. The narrowing gap toward the bottom leaves the lower right corner free for the five-operation key. Gray routes are visually quieter than the short local operations even though they cover most of the page.

| Saved side | Joined side | Trim per edge | Channels after concatenation |
| ---: | ---: | ---: | ---: |
| 568 | 392 | 88 | 128 |
| 280 | 200 | 40 | 256 |
| 136 | 104 | 16 | 512 |
| 64 | 56 | 4 | 1024 |

The editable [source](draw.py) computes the two valid convolutions at each level, checks divisibility before pooling and requires each centered crop to have equal integer margins. Heights use a single linear scale within the drawing. Stack widths encode channels relative to the first convolution. Input and output use thin strokes for visibility. The white and blue halves assume equal channel counts. A sum, a padded network, unequal branch widths or a noncentral crop needs different geometry.

## Reproduce the two passes

Run from this directory, using fresh output folders.

```sh
export MPLBACKEND=Agg SOURCE_DATE_EPOCH=0
out=$(mktemp -d)
python3 draw.py "$out/first" --draft
python3 draw.py "$out/revised"
```

For another valid square input, import `draw` and call `draw(out, side=444, channels=32, classes=3)` with a fresh directory path. This gives a 260-square, three-channel result. Recheck line lengths and type for a new setting. The layout was inspected at these two sizes only.

## Local visual review

The [first pass](draft/figure.png) placed a count above every stack. Pool and up-convolution arrows ran through those repeated counts. The rotated 30² and 28² also occupied space needed by the navy arrowheads. The [revision](full/figure.pdf) keeps repeated counts on the upper row, suppresses them where vertical operations enter or leave a stack, lowers small spatial labels and shortens the gray arrows at both ends. The arithmetic is unchanged.

The source crop spans 348 × 228 pt. Both exports use this page, with a 1740 × 1140 PNG at 360 dpi. Matplotlib 3.9.2 used Arial at 7.5 pt for names and the key and 5.3 pt for counts and dimensions. The source used Liberation Sans. The local PDF embeds ArialMT as a TrueType subset. The [SVG](full/figure.svg) outlines its glyphs. The second pass and the replay of the first produced byte-identical files in each format on this machine.

I inspected both PNGs, Ghostscript color and gray PDF proofs at 144 and 96 dpi, and independent librsvg proofs at 696 px. The revised labels clear the heads and the lower joins retain their two halves. I also inspected the revision fitted to the brief's 342 pt width (224.1 pt high) at 684 px in color and 456 px in gray. The U and arrow directions survive in gray. The finest white strip, crop dashes and superscripts are hard to distinguish at 456 px. Use the vector proof to check precise sizes. This was a source-aware review by the drawer. Physical print, independent reading and owner acceptance remain unverified.
