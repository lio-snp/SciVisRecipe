# How live sketches use the type system

Live SVG means editable text. The sketches explain geometry and bindings. For manuscript typography and color use the [current first drawing](first-draw.md) and consult [reuse limits](reuse.md).

The [symbol catalog](../stylebook/primitives/index.html), [local relationships](../stylebook/micro/index.html), [compositions](../stylebook/compositions/index.html) and [proposed plans](../stylebook/recipes/index.html) use editable, live SVGs. Open an item marked **In context** to see the related scientific task, its local construction and the [complete figure](../stylebook/studies/index.html). The **Scope and gaps** links describe what each older miniature actually shows.

For a manuscript, start with the editable source beside a placed proof. The four previously worked cases in the Recipe gallery now display the historical `stylebook/auto` SVGs. Their PDF, SVG and PNG downloads and font reports use the same directory. The archived link opens the earlier drawing. See the [placed typography comparison](typography.md) for the independent checks of these exports.

## From point sizes to SVG coordinates

[The adapter](../scripts/svg_type.py) calls [the same resolver as Page](../scripts/style.py) with a browser face callback. This preserves the profile, ordered family requests, role weights, size adjustments, math choice and publication width in [the shared design file](../knowledge/design.json). The SVG root records `data-profile`, `data-typography`, `data-placement`, `data-slot-pt` and `data-math`. Each text element carries its `data-role`, `data-size-pt`, SVG font size, weight and family stack.

| Preview | Hypothetical slot | ViewBox width | Width at 96 dpi |
| --- | ---: | ---: | ---: |
| L2 symbol | Two thirds of one column, 168 pt | 260 | 224 px |
| L3 local relation | Three quarters of one column, 189 pt | 300 | 252 px |
| L4 arrangement | One column, 252 pt | 420 | 336 px |
| L5 sketch | One column, 252 pt | 360 | 336 px |

A sketch samples a portion of a page. The two-head plan uses the double-column role sizes in a half-width slot. Its complete figure has room to expand the representation and readouts. For each role, multiply the point size by the viewBox width and divide by the slot width in points. For example, an 8 pt L4 tick becomes 13.333 drawing units. At a placed width of 336 px, the same tick occupies 10.67 px per em. Responsive browser sizing can change that display width.

Local labels are assigned at their drawing sites. Matrix operands use the formula role in the channel reduction. Readout names use the module role in the two-head sketch. The queue teaser uses the mixed profile's larger serif conclusion. For live math, the STIX request starts with the configured math family list. The DejaVu Sans request uses the existing DejaVu Sans family entry. Simple variables use italic spans with upright operators. Numeric superscripts and subscripts use smaller, shifted spans. Numeric minus signs and narrow no-break spaces before units keep quantities distinct from text.

Browser fallback can differ by machine and by glyph. A requested family does not establish which face rendered. Live fractions written with a slash, a radical followed by parentheses and the norm bars in the local radius sketch are compact reading aids. Use the placed figures for MathText layout, actual embedded PDF font names, outlined SVG glyphs and final-size checks. Recompose the source for a new width or equation.

## Edit and check

Edit L2, L4 and L5 labels in their drawing functions. For L3, edit the SVG text or existing spans in place. Supply `data-role` for new labels and keep accessible names in sync. The index builder refreshes presentation attributes. It keeps authored span content. In a new plain formula run, `x^2` and `C_1` request scripts. Existing live spans can be edited directly.

```sh
python3 scripts/primitives.py
python3 scripts/micro.py
python3 scripts/compositions.py
python3 scripts/applications.py
rsvg-convert -w 252 stylebook/micro/norm-components.svg -o /tmp/norm-components.png
rsvg-convert -w 336 stylebook/recipes/channel-sum.svg -o /tmp/channel-sum.png
```

## Local screen review, 2026-12-12

I opened librsvg sheets of all 186 sketches at native width and again at the slot widths above. The first role pass left the channel values too small relative to the worked sum. Browser whitespace also collapsed the gap between a record ID and its character pair. The revision typesets the channel operands with the same math role as the sum, aligns record IDs and character pairs at separate anchors, and gives the stability signs the weight of mathematical operands. In the placed sheets, the 1/5 and 10/20 labels approached the calibration diagonal. The tail count 5 nearly touched its scale note. I moved the fractions below the guide and separated the multiplier from the count. I restored the scientific profile to the unit and capacity sketches because their small serif labels looked faint beside the rules.

I reopened the revised details in color and grayscale. The channel index sits below the baseline while the square in the norm calculation sits above it. The 0 and 100 readings in the conversion now keep a distinct baseline below the orange scale. The calibration labels clear the guide. In gray, the scalar step regimes rely on their symbols because the two fills become similar. Some small italic identifiers remain delicate at screen resolution. I also opened the four current worked SVGs at 672 px. This review covers local previews only. Physical print, other browsers, reader performance and owner preference remain untested.
