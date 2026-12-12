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

A [purpose-built probe](feedback-probe.json) isolates the tentative compression rule. Within each row only the feedback switch changes. The control keeps the audience but removes prior familiarity. A changed rank measures execution of a rule. Its value to a reader remains untested.

| Operation familiar | Feedback off | Feedback on |
| --- | --- | --- |
| Yes | scale-expansion, indexed-coupling | indexed-coupling, scale-expansion |
| No | scale-expansion, indexed-coupling | scale-expansion, indexed-coupling |
