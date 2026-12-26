# Which values enter the same statistics?

[Wu and He, Group Normalization, v1, p. 3, Figure 2](https://arxiv.org/pdf/1803.08494v1#page=3) connects the statistic in Section 3.1 to its index set. I inspected the page and its single Form. The four method names are embedded. The caption defines blue and is separate. The source remains link-only.

## What changed

On the first pass a model reader chose A1. Four matched planes expose every spatial position. Once given the question, the reader narrowly chose B3. The marked sample expands into aligned rows, so it is clear that channel 2 enters the group and channel 3 does not, with numbering from zero. Both the target and the other members enter the statistics. B sacrifices a single scale. [Decision trace](study.json) records how E07 helped maintain an address and E10 prompted explicit exclusions. The earlier volume drawing E41 informed B2, which compressed the spatial dimension. The other released image, E39, would introduce a gain operation that does not exist here.

The paper keeps all axes visible in every view. C1 repeats its orientation and method emphasis, with the regular and bold faces resolved locally. C2 adds a small white target and puts the within-sample rules in increasing order of inclusion. I prefer C2 for an overview, in agreement with the reader's choice among the cube alternatives. The revision lightens the seams and moves the spatial label out. C3 removes depth for lookup and thereby hides spatial membership. None can replace an explicit index set for a noncontiguous group.

**External caption for C2.** Synthetic tensor with six samples, six channels and two by three spatial positions. The white dot identifies the target. Its pool includes all spatial positions for each blue sample-channel pair. In display order the four sets contain 36, 6, 18 and 36 values. Blue denotes membership. The tensor is schematic and deterministic.

## A different problem

[Which observations set a sensor baseline?](probe/brief.json) The same average count of 30 comes from six runs of one sensor or six sensors in one run. A two-sensor reference has ten observations. [Rendered comparison](probe/figure.pdf) retains a common corner and makes the two large sets perpendicular. [A seventh run](probe/missing.json) exceeds the available six and must be rejected. Only complete equally weighted corner pools are supported. Inspect axis and group names at placement.

## Replay

Start at the repository root. The [selection record](probe/selection.json) compares the same brief at baseline and after binding. The eligible composition and score stayed fixed. These are in-session synthetic exercises. No external validation or author acceptance.

```sh
p=learning/cases/pooled-support
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py)
cmp "$p/data.json" "$work/art/data.json"
python3 scripts/find.py --query 'Which sensors contribute to the same average?' --inspect pooled-support
python3 scripts/find.py --query 'Which sensors contribute to the same average?' --source-notes --inspect gn-statistics
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/transfer"
python3 scripts/find.py --task "$p/probe/missing.json" --json
```

The editable reconstruction writes three clean PNG, PDF and SVG sets under `art/options`. Keep captions in the host document. The reusable transfer comes from the structured entry point. Only that reviewed illustration is available as a visual precedent.
