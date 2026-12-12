# Which way does the message go?

[Brief and data](brief.json) · [Actual retrieval](selection.json) · [Source](draw.py) · [Settings](resolved.json) · [PNG](figure.png) · [PDF](figure.pdf) · [SVG](figure.svg)

**Caption.** In this synthetic layer the row receives and the column sends. Each nonzero coefficient creates one weighted message. C sends 3 × 4 to A. With B's contribution of 1, A receives 13. Line weight draws attention to the selected entry and does not encode coefficient size.

## Agent review · 2026-12-12

| Dimension | Finding |
|---|---|
| Scientific fidelity | Row order A, C, B differs from column order B, C, A. All three links survive the permutation. A also sends 2 × 2 to C. Receiver B has zero incoming links. |
| Argument | Reading the selected coefficient backwards would send A's input to C, which corresponds to a different cell. The row and column labels expose that error. |
| Perspective | An operator map explains multiplication and a typed flow explains direction. The indexed coupling shows both the storage convention and individual links. An annotated matrix alone could suffice if the port order were already known. |
| Reference transfer | [04](../README.md#inspected-references) keys sparse maps to columns. We link the active cell to a specific sender and receiver using their names and a distinct stroke. There is no attention normalization or learned routing here. |
| Compression | Show all coefficients, including zeros. Expand only the selected contribution and A's sum. |
| Text and formula | TimesNewRomanPSMT labels with STIXGeneral math. Checked the AC and C subscripts and the distinction between the 12-unit message and 13-unit total. |
| Placement | At 252 × 145 pt the initial tips entering A covered one another. They now arrive on opposite sides of the label center. The two tips, selected cell and heavier path survive gray and SVG at 336 px. The subscripts are the smallest detail. |
| Preference | Short object labels and a single highlighted calculation. Serif labels follow this manuscript scenario. No owner rating. |

**Future use.** Check receiver orientation and separate converging arrowheads whenever messages share a destination. The four-point offset applies only here.
