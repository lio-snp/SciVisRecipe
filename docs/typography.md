# Controlled type and label proofs

## Mechanism traced at 7a0907d

The CLI and resolver selected legacy. Its 700 title override replaced the role weight. The other ordinary roles read a single DejaVu Sans setting, bypassing the Survey candidate families. The habitat SVG includes DejaVuSans-Bold, DejaVuSans and STIXGeneral outlines. The drawing source explicitly supplied two 9.5 pt sentences and slate notes. Page.text placed each requested label. It generated no header. Other sources reused the title role for stage names, selected objects, totals and a takeaway. Switching to editorial would also change palette, line widths, arrowheads and fills.

## Controlled experiment

[Switch the four proofs in place](../stylebook/index.html#controls). Each is 504 × 192 pt and 2100 × 800 px at 300 dpi. All use evergreen and standard marks. One run hides all text and compares the complete underlying pixel buffers. Labels retain the same strings and positions within A/B and C/D. The [scientific checks](../tests/test_habitat.py) independently exercise the exact thresholds.

| Variant | Setting on the habitat-links command | Visible consequence |
|---|---|---|
| [A](../examples/habitat-links/figure.pdf) | `--style legacy` | Two bold sentences compete with the bridge. Original in-place export retained. |
| [B](../stylebook/weight/habitat-links/figure.pdf) | `--style legacy --typography regular` | Only heading weight changes from 700 to 400. The repeated sentence and second line still lead each view. |
| [C](../stylebook/local/habitat-links/figure.pdf) | `--typography regular --text local` | Keep DejaVu Sans and STIX. Single-line map condition and sample note use existing top space. The shaded interval carries its formula. L–M carries the connection event. |
| [D](../stylebook/auto/habitat-links/figure.pdf) | `--typography scientific --text local` | Keep label geometry and math. The first available sans face here is Arial. It opens space around the joining label. This is the suggested paper trial. |

On the first local proof a short phrase above the inequality duplicated both plateaus. A separate connection note also crowded the baseline. The revision removed the phrase and merged the connection note with the L–M event between counts 1 and 2. The graph still shows the whole visible range 128–264 m, with the interval 140 ≤ r < 240 m and a filled point at the connection. The standalone proof adds one takeaway and retains the synthetic qualifier. The independent variable remains a range throughout.

## Actual faces on the reviewed machine

| Profile | Requested ordinary faces in order | Actual text / math | Use and exception |
|---|---|---|---|
| [scientific](../stylebook/type/scientific/resolved.json) | Arial, Helvetica, Libre Franklin, DejaVu Sans | ArialMT / STIXGeneral | Regular objects and conditions. Serif variables distinguish the formula. |
| [manuscript](../stylebook/type/manuscript/resolved.json) | Paper override, Times New Roman, STIXGeneral, DejaVu Serif | TimesNewRomanPSMT / STIXGeneral | The default suits a Times manuscript. A supplied face goes first. |
| [serif](../stylebook/type/serif/resolved.json) | STIXGeneral, Times New Roman, DejaVu Serif | STIXGeneral / STIXGeneral | Extra 0.5 pt on symbol and formula roles makes scripts more visible in derivations. |
| [mixed](../stylebook/type/mixed/resolved.json) | Scientific body, STIX Two Text, Georgia, DejaVu Serif for a statement | ArialMT and STIXTwoText / DejaVuSans | An 11 pt regular statement can lead a standalone plate. Wider formulas need clearance. |

MathText resolves math separately. The first three use `stix`, the fourth `dejavusans`. STIX Two Math remains a Survey preference without an active implementation. STIX Two Text in a heading supplies no evidence about mathematical glyphs. Each profile records per-role point sizes, intended weights, ordered requests, unavailable candidates and actual PostScript faces. The export record reads the embedded PDF font names and outlined SVG glyph IDs. Only used roles appear in the export. Ordinary labels default to 400. A 700 panel identifier locates a cross-reference. The examples use it only where helpful.

## Screen review on 2026-12-12

Reopened [NESTOR Figures 1 and 5, Bi-Bridge Figure 2 and the prompt-blending Figure 1](review.md). The first uses scale names below an expansion, the second aligns short read/write labels, the third binds colored details to formula terms and the last attaches names to examples in a field. The drawing trials borrow these relative placements without claiming source type metrics or reusing artwork.

Reviewed placement proofs using [the export procedure](review.md). At 144 dpi the PDF interval endpoints remain distinct, signs and superscripts align, and the gating fraction clears its arrows. At 96 dpi the grayscale proofs retain shape and open versus closed markers. The spectral quarter and the numeric patch cells are the most demanding details. Do not shrink these layouts to a single column. PNG and independently rasterized SVG at 672 px preserve the same relationships. The serif trial dispenses with the spectral heading, the routing trial retains module labels and the residual example keeps the synthetic count next to the objects. Profiles also have individual proof plates for Greek, fraction, operator, exponent, subscript, physical unit and inline text. All twelve archived figure files reproduced byte for byte. The reports now include resolution metadata.

These are screen observations. No print, color-vision simulation, owner approval or efficacy test was performed. The owner's positive feedback covers the original habitat palette and graphic elements. The scoped negative preference concerns repeated heavy headings and second lines on paper figures.

An additional screen pass across the four standalone variants exposed a collision between the wider DejaVu Sans residual equation and the sixth-horizon axis. The mixed-math variant now moves the definition left and separates the overall 90/100 count from the tail statement. After the change, the four fixtures × four active typography profiles × two current text strategies had no pairwise text bounding-box overlaps on this host. This geometric check does not assess interpretation or collisions with arbitrary marks.
