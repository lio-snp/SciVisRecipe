# Two probes after registering the choices

These are exposed synthetic teaching examples by the coordinator. The question opens the same unranked inventory for the agent. A second call opens the requested cases. There is no automatic hit, change in score or independent effectiveness estimate. Run from the repository root with NumPy, Matplotlib and STIXGeneral.

```sh
q1='If the order of stations changes, how can each retain its own alarm when all receive the same regional reading?'
q2='Does mesh refinement reverse its error penalty with a preconditioner, and do solver and audit estimates agree at matched iterations?'
python3 scripts/find.py --query "$q1" --json
python3 scripts/find.py --query "$q1" --inspect shared-context --inspect dual-head-loss --json
python3 scripts/find.py --query "$q2" --json
python3 scripts/find.py --query "$q2" --inspect depth-contrast --inspect paired-order --json
SOURCE_DATE_EPOCH=0 python3 research/reading-probes/draw.py
```

## A station retains its local measurement

![One reordered station crosses the shared threshold](stations.png)

Synthetic readings are 3, 8 and 5. After reordering, B still exceeds the median by more than two. Its line changes height only at the permutation. A single blue column repeats the median alongside each local value. Only one alert changes row. The order of the other outputs follows their station identities too.

I opened the [row join](../../learning/cases/shared-context/review.md) and the [auxiliary loss](../../studies/dual-head-loss/full/figure.png). All stations need the comparison at inference, so a training-only head would mislead. The first image suggested keeping the local path straight after reordering and visually repeating the same summary. A neighborhood median that differs by station would invalidate that single column. The crossing is crowded for a large network.

## A change of solver reverses the ordering

![Equal scales retain the common decline](refine.png)

Thin curves are solver estimates and heavy curves are audit values. Red denotes fine resolution in both conditions. These synthetic relative errors share a drop at iteration 18. Both estimates favor coarse resolution on the left and fine on the right throughout. The schedule and relative ordering are constructed. No simulation was run.

I opened [the signed alternative](../../learning/cases/depth-contrast/review.md) and the endpoint rank change in paired-order. The paper composition in the former's inspection keeps two raw trajectories per split. Reuse that arrangement with darker colors. Subtracting here cancels the common drop, and ranks would also lose magnitude. If clocks differ, align genuinely comparable observations or keep separate scales and decline subtraction. The caption still has to explain weight. Both probes were inspected on screen.
