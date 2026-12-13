# Can a narrower forecast interval retain coverage through a transit?

Two systems issue nominal 90% predictive intervals for the relative flux of the same simulated star one minute ahead. How much width does the narrower system save, and does it retain coverage at ingress, at egress and during a brief brightening near mid-transit? Check whether the full-event averages describe these three episodes. Where the systems miss, is the observation above or below the interval?

## Paired observations

The 141 target times run from −70 to +70 minutes at one-minute cadence. Time zero is the scheduled midpoint. Relative flux is a percentage of the undimmed reference flux, with 100% as the baseline. Each `pair_id` identifies one measurement. Its two records share the same target minute `x`, observation, unit and forecast horizon. The 282 records represent one event.

For each system, count an observation as covered when `lower ≤ observed ≤ upper`. Report the fraction covered and the mean of `upper − lower` in percentage points of relative flux. Use the same times for both systems. Local coverage at minute $t$ is the fraction covered over the 15 measurements from $t-14$ through $t$, inclusive. The first complete window ends at −56 minutes. Compare the windows centered on ingress (−32), the brightening (+3) and egress (+32), and check the rest of the event for departures.

## Synthetic experiment

Run `python3 generate.py` in this directory to reproduce `observations.csv`. The generator uses Python's standard library and a private `random.Random(37)` stream. It draws one independent standard normal deviate $Z_t$ per minute in increasing time order. All quantities below are synthetic.

The smooth reference dip $f$ and an edge weight $w$ are

$$
\begin{aligned}
f(t) &= 100 - 0.775\left[\tanh\!\left(\frac{t+32}{4.5}\right) -
\tanh\!\left(\frac{t-32}{4.5}\right)\right]
\left[0.85 + 0.15 e^{-(t/22)^2/2}\right],\\
w(t) &= 1 - \tanh^2\!\left(\frac{|t|-32}{4.5}\right).
\end{aligned}
$$

The observation adds a localized brightening and small noise whose scale varies with phase.

$$
Y_t = f(t) + 0.22 e^{-((t-3)/3)^2/2} + [0.052 + 0.020 w(t)] Z_t.
$$

At issue time $t-1$, both systems use the schedule alone. Their shared center $c_t=f(u)$ uses $u=t-0.8$, introducing a timing offset. Neither system anticipates the brightening. The intervals are $[c_t-r_t,c_t+r_t]$. **Phase-aware** uses $r_t=0.11+0.12 w(u)$ and **Fixed** uses $r_t=0.09$. The generator rounds centers and radii to six decimal places before constructing endpoints and stores observations to six decimal places.

These invented rules and the rounded dip illustrate one controlled comparison. No telescope measurements or fitted physical models enter the data. The nominal level is a design target with no calibration guarantee. The overlapping windows share observations, and a single realization cannot establish performance on other transits.
