# Where does performance on new observations worsen and later recover while the fitting error continues down?

[Deep Double Descent, Figure 10, PDF p. 8](https://arxiv.org/pdf/1912.02292v1#page=8) · Results. Each setting pairs a test curve family above the corresponding training histories on a shared logarithmic clock. Three stable hues identify noise fractions. The stroke carries the full path without per-sample glyphs. The terminal floor in the lower row contrasts with the rise above it. Local keys repeat inside the upper frames. Separate manuscript subcaptions identify architecture and data. Only the source link and observations are retained. Rights to redistribute its artwork were not established.

## What survived the comparison

A1 retains a common scale while the six overlapping curves obscure small reversals. E31 suggested aligned rows. E22 supplied the repeated conditions, E15 the raw levels and E25 a logical distinction between fit and prediction. No decision window exists in this problem. The first B2 key only named corruption at its last entry. The final key names it on every entry. A copy with only the column names removed needs the external labels restored.

**Reader.** B for the clean-test rise while the fitting error falls. The identity text in both frozen arms differs from detached manuscript subcaptions of the original. The paper separates the axes and lets the manuscript name each setting. A overlays six paths, B registers the rows but inserts condition text. The control removes only that text. The small local source key is a cost. See the [frozen choices, alternatives, reversal checks and lookup attempts](study.json). A separate model reader made these judgments. Familiarity with the paper is possible.

**Check.** 323 checkpoints per path from epoch 1 through 4000. At 20 percent all three show a reversal. The 10 percent middle test path nearly levels. A shape comparison does not identify a cause. At 384 × 157 pt C1 and C2 use the same 0.60 pt strokes and 4.55 pt local key. C2 adds hollow circles of diameter 2.25 pt with 0.45 pt edges every 16th observation and matches them in the key. On the 20 percent test trace the symbols interrupt the reversal. Near zero the three tails overlap. No point has an event role. Retain C1. These are a controlled reconstruction and a deliberately small local key, not default print sizes.

**Placement.** At single-column size the new application uses one shared 8 pt key and two 1.15 pt strokes. The solid and dashed lines survive their crossings and the coarse plateau. Avoid enlarging individual glyphs to solve color confusion. If a checkpoint is genuinely special, label the event and preserve the same single mark in the legend. Each full candidate occupies 384 × 157 PDF points. [External manuscript text](placement.tex) is typeset independently of the drawing. The reproduction is a synthetic exercise. No model was trained.

## A different use

Keep observation times registered across fitting and held-out responses. Reserve markers for a distinct point role and preserve the late horizon. Paired, measured checkpoints with the same independent variable, units and condition identities. Require positive coordinates for a logarithmic axis. Do not pair unrelated runs, fabricate missing samples, infer individual paths from endpoints or interpret every small fluctuation as a reversal. Use a table for final errors alone. For differing time supports retain separate schedules and expose the mismatch.

![Synthetic application](probe/figure.png)

A synthetic solver on reserved stations gives 2.50, 4.50, 1.40 at iterations 16, 64, 1024 while fitting gives 2.16, 0.96, 0.15. Removing sample identities prevents pairing. [Evidence, options and rejection test](../../../research/paired-error/README.md). The earlier pair shares a clock. It tracks stops, not the two separate sample roles. Do not invent a selected window. The application is the reviewed visual precedent. The three author-comparison variants stay outside the default pool.

## Replay

Run from the repository root. The generator writes the numerical inputs in a fresh directory. Inspect the PNGs in `options` and the compiled manuscript at placement. The checksums in the record belong to this machine. Font and library changes may change export bytes.

```sh
p=learning/cases/paired-error
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$p"/placement.tex "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py && pdflatex -halt-on-error placement.tex)
python3 scripts/find.py --query 'Does a solver that fits fixed station measurements improve at reserved stations throughout optimization?' --inspect paired-error --inspect decision-window
python3 scripts/find.py --query 'Does a solver that fits fixed station measurements improve at reserved stations throughout optimization?' --source-notes --inspect paired-error
p=research/paired-error
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --decision "$p/decision.json" --out "$work/selected"
```
