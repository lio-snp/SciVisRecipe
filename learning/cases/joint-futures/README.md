# A crossing and a meeting

[Source, Fig. 1 on p. 1](https://arxiv.org/pdf/1803.10892v1#page=1) · [Checkpoint 20](../../runs/2026-12-24-01.md) · [Frozen choices and review](study.json) · [Synthetic brief](problem.md)

Gupta et al. establish the encounter with two facing silhouettes, short incoming arrows and a fan ahead of each walker. On the first page the reader can recognize the situation before learning the model. The caption supplies the question of avoidance. The image leaves the correspondence between fans unspecified. The reviewed image is linked only. No permission to redistribute it is assumed.

## Pick the question first

For “where might either person go?” keep both bodies and their possible directions on one ground plane. Removing the bodies turns the encounter into an abstract branching problem. C1 keeps the shared footing. Its closer arrow tails and cropped horizons obscure early divergence and the eventual return.

For “how do both move together?” isolate each supplied pair in a shared spatial frame. Identity stays with the moving object as the scenario changes. For “do they meet at this instant?” locate both on the same clock. Geometry alone loses timing. Crossing curves can belong to objects that pass hours apart. Marginal samples supply no joint pairing. A single instant cannot certify separation over an interval.

## Rebuild the post-reveal options

All paths are invented. Every quarter second from −1.75 to 5, P is at (t − 2, y) and Q is its negative. Through zero, y is zero. Afterwards y equals a sin²(πt/5) for a in {0.58, 1.12, 1.66}. Round to five places and interpolate linearly. No randomness or learned predictions. C1 and C2 show directions through 3.25 s. C3 shows 3.5 s. All three use original vector contours and a schematic projection. They support no inference about performance or collision risk.

Run from the repository root with the drawing dependencies and the first-draw font available. Use a fresh directory for the generated data and artwork.

```sh
p=learning/cases/joint-futures
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py)
cmp "$p/data.json" "$work/art/data.json"
```

The files under `options/` contain no text. An external caption for C1 can describe two walkers approaching head-on and several possible ways past one another. The two fans indicate directions only. Use separate paired views when that distinction matters.

## Try a new task

Two spots follow the same tracks on a projection screen under three playback schedules. Which pair coincides at two seconds? The [brief](probe/brief.json) supplies shared histories, joint continuations and the comparison instant. It gives no target drawing. The common frame preserves path geometry. Different marker diameters make simultaneous centers visible even at coincidence.

![Synthetic screen trajectories with simultaneous positions](probe/figure.png)

Only the middle pair coincides. In the others the blue spot has yet to reach the crossing or has already passed it. Removing the time markers makes all three alternatives look alike. [Selection before and after](probe/selection.json) preserves the same candidate and score. The new binding lets the existing time comparison draw joint alternatives without a realized future.

```sh
python3 scripts/find.py --query 'Two particles follow the same tracks at different speeds. Can they meet?' --inspect joint-futures --inspect shared-origin
python3 scripts/find.py --query 'Where could the two movers go after this approach?' --source-notes --inspect sgan-encounter
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/spots"
python3 scripts/find.py --task "$p/probe/missing.json" --json
# Expected refusal. One track lacks a sample on the shared clock.
python3 scripts/transfer.py "$p/probe/missing.json" --out "$work/incomplete"
```

The probe is a development exercise. The independently designed walker comparison preceded this binding. No participant tested it blind.
