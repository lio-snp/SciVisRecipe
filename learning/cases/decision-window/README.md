# Analysis · Guo et al arXiv:1706.04599v2 Fig.3 PDF p.4

[Study record](study.json) · [sanitized problem](problem.md) · [synthetic inputs](data.json) · [source observations](../../runs/2026-12-20-reading.md) · [new application](probe/brief.json)

## Before seeing the reference

A3 shows detail and context with a shared key identifying rate drops. Its filled region is the zoom domain, not the validation interval.

B3 uses a stronger endpoint marker and a boxed extent. The paired historical composition was tried and set aside. Its retained matching cues are local. A already offers enlargement.

## Independent reader and scientific check

C1, A, paper, B. Reader suspected Guo and preferred A twice for context, B for the detail alone. The crop also removes the key, confounding the test.

The validation choices are supplied. Between 258 and 410 held-out error falls 1.242 percentage points and loss rises 0.22765 nats. Both dip at 375. The multiplier of 20 is synthetic. The paper gives no factor.

Original compactly exposes separation. Keep the interval and separate scales for checking units. C2 is the local choice among C, not a blind winner. See the study record for three choices per arm, the original crop hash, decision before reveal, exposure and reader limits. The daily private directory uses key **z**. All new work is synthetic. The paper and comparison stay outside Git.

## Use in another domain

How do energy and temperature error move between two independently chosen cooling times?

The tank example models jumps at reports. These events mark decisions on observed curves. Assigning them reset semantics would invent a state change. The two measures cannot share physical units.

Missing selected times withhold the window. Between minutes 15 and 45, energy rises from 2.2 to 4.1 kWh while error falls from 3.6 to 1.2 K. Reversing selection order preserves the assignment of the two criteria.

decision-window requires two held-out traces and distinct externally chosen stops. The new application appears below. [Separate caption](probe/caption.txt) · [before and after](probe/selection.json) · [resolved inputs](probe/resolved.json) · [negative](probe/missing.json).

![Synthetic application](probe/figure.png)

Run from the repository root. Inspect the unranked questions before opening the two examples. The second command records a human or agent choice of comparisons. It does not rank them. The structured brief supplies no example identifier.

~~~sh
p=learning/cases/decision-window/probe
python3 scripts/find.py --query "How do energy and temperature error move between two independently chosen cooling times?" --json
python3 scripts/find.py --query "How do energy and temperature error move between two independently chosen cooling times?" --inspect decision-window --inspect event-clock --json
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/transfer.py "$p/brief.json" --out "$(mktemp -d)/proof"
python3 scripts/find.py --task "$p/missing.json" --json
~~~

The authoring functions are in [transfer.py](../../../scripts/transfer.py) with validation in [bindings.py](../../../scripts/bindings.py). Inspect the actual SVG and the separate caption after any input change. This is an exposed exercise, pending independent transfer and author judgment.
