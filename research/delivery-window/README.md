# Is the cheaper courier still cheaper on a single contract?

[Brief](brief.json) · [Quotes](synthetic.csv) · [Selection check](check.json) · [Review](decision.json) · [Selected PDF](full/figure.pdf) · [Summary table](full/table.csv)

![Synthetic courier comparison](full/figure.png)

**Synthetic quotes.** Read the left panel with a fresh choice at each stop and the right with Pine Rush and Bay Express fixed in advance. Only deliveries within 30 minutes qualify, including 30 itself. Squares and rings denote measured stops. Lines join adjacent measurements. The gap at 6 km means no Pine plan met the deadline. Service resumes at 7 km. The [exported caption](full/caption.txt) travels with the figure.

## Why this layout

The [source](../../learning/cases/selection-scope/README.md) narrows the choice of model twice. Here there is only one restriction. Removing the intermediate scale comparison makes space for individual measured stops. Small discrete pools call for a square inside an open ring to retain coincident observations. The study uses new colors, stable carrier identities and no plot titles. The contrast between an optimum and a commitment is the transferable part.

The first question is which carrier wins under each rule. At 1 km Pine costs $4 against $6 with reselection and $8 against $7 when locked in. Under fixed contracts Bay costs $1 less at all eight comparable stops. The [other preview](previews/selection-scope.families/figure.png) puts both rules together for each carrier. This makes Pine's $4 saving especially easy to see. Comparing carriers then requires crossing a panel boundary. Both answers matter, but only the first leads this paragraph.

**Evidence.** The 45 rows are a hand-authored deterministic grid of prices and travel times for three Pine and two Bay services over nine stops. Each stop shares one order ID. The data include a delay at 6 km, integer fees and a constant dimension of one. No random samples or train/test split. Eligibility is `int(minutes <= 30)`. Verify that condition against the source fields before export. The adapter consumes the supplied flags. This exercise compares available quotes at the same stops, with full knowledge of the quotes. It does not estimate prospective dispatch performance or a general carrier effect.

At 5 km Pine Local and Link both charge $10, equal to Bay Base. At 6 km all three Pine services fail while Bay Express qualifies at exactly 30 minutes. Retain the failure IDs in the table. A zero price would remain visible. An absent measurement instead invalidates the grid. A missing fixed value can also coexist with an eligible alternative. These distinctions are [tested](../../tests/test_scope.py).

## What the entry point actually did

The brief names the reading, schedule and evidence. It specifies no recipe, paper, visual encoding or renderer. At `6833e5f` the unchanged brief deferred with no eligible primary and the preview command produced no solution. The [new selection](full/selection.json) offers two options through `choice-scope@1` and `metric-profile`. No score adjustment. The earlier fixed pair cannot retain configuration changes. The new [drawing](../../scripts/selection_scope.py) validates the complete grid, selects a native minimum or maximum among qualifying rows, and projects both rules onto common scales. The [resolved choices](full/resolved.json) and [file hashes](full/proof.json) bind the reviewed result.

The [probe log](check.json) records the actual brief and data hashes, selection and retrieval. The case-insensitive budget question, envelope phrasing, contract phrasing and Chinese comparison found `smoothadv-f2`. Mentioning one fixed model alone did not trigger it. “Can the same setup repeat the winning run everywhere?” also missed. Preserve that paraphrase as a gap. Search finds a precedent. Rendering requires a structured brief and observations. With `reference_ids` removed the planner deferred. Removing the first quote from the CSV failed the full-grid check.

## Read, then verify

A separate AI reader saw randomized anonymous PNGs J (families) and K (rules) at 160 dpi, seed 239. The reader knew general project background, with no task answer, paper, data, decision, caption or code. The [locked first read](first.md) favored K for following providers and misread the fixed gap as two stops. The [second read](second.md) checked all 45 inputs and 18 summary rows and corrected that reading. Use the caption and table together. For detached graphics, explicitly opt into neutral panel labels. The 5 km tie is still too small for exact identification by eye.

I tested both previews as PNG, SVG and PDF with a gray proof. The first symbols at ties obscured each other. The reviewed rendering uses a 5.3 pt open circle and 2.25 pt square. At 440 × 164 pt, ArialMT embeds at 7.5 and 8.5 pt, with no mathematical glyphs required. A 252 pt rehearsal stacks panels and allows explicit headers. Gray keeps marker identity but does little for close overlaps. No physical proof, independent transfer evaluation or owner approval.

## Replay

Use the [body workflow](../../docs/body.md#separate-pointwise-selection-from-commitment). On the reviewed machine the following regenerated both proposals and the chosen files. Keep new proofs separate when the font or rendering environment differs.

```sh
export MPLBACKEND=Agg SOURCE_DATE_EPOCH=0
p=research/delivery-window
out=$(mktemp -d)
python3 scripts/find.py --query "Can we use one contract or choose anew at each stop?" --json
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --preview-all --out "$out/previews"
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --decision "$p/decision.json" --out "$out/full"
diff -qr "$out/previews" "$p/previews"
diff -qr "$out/full" "$p/full"
```
