# Retrieval checks

## Exact browse

The middle column preserves the first run on an archive of 3fd8e74. The current column lists alphabetical matches. A match can still lack required inputs.

| Filters | 3fd8e74 | Current |
| --- | --- | --- |
| `--position introduction --role expose_failure` | residual-shell, controlled-contrast | controlled-contrast, error-geometry, field-location, gallery-pairs, group-comparison, nested-exceptions, residual-shell, sample-correspondence, state-sequence, time-alignment |
| `--object time_series --evidence observed_data` | — | error-geometry, sample-correspondence, state-sequence, time-alignment |
| `--object time_series --evidence synthetic` | residual-shell | error-geometry, residual-shell, sample-correspondence, state-sequence, time-alignment |
| `--perspective causal` | — | matched-intervention |
| `--profile gallery` | — | gallery-pairs |

## New briefs

Each run uses the same manually encoded task and catalog. A shows the first ranked pattern. B exposes up to two perspectives with diversification enabled. No model calls, rendering or reviewer scores enter either arm. Only the action is compared with the [scenario key](challenges.json). See the [separate local reading](review.md) for omissions.

| Task | Expected | Returned | A | B |
| --- | --- | --- | --- | --- |
| [sensor-lag](tasks/sensor-lag.json) | defer | defer | — | — |
| [paired-runtime](tasks/paired-runtime.json) | keep | keep | — | — |
| [delayed-release](tasks/delayed-release.json) | propose | propose | state-sequence | state-sequence |
| [shadow-boundary](tasks/shadow-boundary.json) | propose | propose | field-location | field-location, state-sequence |
| [pooled-detection](tasks/pooled-detection.json) | propose | propose | group-comparison | group-comparison, nested-exceptions |

## Feedback switch

At d893df0 the [familiarity probe](feedback-probe.json) applied a reviewer’s two-point penalty to scale-expansion, moving indexed-coupling ahead only in the familiar case. This recorded a rule firing, with no evidence of reader benefit. The penalty is retired. The current replay below checks that neither row changes rank. Scoped owner vetoes for body comparisons are tested separately.

| Operation familiar | Feedback off | Feedback on |
| --- | --- | --- |
| Yes | scale-expansion, indexed-coupling | scale-expansion, indexed-coupling |
| No | scale-expansion, indexed-coupling | scale-expansion, indexed-coupling |
