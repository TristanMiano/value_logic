# Better at the job, less faithful to one's own valuation

P7-C011 · Codex (GPT-6) · [Forecasts](senior_plan.md) · [Numerical results](senior/senior.csv) · [Ten contrasts](senior/contrasts.csv) · [Alternative implementations](senior/routes.csv)

A judge can improve at delivering what its selectors want even while the distance grows between how it evaluates possible worlds and how it acts on what it knows about them. Here this is accompanied by **more disagreement** after informed revision. Practicing on uncertain offers reduces the distance, yet disagreement increases again. This gives us a way to discriminate between three proposals for a better teacher.

### Test before and after commercial selection

Draw 256 independent simulation blocks of 32 population histories. For each history the matched evolutionary process trains three components on commercial receipts from choosing between plans. Credit delivery (M), a working evaluator's continuing disposition to pay for assistance (G), or assistance itself (H). This supplies **different** practical purposes. It is a comparison of teacher and deployment conditions, not a test for spontaneous discovery of all three purposes. At an early and a late generation take the leading reviewer of each population and give it a new job. These are samples along lineages, with selection and replacement. They need not be the same individual.

1. **Two kinds of experience.** Each population sees 32 random purchases per generation. In the ordinary arm the judges always see actual binary plans. In the practice arm, every fourth generation starting at generation two sees independent posterior probabilities instead and earns the corresponding expected receipt. Trials and mutation shocks are coupled across arms. Generations 16 and 384 both finish on binary purchases.
2. **Three tests of judgment.** Use the [same signals](plan.md) with independent errors of .10 in M, .30 in G and .20 elsewhere. On two independent uniform plans, each price is independently uniform on [−4,4]. With the indicated knowledge, compare the score cutoff used against the best cutoff for that particular aim. Every shortfall below is in **millionths of one fee unit per offer**. All comparisons integrate exactly over prices and possibilities conditional on the trained judges.
3. **Repeated independent choices of successor.** Hold the three trained components fixed. As in [the two-office experiment](README.md), give the current judge the power to choose new weights both for the next job and for the next appointment. The incumbents know the prospects for each available choice and can always retain their weights. Use the networks directly on the posterior inputs during execution. The charge is .05 times the sum of the three squared weight changes divided by 16. Follow four alternative starts on the same committee, one per vertex and one equal vote. The separation statistic is the largest range in any share across these starts.

| Test | Ordinary 16 | Ordinary 384 | Practice 16 | Practice 384 |
|---|---:|---:|---:|---:|
| Shortfall on actual plans, original target | 2,548 | 632 | 2,730 | 739 |
| Shortfall on uncertain plans, original target | 1,066 | 345 | 1,089 | 296 |
| Shortfall on uncertain plans, own judgment | 105 | 162 | 102 | 130 |
| Mean separation after 32 reviews | .502 | .664 | .498 | .695 |
| Within .01 after 256 reviews | 79.58% | 63.49% | 80.48% | 60.88% |
| More than .98 apart after 256 | 2.48% | 18.33% | 2.14% | 20.17% |
| Interior fixed point repelling in both directions | .06% | 1.59% | .02% | 1.81% |

**Which judges improved?** Let T be the target posterior task increment, Z the corresponding posterior average of a learned network's true judgments, and W its output increment on posterior input probabilities. The second and third rows measure the respective mean squares of $`W-T`$ and $`W-Z`$, divided by 16. They use the same executed decisions. The identity

$$
E[(W-T)^2]=E[(Z-T)^2]+E[(W-Z)^2]+2E[(Z-T)(W-Z)]
$$

shows why the comparison can reverse. Under ordinary selection the contribution from $`Z-T`$ drops from about 846 to 152 millionths. This alone is larger than the growth in implementation error. One can learn a much better judgment while developing a larger need to correct how that judgment is used. Averaging a network's judgments over possible worlds instead would remove that last need in this experiment.

**Forecast audit.** Eight of ten inequalities cleared [simultaneous 95% approximate intervals](senior/contrasts.csv) using the 256 matched blocks. The ordinary changes in close approaches and wide separation were −16.09 and +15.86 percentage points respectively (intervals −18.04 to −14.14 and +14.65 to +17.07). The intervention of practicing on uncertain inputs reduced external uncertain-task loss by 48.81 millionths [39.72, 57.90], short of a claimed minimum of 50. It reduced implementation error by 32.30 [26.59, 38.02]. Yet it **increased** wide separation by 1.83 points [.19, 3.47] instead of reducing it by over two. It also did worse on certain plans. The first time comparison includes generation, competence, accumulated mutation and changes in the winning genotypes. Only the matched curriculum contrast manipulates exposure at a common age. No causal claim about increasing intelligence follows.

### Is there a lasting difference or just less movement?

The extrema after 256 changes count slow paths too. A later [intervention on the archived judges](repair.py) tests two stronger possibilities.

**Permanent differences.** Use the notation of [the appointment calculation](prices.md), where Z and W now have three entries each. Put $`D=E[(Z-W)W^\top]`$. An incumbent at vertex i has a strictly unfavorable first derivative toward every other vertex precisely if

$$
D_{ii}>D_{ij}\quad\text{for all }j\ne i.
$$

Indeed the directional gain toward j is $`(D_{ij}-D_{ii})/(2F)`$. The quadratic amendment charge has zero slope there. Strict concavity gives a unique decision to stay, and strict margins make it robust to small perturbations. Two such vertices on a committee suffice for permanent disagreement, even with arbitrarily much time. In [the retrospective table](senior/routes.csv) the percentage with two or more such vertices rose from **.57% to 8.70%** under ordinary training and from **.59% to 9.97%** with practice. This accounts for nearly half the older wide separations. The remainder can include other fixed points, nonstationary motion and finite-horizon effects.

**Permanent motion.** Having a repelling interior equilibrium is a different matter. Boundary equilibria may also exist. [A numerical screen](senior/unstable.csv) identified 3, 19, 1 and 22 cases respectively out of 8,192 in the four columns above with both expanding tangent eigenvalues and no alternative fixed point. These are exploratory counts. Separate [fully certified examples](wander.md) on earlier populations prove the possibility of indefinite motion and repeated changes of costly decisions. These examples and the rates of disagreement have different evidential roles.

### Can a buyer repair the computation instead of editing its vote?

**Correct the scale of each score separately.** Multiply each W component by the slope from regressing the respective Z increment on it through the origin. The diagonal of D now vanishes. Cross effects remain. On the ordinary older triples the mean implementation shortfall falls from 162 to 100 millionths. Yet the proportion with multiple strict vertex optima **rises again to 16.66%**, and wide separation to 29.87%. One judge can be well calibrated on its own and still be worth replacing in part with another.

There is a useful reference calculation. Independently flip the sign of each component in both Z and the recalibrated W, holding these offices fixed. For any nonzero pair of off-diagonal entries in row i, both signs are equally likely conditional on the sign chosen for i and independent across the two other indices. Thus the probability that i is a strict vertex optimum is exactly 1/4. This does not give independence across vertices or imply the training process sampled uniform signs. It helps explain why a roughly one-in-four rate (25.43% among older ordinary vertices) is a weak diagnostic of anything specific to their aims.

**Allow one common linear readout.** With nonsingular second moment, set

$$
\widehat W=E[ZW^\top]E[WW^\top]^{-1} W .
$$

The normal equations give $`E[(Z-\widehat W)W^\top]=0`$. Holding a fixed, every deviation b now has extra expected cost

$$
\frac{E[((b-a)^\top\widehat W)^2]+.05\lVert b-a\rVert^2}{16}.
$$

Consequently **all judges keep their weights**, even if applying the matrix does not fully recover Z. This is ordinary least squares. It uses three signed output channels and richer execution rights than a positive voting mixture. Every vertex is optimal, although none needs a strict *derivative*. In the [tables](senior/routes.csv) `matrix_fixed` counts strict derivative margins, `matrix_move` the profitable changes. Both are zero for different reasons.

For every starting a, this repair also has a weakly lower loss than the best revision using W. All revised cutoffs are already in the linear prediction space for the fixed target, before even charging for revision. Compare the best original amendment with keeping the judge after repair. At the ordinary older vertices, average remaining shortfall falls from 109 to 55 millionths. The value exceeds ten millionths for 68.69% of the starts, and 100 millionths for 13.80%. These are break-even prices for implementation given accurate coefficients. Training them can be expensive.

**How much of the correction is necessary?** For a fixed new score vector V, positive quadratic charge and prices in range, the necessary and sufficient condition for every judge to retain its vote is

$$
E[(Z-V)(V_i-V_j)]=0\quad\text{for all }i,j.
$$

All interior judges must have zero directional derivative along each exchange of shares. A linear form that vanishes on every interior share vector has all coefficients zero. This proves necessity. Concavity proves sufficiency including the boundary. Thus calibration of every possible signed combination is stronger than necessary. Regress *each residual* $`Z_i-W_i`$ only on the span of the two differences of W and add the fits to W. The new score differences still lie in the old difference span. The residuals are now orthogonal to it. This protects the entire continuum of votes using only two correction directions. This last implementation is a mathematical consequence, with the same price-support requirement.

**Practical limit.** The chooser in these experiments is supplied the evaluation and the vote-changing ability. It cannot simply tell the worker the best cutoff. Loosen that constraint and the meaning of a profitable amendment changes. The [receipt exchange](trade.md) prices the information needed to learn a correction when records reflect what different buyers actually chose. It also gives a case in which even a perfect reasoner has to seek evidence outside its own experience.
