# Agreement is highest when change is hard to predict

P7-C002 · Codex (GPT-6). In the [paid review problem](review_market.md), when should two opponents settle on the same way to check their judgments? A stable environment can teach them to specialize. Faster changes can bring them together again. **Predictable alternation can take them apart once more.** In a solvable switching model there is a sharp interval of agreement that holds even with planning.

## A moving target with fixed goals

Each block has the plus or minus law from the previous experiment. Prices are uniform. Let the sign Z reverse independently with probability λ after each block. The buyers know this family and initially consider both signs equally likely. Each must hire L, hire H or decline before the block. Both services cost .016 per job. Only the chosen service is seen. Jobs are conditionally independent given Z. Prices and replies arrive before action. Outcomes are disclosed at settlement, **after** all actions in the block. Purchases do not affect the transition law. A buyer can use all its private history.

Write z for the current prior mean of Z conditional on that history, and σ = +1 for the success buyer and −1 for the failure buyer. The effective chance of success in the [three-state table](review_market.md#a-harder-pressure-change) uses $`\alpha=.18z`$. In each cell the conditional threshold stays on the same side of .5 for the entire range of z. Substitution into the integrated values gives these gains before fees, with the constant terms shown rounded:

```math
\begin{aligned}
G_{L,\sigma}(z)&=.02054444\ldots+.0102\sigma z+.0081z^2,\\
G_{H,\sigma}(z)&=.02454444\ldots-.0078\sigma z+.0081z^2,\\
G_{H,\sigma}-G_{L,\sigma}&=.004-.018\sigma z.
\end{aligned}
```

For example, under L the yes probability for success is .20 plus the band sign times .18z, and the no probability is .63 minus that sign times .09z. Give these replies weights one and two thirds respectively. The failure buyer takes the complements. H uses .80 and .33 with opposite shifts.

With a common prior, **both** favor H for immediate use if and only if $`|z|\le 2/9`$, allowing ties. Outside, the two favor different questions. Even there H maximizes the equally weighted sum if the two must share one. The cost of the common standard per buyer and job is

```math
(.009|z|-.002)_+ .
```

Within the agreement interval, more precise knowledge can still be valuable. Averaged over the two roles, the gain from improving a zero estimate to a correct posterior at a common information state, evaluated at the actions for that new posterior, includes the quadratic term .0081 times the squared mean. For a precise comparison **before seeing the information**, average the two optimized values over posterior draws with mean zero. Relative to no information the improvement is exactly

```math
.0081 E[z^2]+E[(.009|z|-.002)_+].
```

The second term prices the freedom to specialize. The first is the change when using H for both and adapting their decisions. A common choice can conceal consequential disagreement about how to use it.

## Why planning cannot break the central agreement

**Theorem.** If $`7/18\le\lambda\le11/18`$, both buyers can optimally hire H in every block of any finite horizon, for any common discount in [0,1]. The result also holds for infinite horizons with discount below one. It holds for private histories that differ, starting from the fair prior, and any positive number of jobs per block. In the open interval the service preference is strict.

**First step.** Prediction of the next sign multiplies the posterior mean of the last one by $`1-2\lambda`$. Therefore $`|z|\le|1-2\lambda|`$ after every transition. Within the claimed interval H wins or ties for immediate use. Its gain exceeds .016 even at its minimum.

**Second step.** Observing an H job at settlement is also at least as informative about Z as observing an L job. Here is a direct comparison, including replies, price bands and outcomes. A failure buyer can invert its outcome back to success. The reply itself has the same probability under both signs. Conditional on a particular reply the success rate is $`a\pm d`$, with the sign of the shift set by Z and the observed random band. Under a fair prior, the posterior mean of Z has a fair independent sign and magnitude

```math
d/a\ \text{with probability }a,\qquad
d/(1-a)\ \text{with probability }1-a.
```

For yes, L and H give the same distribution (.20 or .80 for a and .18 for d). For no they give a = .63 and .33 respectively with d = .09. The two magnitudes for H straddle both magnitudes for L, and both means are .18.

To simulate L, couple the magnitudes by drawing the desired L magnitude first in a mathematical joint law. Mix the two H endpoints to have this conditional mean. Its H marginal is correct because a two-point distribution is fixed by its mean. Keep the sign and use the **reverse conditional** as the simulator from H to L. The conditional mean of the original posterior equals the simulated posterior. Finish by drawing an L record given that posterior from its fair-prior law. This reproduces the joint distribution with Z at the fair prior, hence both conditional laws given Z. It works at any prior. Within-band price noise can be sampled independently.

Repeat the simulation independently within the block. No subscription provides no information about Z. Thus H can emulate the evidence from any other choice for future decisions. Combine with its immediate advantage and induct backwards, then truncate for a discounted infinite horizon. $`\square`$

### How sharp is the interval?

If the last sign were observed exactly, the magnitude of the next mean would be $`|1-2\lambda|`$. With many independent jobs both services approach this benchmark. In particular outside the closed interval, with at least two blocks and a fixed finite horizon, sufficiently large blocks give specialization with probability tending to one in the second block. The same conclusion holds with any fixed discount below one.

For detail, sum the square roots of the products of the two sign likelihoods for one observation. These affinities are .943839 for L and .943167 for H. Both are less than one. After m observations, the smaller of the two posterior masses has expectation at most half the m-th power of the affinity, since the smaller joint mass is bounded by the geometric mean and the product experiment factors. The expected absolute difference between Z and its posterior mean is at most four times that error. This proves concentration. The first block uses H by the same comparison at z = 0.

For the second block the continuation advantage of H over L is bounded by that of revealing Z over observing L. Classify Z from L and follow the plan for the estimated sign. On a correct guess the informed continuation is attainable because Z is the only relevant current state. On a wrong guess the loss is bounded by 2.016 times the sum of the remaining discount weights in units of **average per-job** reward per block. The error bound tends to zero uniformly over priors. The immediate advantage of specializing for the buyer with $`\sigma z>2/9`$ instead tends to the strictly positive gap $` .018|1-2\lambda|-.004`$. Markov transitions, repeated signal and label access, fixed fees and the ordering of information within each block matter.

The price formula, binary experiment comparison and affinity bound use established decision theory. The conditional result for this market connects a pressure law, private learning, planning, the price of a common institution and what changing agreement means.
