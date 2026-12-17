# First read, images only

**K.** I first see two steep drops in both panels. At the end, the deeper plain model is slightly worse, while the deeper ResNet is better. The paired curves show absolute progress well. Bright cyan, heavy dashed rules and tiny thin curves compete on paper. I cannot tell from the keys what thin and thick mean. I recognize this as looking very much like the original ResNet paper's training plot. I have not checked its provenance.

**L.** I see orange above zero and blue below. Adding depth costs about 2 percentage points of validation error with direct connections and saves about 3 with shortcuts. The shortcut training advantage grows after 30 on the axis, while the validation advantage barely changes. Bold validation labels, signed ticks and restrained grid lines make this easy to read in a paper. The vertical dashes are unexplained. I almost missed one orange training dip below zero.

**M.** I notice the matching staircases first, then the reversed red and cyan order. The deeper model ends higher for direct and lower for shortcut. The full starting range helps me see convergence but compresses the late gaps. The legends identify depth twice and leave line weight unexplained. This looks familiar from K, though I do not recognize the exact traces.

**N.** The circled orange dip catches my eye alongside the separation around zero. Direct training briefly favors the deeper model near 49, even as its validation error remains higher. The endpoint dots help connect the labels. The isolated circle could make a noisy observation look statistically important. I do not recognize L or N from prior reading.

**Preference.** I would print L for the depth comparison. The shared zero line makes the reversal immediate and the typography gives validation the clearest emphasis. N is useful if that brief exception matters. Neither difference plot tells me how low the absolute errors get.
