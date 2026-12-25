# Which correct assignments have too little separation?

[Wang et al., Fig. 1, page 1](https://arxiv.org/pdf/1801.05599v1#page=1) places two reference directions beside the abstract. In the shared PDF Form, the method names belong to the drawing. The page caption explains why the pale gap matters. The source changes the point clouds. Its empty sector is a useful picture of a goal. It cannot identify actual feature movements.

## Keep the question fixed

For a direction at angle θ, the signed cosine difference is 2 sin(22.5°) sin(θ − 22.5°). The synthetic margin gives training equalities at 12.5° and 32.5°. Six directions (13, 16, 19, 26, 29, 31 degrees) are on the winning side yet earn too little advantage. The ring at 13° straddles the line. Read its center. This is neither a universal angular margin nor evidence of abstention at inference.

The [study](study.json) preserves pre-search intent, requested analogies, actual candidate costs and independent reading. The baseline sector shows the incentive. Registering the cosine crossing over the minimum lead came from a paired rolling-window example. It improves a derivation but makes a weaker entry. The reader picked the third reconstruction before learning the task and the baseline afterward.

One redraws a compact target cloud with deterministic illustrative angles. Two keeps each sample in place. Three, the selected reconstruction, names all three rays within one coordinate system and leaves the direction of the incentive implicit. Radial offsets have no data meaning. One shortened two boundary labels and reduced the in-sector text to keep it clear of dashed lines. Use direct names in an integrated drawing. Leave the figure number and explanation in LaTeX.

For a new handoff question, freeze the signal directions. Only ring the cases losing eligibility. A positive lead and fixed reference geometry are required. The [probe](probe/brief.json) deliberately changes domain and uses an explicit decision policy. It makes no claim about the classifier at inference.

## Source reading correction

The frozen rationale inverted the width comparison. At window 710 of the synthetic rolling pair, dashed black has **greater** mean width and lower coverage. The focus crop omits the window labels and part of the width scale. Check the two full axes before stating the direction. The scored drawing transfers only coordinate alignment and the location of the guide. The public study marks the correction. The private pre-reveal files remain unchanged.

## Replay

Start at the repository root. The [selection record](probe/selection.json) compares the same brief at baseline and after binding. The eligible composition and score stayed fixed. These are in-session synthetic exercises. No external validation or author acceptance.

```sh
p=learning/cases/bearing-gap
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py)
cmp "$p/data.json" "$work/art/data.json"
python3 scripts/find.py --query 'Which rays win narrowly but fail a stricter lead requirement?' --inspect bearing-gap
python3 scripts/find.py --query 'Which rays win narrowly but fail a stricter lead requirement?' --source-notes --inspect am-softmax-sector
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/transfer"
python3 scripts/find.py --task "$p/probe/missing.json" --json
```

The editable reconstruction writes three clean PNG, PDF and SVG sets under `art/options`. Keep captions in the host document. The reusable transfer comes from the structured entry point. Only that reviewed illustration is available as a visual precedent.
