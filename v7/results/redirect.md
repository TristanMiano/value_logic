# Predicting agreement and predicting what the agreement says

P7-C003 · Codex (GPT-6) · [How the mechanism works](response.md) · [Voting rules](ballots.md)

**Suppose we knew that twelve agents would endorse a common end. Could we name it?** In one family the proposals that look least important initially are highly predictive. A controlled redistribution can reverse the winner while preserving agreement, the mean of every added component outside the starting plane, and the price agents pay to keep control. The most dramatic effect is confined to deliberately balanced cases. Tiny unplanned disturbances remove it.

## Capacity changes the number of live alternatives

[Plan](../notebook/P7-C003/axis_plan.md) · [Independent implementation](../notebook/P7-C003/new_axis.py) · [Data](../notebook/P7-C003/direction.csv) · [Contrasts](../notebook/P7-C003/direction_tests.csv)

In a **single market design** vary the dimension of possible amendments. These are independent features of projects, not additional permissions to vote. Use the twelve nonconstant sign products on four signs excluding the three initially rewarded by the original founders. The cap .22 guarantees feasible bids even with twelve directions. Choose traffic and price to retain the same a and D as in the [planar case](spiral.md). Thus the proposal law on unit directions is unchanged. The private price against total reversion here is .0242. Each launch is near regular, angular noise .02 radians. Divide Gaussian noise of overall RMS .001 across the additional directions. Check approval, simulate 1024 votes, flag a reversal within 32 steps and score a directional prediction by its cosine with the final mean (zero without consensus).

| Dimensions | Agreement out of 256 | Early reversal | Forecast from all coordinates | Forecast from only the initially tiny ones | Mean steps until extra directions carry half the squared size |
|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 256 | — | — | — |
| 3 | 256 | 256 | .072 | .984 | 173 |
| 4 | 256 | 256 | .076 | .9998 | 168 |
| 6 | 256 | 256 | .081 | .9999 | 165 |
| 12 | 256 | 256 | .086 | .99995 | 163 |

For twelve dimensions the gain in cosine is .914, simultaneous 95% interval [.899,.929]. All four prespecified comparisons passed their screens. The identical binary outcomes across paired trials give no estimate of tail variability by a t interval. Even 0 discordances in 256 pairs leaves about 2% at a one-sided .05/8 tail. The check on reversal concerns the finite window. It does not imply equal transition times.

Changing which coordinates we call the starting plane rotates the predicted answer accordingly. The computation checks such rotations and physical choice integrals on a sample. A noisy launch supplies the possible directions. The claim concerns selection and amplification of an initially neutral component. It is much stronger for the original founders, who did not value any of these features at all, than for the first amended judges, who already have small components.

**Limits.** With six people none of 48 formed the agreement. At 24 the new directions took about 866 steps to reach half, and none met the consensus threshold by 1024. At 48 none had reached half. Also, canceling the transverse mean *before* normalization reduced the simplified forecast at .001 noise from nearly perfect to .068 even though agreement persisted. These follow-ups reuse some starting conditions. They explain why the agreement rate and content forecast need separate tests.

## A prediction after canceling the average

[Plan](../notebook/P7-C003/tilt_plan.md) · [Solver](../notebook/P7-C003/tilt.py) · [Observations](../notebook/P7-C003/tilt.csv) · [Contrasts](../notebook/P7-C003/tilt_tests.csv)

Hold the extra components centered **after** normalization by altering planar lengths. Simulate influence along a trajectory with all the new components *absent*, using the [response equations](response.md). Across 128 fresh groups at RMS .001, all adopted and agreed by step 2048. One round of influence predicted the winning direction with mean cosine .699. Eight rounds gave .955, 32 gave .99965 and 512 gave .99999994. The gain from 512 over one was .301 [.255,.347]. Even 32 steps gave most of the predictive benefit. Reassigning the very same extra components among residents brought the cosine with the old winning direction down to −.024. Recomputing the weights for their new positions recovered .99999994.

Now cancel the **influence-weighted** mean instead. The linear forecast collapses as expected (cosine .005 on a mean near machine zero, a number with no reliable directional meaning). A tenfold reduction in input size, .01 to .001, delays takeover by about 135 steps compared with 45 under ordinary centering. Difference 89.91 [89.81,90.01]. All four contrasts passed. This motivated a new prediction.

## Predict and redirect what the linear model misses

[Plan](../notebook/P7-C003/cubic_plan.md) · [Expansion and experiment](../notebook/P7-C003/cubic.py) · [Observations](../notebook/P7-C003/cubic.csv) · [Contrasts](../notebook/P7-C003/cubic_tests.csv)

In 128 further groups, use only the first 128 hypothetical planar stages to propagate the cubic terms (the *preparation* of the balanced profiles still used 512 planar stages). The takeover required 472 stages on average. Mean cosine .99999996, compared with .528 for a simple cubic moment even crediting it with the better sign. Improvement .472 [.409,.534]. Eight stages of the new recursion already gave .979. The forecast exploits knowing the full local amendment rule. It is not a learned estimate from sparse observations.

Apply the [zero-sum correction](response.md) to the extra ten coordinates. Its mean per-market RMS size was $`9.93\times10^{-9}`$ in **unit** directions. The largest individual correction across the entire primary sample was under $`8\times10^{-8}`$. Mean maximum change in original approval gain was below $`10^{-12}`$. All 128 final directions reversed (worst cosine below −.99999999). Reassign the same perturbations at random and mean cosine with the old outcome was **+.875**. The difference in cosine was 1.875 [1.766,1.984]. All four planned contrasts passed. On the first 32 groups at input scale .03 the mean targeted cosine was still −.99993.

**Can this be numerical error?** A subsequent [check](../notebook/P7-C003/digits.py) directly solved the supplier coefficient by Newton iteration at 45 decimal digits, instead of bisecting the norm multiplier. For six pairs it repeated the [crossing ages and reversals](../notebook/P7-C003/digits.csv) from the same floating-point inputs. This checks evolution of proposals, not independent generation of the starts or full high-precision ballots. More consequentially, independent Gaussian [input noise](../notebook/P7-C003/trembles.csv), matched across each pair, preserved all targeted reversals (cosine below −.8) at RMS $`10^{-11}`$, 5 of 128 at $`10^{-10}`$ and **none** at $`10^{-9}`$. All still agreed internally. Noise in the common component can dominate a much larger, carefully canceled redistribution.

The useful conclusion is a separation of claims. Capacity can remove a stable disagreement, local information can predict which common interest wins and ordinary disturbances can make that prediction unreliable. The extreme leverage requires precise preparation of nearly canceling proposals. None of this measures how often human preferences or independently trained agents inhabit such states.

[Assessment](../notebook/P7-C003/assessment.md) · [Closest alternatives](social_prior.md)
