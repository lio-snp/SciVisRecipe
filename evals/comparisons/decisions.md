# Synthetic comparison checks · figure decisions

New selection fixture only. No measured outcome, rendering or assessment of visual quality.
Proposed views have no acceptance or transfer rating.

## Shared notation

- Width is in seconds.

## Propose · gap · experiment

The relative width advantage changes with the target.

Reader prior — A single winner is enough to assess the saving.

Gap — How far from parity at each supported target?

Evidence — synthetic, Synthetic schema for choosing encodings only.

- replace · winner-grid → ratio-series
- Gain — The vertical distance from parity and the valid run share a condition axis. Limit — Absolute levels move to the companion table.
- Review — Prefer aligned coverage axes and a short stable method key when the reader follows a quantitative gap. Preserve genuine gaps.
- Review — Read back the endpoints of passing runs. Where switches and gaps both interrupt lines, label joint runs and the values either side of the key reversal.
- Withhold absolute-series — ratio
- Withhold winner-grid — magnitude, ratio, reference, trend, ordered-effect-loss
- Withhold direction-grid — magnitude, ratio, trend, ordered-effect-loss
- Withhold snapshot — eligibility, order, trend, ordered-effect-loss
- Withhold winner-and-snapshot — magnitude, ratio, reference, trend, ordered-effect-loss
- Withhold lookup — order, trend
- Withhold difference-series — ratio
- copulacpts · Fig. 3, p. 8 (question match) — Align the sampled targets. If reporting a ratio, name the reference and mark unsupported comparisons at the same x.
- copulacpts · Figs. 7–8, pp. 17–18 (question match) — Retain the grouping and give each resolution its own units and horizon.
- enbpi · Fig. 1, p. 8 (question match) — Align target ticks and preserve a method key across paired metrics.

Paired ratio at each measured condition, parity at one. Break on missing support or a change of denominator identity. X — Coverage target (%). Y — Interval width ratio.
Facets — Horizon. Reference — narrowest eligible baseline.
Align support to x. Mark each comparator and break at switches and gaps.
Keep unrounded operands, units, method IDs, eligibility and missing reasons in the companion table.

**paired-effects** — Paired ratio at each measured condition, parity at one. Break on missing support or a change of denominator identity.

Read empirical / matched_series in this order — common axes and key → aligned comparisons → exception or uncertainty.

- user-ref-02 · contrast — Isolate what differs between matched conditions. Lock common quantities and encodings. Name the changed condition and preserve all unmatched factors in the caption.

Do not pair unmatched runs or silently change the reference.

## Propose · key · experiment

A user needs a method key by target.

Reader prior — The same method wins everywhere.

Gap — Which eligible method wins here?

Evidence — synthetic, Synthetic schema for choosing encodings only.

- retain · winner-grid → winner-grid
- Withhold support-map — winner
- Gain — Locate eligible winners across many conditions. Limit — Losing methods and numeric gaps disappear.
- Withhold direction-grid — winner
- copulacpts · Fig. 3, p. 8 (question match) — Align the sampled targets. If reporting a ratio, name the reference and mark unsupported comparisons at the same x.
- copulacpts · Figs. 7–8, pp. 17–18 (question match) — Retain the grouping and give each resolution its own units and horizon.
- copulacpts · Table 1, p. 7 (question match) — Keep the lookup table and pair each effect with the actual eligibility rule.

Condition cells with eligible winner, ties and no-winner state. X — Coverage target (%). Y — Horizon.
Facets — Horizon. Reference — No focal denominator.
Separate pass, fail and missing at each condition. Exclude unsupported effects.
Keep unrounded operands, units, method IDs, eligibility and missing reasons in the companion table.

**metric-profile** — Condition cells with eligible winner, ties and no-winner state.

Read empirical / controlled_contrast in this order — shared input → changed assumption or path → paired outcome.

- user-ref-02 · contrast — Isolate what differs between matched conditions. Lock common quantities and encodings. Name the changed condition and preserve all unmatched factors in the caption.

Avoid area comparisons across mixed units.

## Table · table · experiment

The nominal setting can be audited.

Reader prior — The marks have sufficient precision.

Gap — What widths and pass flags were recorded?

Evidence — synthetic, Synthetic schema for choosing encodings only.

- replace · aligned-dots → lookup
- Withhold aligned-dots — eligibility, exact, Different reading question
- Gain — Supports exact lookup without decoding marks. Limit — Trends require scanning and arithmetic.
- copulacpts · Table 1, p. 7 (question match) — Keep the lookup table and pair each effect with the actual eligibility rule.
- copulacpts · Table 6, p. 21 and Table 7, p. 22 (question match) — Name the comparator family and mark where its domain support changes.
- spci · Table 3, p. 9 (question match) — Preserve the pair, the reported precision and the spread definition. Use separate width scales in a plot.

Table by method and condition with units, supplied precision, qualification, reported spread and explicit operands for derived cells. X — Interval width (s) by Method. Y — Method within Horizon.
Facets — Horizon. Reference — All methods.
Separate pass, fail and missing at each condition. Exclude unsupported effects.
Keep unrounded operands, units, method IDs, eligibility and missing reasons in the companion table.

**metric-profile** — Table by method and condition with units, supplied precision, qualification, reported spread and explicit operands for derived cells.

Read empirical / controlled_contrast in this order — shared input → changed assumption or path → paired outcome.

- user-ref-02 · contrast — Isolate what differs between matched conditions. Lock common quantities and encodings. Name the changed condition and preserve all unmatched factors in the caption.

Avoid area comparisons across mixed units.
