# Two displays between gauge reports

[PNG](figure.png) · [PDF](figure.pdf) · [SVG](figure.svg) · [Caption](caption.txt) · [Editable inputs](brief.json) · [Drawing code](../../../../scripts/transfer.py)

The question in this synthetic opening is whether identical logged levels imply identical behavior while a gauge is offline. Following only the reported points loses both the duration of the disagreement and the correction when the gauge returns. An overlay would hide every shared departure. Two aligned strips preserve both approaches on a common scale.

## Source and change of setting

On 19 December 2026 I opened a page raster of [Rubanova, Chen and Duvenaud, Fig. 1, PDF p. 1](https://arxiv.org/pdf/1907.03907v1#page=1) and read its caption. Four model strips share uneven vertical guides. Hidden dimensions share a strip. The caption qualifies what a horizontal path means for an ordinary RNN. The paper supplies a spatial comparison, no simulated tank readings. The source is linked only. Artwork rights are unverified.

Keep the shared clock and replace hidden dimensions with one synthetic level in liters. Align reports at 0, 2, 7 and 10 hours and preserve the 2:5:3 gap lengths. Black open and filled circles locate the two limits. A black vertical segment joins the limits. Purple lines use the simulator's piecewise linear law through every supplied interior sample. Immediately before hour 7, the held display reads 7 L and the flow estimate 2 L. Both then read 9 L. Removing the lower path conceals the 7 L correction.

## Reproduce from the repository root

Use a fresh output directory. The last command should fail before creating any artwork.

```sh
p=learning/cases/event-clock/probe
q='Do equal gauge entries hide different levels while the radio is offline?'
python3 scripts/find.py --query "$q"
python3 scripts/find.py --query "$q" --inspect event-clock --inspect nested-forecast
python3 scripts/find.py --task "$p/brief.json" --json
work=$(mktemp -d)
python3 scripts/transfer.py "$p/brief.json" --out "$work/drawing"
python3 scripts/find.py --task "$p/missing.json" --json
python3 scripts/transfer.py "$p/missing.json" --out "$work/withheld"
```

[Selection record](selection.json) preserves the input hash and projections of actual command outputs. On c956681 the unnamed brief offered only the generic time-alignment composition. The same brief now binds a specific view after ranking. Scores are unchanged. The other inspected precedent concerns subtraction on an input grid and addition on a separate forecast grid. It cannot identify both limits here.

The renderer accepts two commensurate synthetic displays, one holding and one moving, with common varying report values, a strictly increasing irregular clock and interior states in every gap. Change the samples and units in the brief to reuse it. [The counterexample](missing.json) removes the moving display's middle interval values. The generic composition remains available, the bound view disappears and the renderer abstains. Event observations alone justify isolated marks.

## Local review on 19 December 2026

I knew the expected result and inspected the native PNG, the PDF at 144 dpi in color and 96 dpi in gray, and the SVG at 336 px width. The first proof crowded the smallest jumps and left the low endpoint between sparse ticks. Increasing the height by 12 pt, reducing endpoint diameter from 3.6 to 3.2 pt and using two-liter ticks separated the endpoints and located the 2 L dip. At 252 × 184 pt the final PDF embeds ArialMT. The SVG uses outlines. The 336 px proof still distinguishes the two approaches. Thin guide lines are secondary. The first version printed the model names above the axes. The revised renderer reads the actual row order into the external caption. The plot retains scales, units, event guides and limits. I opened the revised PNG, PDF and SVG and checked the row mapping after reversing the input. The original version remains in 9fcb7e3.

[Resolved inputs](resolved.json) pin the applied academic settings and values. A second local run reproduced all three exports byte for byte. Recheck dense clocks, long names, close or coincident limits and changed units at placement. This is an exposed transfer exercise. No physical print, independent reading, owner acceptance, efficacy or model accuracy was assessed.
