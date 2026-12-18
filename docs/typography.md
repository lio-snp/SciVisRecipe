# Controlled type and label proofs

These are historical controls. Start a new manuscript with [the current first drawing](first-draw.md). The original proofs below preserve the exact type, palette and grouping under study.

## Mechanism traced at 7a0907d

The CLI and resolver selected legacy. Its 700 title override replaced the role weight. The other ordinary roles read a single DejaVu Sans setting, bypassing the Survey candidate families. The habitat SVG includes DejaVuSans-Bold, DejaVuSans and STIXGeneral outlines. The drawing source explicitly supplied two 9.5 pt sentences and slate notes. Page.text placed each requested label. It generated no header. Other sources reused the title role for stage names, selected objects, totals and a takeaway. Switching to editorial would also change palette, line widths, arrowheads and fills.

## Controlled experiment

[Switch the four proofs in place](../stylebook/index.html#controls). Each is 504 × 192 pt and 2100 × 800 px at 300 dpi. All use evergreen and standard marks. One run hides all text and compares the complete underlying pixel buffers. Labels retain the same strings and positions within A/B and C/D. The [scientific checks](../tests/test_habitat.py) independently exercise the exact thresholds.

| Variant | Setting on the habitat-links command | Visible consequence |
|---|---|---|
| [A](../examples/habitat-links/figure.pdf) | `--style legacy` | Two bold sentences compete with the bridge. Original in-place export retained. |
| [B](../stylebook/weight/habitat-links/figure.pdf) | `--style legacy --typography regular` | Only heading weight changes from 700 to 400. The repeated sentence and second line still lead each view. |
| [C](../stylebook/local/habitat-links/figure.pdf) | `--style legacy --typography regular --text local` | Keep DejaVu Sans and STIX. Single-line map condition and sample note use existing top space. The shaded interval carries its formula. L–M carries the connection event. |
| [D](../stylebook/auto/habitat-links/figure.pdf) | `--style previous-auto --typography scientific --text local` | Keep label geometry and math. The first available sans face here is Arial. It opens space around the joining label. This was the preferred trial in that comparison. |

On the first local proof a short phrase above the inequality duplicated both plateaus. A separate connection note also crowded the baseline. The revision removed the phrase and merged the connection note with the L–M event between counts 1 and 2. The graph still shows the whole visible range 128–264 m, with the interval 140 ≤ r < 240 m and a filled point at the connection. The standalone proof adds one takeaway and retains the synthetic qualifier. The independent variable remains a range throughout.

## One operation in four type profiles

The velocity plates in `d1453d1` changed the palette along with the type. [The revised comparison](../stylebook/index.html#type) keeps evergreen, both vector lengths (146 and 73 pt), the circle and diamond, grid, strings and all label anchors fixed. Only the type profile changes. [The regression test](../tests/test_type_control.py) hides the labels and compares the complete underlying pixel buffers. The equality check isolates the variable under study. A separate screen review addresses how it reads.

The full-length arrow represents the initial velocity. The short arrow now carries both the next index and its multiplier. The center substitutes one half and supplies the units of squared speed. The graph under the same indices reports the two magnitudes. Parallel arrows retain direction information lost in a scalar chart. The graph in turn makes the values in m/s explicit. In the first rendering the compact fraction made the numerator and denominator small beside the norm indices. A display fraction and more space above the equation keep the strokes distinct. The conclusion applies to this positive scaling.

The source for this type exercise is an original calculation. The local use of indices follows the placement of the column weights beside their own edges in [NESTOR Fig. 1, PDF p. 2](https://arxiv.org/pdf/2610.31818v1#page=2). The short read and write headings recur over comparable rows in [Fig. 5, PDF p. 9](https://arxiv.org/pdf/2610.31818v1#page=9). Both regions were reopened on 2026-12-12. Here the two time indices travel from vectors to scalar marks. Removing them would force readers to rely on hue or relative length. This transfer requires an ordered pair from the same calculation. The source type sizes and faces remain unmeasured.

Each PDF page and SVG is 504 × 98 pt. The SVG viewBox uses the same numeric dimensions because this exporter explicitly sets the physical size. PNG files are 2100 × 408 px at 300 dpi with fractional pixels rounded down. For the local review on 2026-12-12, Ghostscript rendered the PDFs at 144 dpi in color and 96 dpi in gray. PNG and independently rendered SVG views were 672 px wide. The following equation widths are Agg text bounds on the 144 dpi canvas converted to points. They describe this machine and this equation.

| Plate | Equation width | Visible at this placement |
|---|---:|---|
| [Scientific](../stylebook/type/scientific/figure.pdf) | 125.7 pt | The upright Arial unit label sits beside slender italic STIX variables. The numerator clears the fraction bar. |
| [Manuscript](../stylebook/type/manuscript/figure.pdf) | 125.7 pt | Times labels appear narrower than Arial. The small source note has finer strokes in gray. The equation retains its width. |
| [Serif](../stylebook/type/serif/figure.pdf) | 131.7 pt | Slightly larger STIX math gives the index and squared norm more space. The per-second exponent remains separate from the next line. |
| [Mixed](../stylebook/type/mixed/figure.pdf) | 153.1 pt | The sans index and minus sign take more room. There is still a gap before the speed ticks. Recheck that gap if the units change. |

## Actual faces on the reviewed machine

| Profile | Requested ordinary faces in order | Actual text / math | Use and exception |
|---|---|---|---|
| [scientific](../stylebook/type/scientific/resolved.json) | Arial, Helvetica, Libre Franklin, DejaVu Sans | ArialMT / STIXGeneral | Regular objects and conditions. Serif variables distinguish the formula. |
| [manuscript](../stylebook/type/manuscript/resolved.json) | Paper override, Times New Roman, STIXGeneral, DejaVu Serif | TimesNewRomanPSMT / STIXGeneral | The default suits a Times manuscript. A supplied face goes first. |
| [serif](../stylebook/type/serif/resolved.json) | STIXGeneral, Times New Roman, DejaVu Serif | STIXGeneral / STIXGeneral | Extra 0.5 pt on symbol and formula roles makes scripts more visible in derivations. |
| [mixed](../stylebook/type/mixed/resolved.json) | Scientific body, STIX Two Text, Georgia, DejaVu Serif for a statement | ArialMT and STIXTwoText / DejaVuSans | An 11 pt regular statement can lead a standalone plate. Wider formulas need clearance. |

MathText resolves math separately. The first three use `stix`, the fourth `dejavusans`. STIX Two Math remains a Survey preference without an active implementation. STIX Two Text in a heading supplies no evidence about mathematical glyphs. Each profile records per-role point sizes, intended weights, ordered requests, unavailable candidates and actual PostScript faces. The export record reads the embedded PDF font names and outlined SVG glyph IDs. Only used roles appear in the export. Ordinary labels default to 400. A 700 panel identifier locates a cross-reference. The examples use it only where helpful.

All four velocity plates resolved their first ordinary family choices here. The PostScript names in the PDF subsets agreed with the SVG outlines, including bold panel IDs and italic or oblique math. On a different host the resolver skips an unavailable family when the font manager cannot locate it for that weight. Read each role's `requested`, `unavailable` and `postscript` together with the observed `export` entries. A math-only run can use the configured MathText set without drawing the role's ordinary face. Regenerate in a fresh directory with `python3 scripts/stylebook.py --out proofs/type-check` and inspect the resulting `type/` subdirectory.

## Existing placed figures revisited on 2026-12-12

The [drawn Golden cases](../golden/README.md), [seed comparison](../research/seed-sensitivity/figure.pdf) and four [automatic proofs](../stylebook/index.html#transfer) pass through `resolve` and `Page`. Their current drawings were inspected again in color PDF, gray PDF, SVG and PNG at the settings above. For the five 252 pt Golden cases the 96 dpi width was 336 px. Keep these distinctions when adapting their lettering.

| Evidence | Observed pairing and limitation |
|---|---|
| Budget and clock | ArialMT is the only PDF face. The cross in the key and the threshold sign in prose are single glyphs. Neither plate tests mathematical layout. A selected ring remains legible at the cap and after the missing interval in gray. |
| Clamp and feasible | The intervention has a roman operator alongside italic variables in DejaVu Sans math. The feasible set places STIX powers and inequalities on aligned lines. The two filled point colors become similar in gray, so retain the different shapes and keyed point labels. |
| Pointer | Times labels and STIX subscripts keep sender C in the selected cell and the indexed product. The paired subscripts become small in a reduced preview. Retain the full column width. |
| Seed sensitivity | The Times decimal pairs stay separated even on row 5. The signed difference uses upright numerals, with the STIX subtraction rule below. In gray, circle and diamond distinguish the seeds. |
| Automatic proofs | The two forecast horizons label different axes of the residual plane. The gate fraction sits above its computed comparison, the quarter in the spectral equation matches the bottom-right matrix coefficient, and the habitat inequality sits above the highlighted range. Matrix digits and fractional scripts are the limiting details at 504 pt. |

## Screen review on 2026-12-12

Reopened [NESTOR Figures 1 and 5, Bi-Bridge Figure 2 and the prompt-blending Figure 1](review.md). The first uses scale names below an expansion, the second aligns short read/write labels, the third binds colored details to formula terms and the last attaches names to examples in a field. The drawing trials borrow these relative placements without claiming source type metrics or reusing artwork.

Reviewed placement proofs using [the export procedure](review.md). At 144 dpi the PDF interval endpoints remain distinct, signs and superscripts align, and the gating fraction clears its arrows. At 96 dpi the grayscale proofs retain shape and open versus closed markers. The spectral quarter and the numeric patch cells are the most demanding details. Do not shrink these layouts to a single column. PNG and independently rasterized SVG at 672 px preserve the same relationships. The serif trial dispenses with the spectral heading, the routing trial retains module labels and the residual example keeps the synthetic count next to the objects. Profiles also have individual proof plates for Greek, fraction, operator, exponent, subscript, physical unit and inline text. All twelve archived figure files reproduced byte for byte. The reports now include resolution metadata.

These are screen observations. No print, color-vision simulation, owner approval or efficacy test was performed. The owner's positive feedback covers the original habitat palette and graphic elements. The scoped negative preference concerns repeated heavy headings and second lines on paper figures.

An additional screen pass across the four standalone variants exposed a collision between the wider DejaVu Sans residual equation and the sixth-horizon axis. The mixed-math variant now moves the definition left and separates the overall 90/100 count from the tail statement. After the change, the four fixtures × four active typography profiles × two current text strategies had no pairwise text bounding-box overlaps on this host. This geometric check does not assess interpretation or collisions with arbitrary marks.
