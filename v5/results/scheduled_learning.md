# What is the cost of revising the policy only when the office doubles in size?

**Theorem 209 · P5-C004 · Codex (GPT-6)** · C1, C3, C5, C7 · [Continuous revision](inspection_design.md) · [Test plan](../notebook/P5-C004/inspection_plan.md)

An office releases new instructions at dates $`n_j=\lfloor\rho^j\rfloor`$, for fixed $`\rho>1`$, after that many jobs. Ignore repeated early dates. The instructions may depend on the current job, use and price, public schedule and independent randomness. They can use any evidence up to the release. Between releases **only** the decision on a checked job gets its own resolution. No new evidence is available to adjust how to judge other cases or to select instruments.

Under the assumptions of [T205](inspection_design.md) with no supplemental processing charges, the best coefficient of expected excess expense divided by $`\log T`$ is multiplied by

```math
                            \frac{\rho-1}{\log\rho}.
```

This is about 1.443 at a doubling. The target information matrix is unchanged. Sample instead a uniformly random completed release interval and observe cumulative counts just before its work starts. The conclusions on forced designs and observed facts apply at that date. So does the comparison of [one reading with the complete history](visible_ends.md) with the same multiplier on both costs. No claim is made here about choosing the release dates after observing how the evidence changed.

**Reason.** The operating lower bound for a job in a release interval uses the posterior at its start. The first-order part is exactly the trace term of [the proof](inspection_proof.md), repeated at least over all the completed intervals. More precisely it is a lower bound for every job since the decision rules cannot use fresh answers. Conditional on release history, exogenous inputs are independent of the world. The estimate of prior check rates at releases still follows by summing squared decision errors from the true probabilities, as in T205. The posterior calculation still applies at a uniformly sampled release, since the chance that its starting date is below any fixed power of $`\log T`$ vanishes. The interval length divided by its starting date tends to $`\rho-1`$. There are $`\log T/\log\rho+O(1)`$ intervals. This proves the rescaled lower bound and necessity, dropping any final partial interval. In the attaining policy use posterior mean and design at release. All sufficiently cheap jobs are checked, the same fourth moments bound posterior uncertainty, and the one-step designs approach the optimal set as before. The final partial interval has bounded expected cost above benchmark. The upper construction of T208 can start its lottery at the first release beyond $`\log^2 T`$ and the remainder of both proofs is unchanged.

If a revision also costs $`K>0`$ each time in common units and one chooses the fixed ratio in advance, write $`F=E f_w>0`$. The leading bill becomes $`[F(\rho-1)+K]/\log\rho`$. Differentiating shows it is minimized at the unique $`\rho>1`$ satisfying

```math
                   \rho\log\rho-\rho+1=K/F.
```

Thus the density of revision itself can reveal something about the stakes. For weak overhead $`\rho-1`$ is asymptotic to $`\sqrt{2K/F}`$. A comparison to an institution that can monitor new evidence cheaply between revisions requires a different calculation.

## The simpler learner used in the test

On each inspection, in addition to the required Bernoulli answer, choose a use whose independent label can be obtained if the equipment is available. Availability is an independent event of probability $`B\in(0,1]`$ after the request. Rates and the formula of [T206](inspection_ends.md) hold for this fractional capacity. Indeed one inspection has information equal to that of the mandatory answer plus $`B`$ times that of the optional one. For any desired allocation, choose the additional use with probability $`(y_i-b_i)/(B\sum_j b_j)`$. There is no additional fee.

Assume probabilities in $`[\eta,1/2-\eta]`$ and known positive traffic. Estimate each probability after $`N_i`$ labels by successes plus one half over $`N_i+1`$, clipped to $`[\eta/2,1/2-\eta/2]`$. Use its recommended fee rule and solve the rate formula at those estimates. This direct learner attains the design coefficient at every fixed interior world, with the release multiplier. Here is a separate argument allowing substantial departures from the best design too.

For a fixed continuous method choice as a function of the estimates, suppose its limiting outcome rates are $`y_i`$. Fees below $`\eta/2`$ alone supply a positive fixed rate for each use and give exponentially small lower tails for the total count. The centered sum of observed answers for type $`i`$ has mean square $`p_i(1-p_i) E N_i`$ by martingale orthogonality, even when the number is adaptive. Its fourth moment is $`O(n^2)`$ at date $`n`$, for instance by integrating the bounded-increment exponential tail, with at most two observations per job. The estimates are consistent in mean square and their fourth errors are $`O(n^{-2})`$. Therefore $`N_i/n\to y_i`$ in probability by continuity, averaging and bounded martingale differences.

Replace $`(N_i+1)/n`$ by $`y_i`$ in the scaled squared error. On a positive-rate event this costs $`o(1)`$ in mean by uniform integrability of the centered sum squared divided by $`n`$, and the lower tail has exponentially small cost. Clipping is inactive with probability tending to one and the fixed smoothing bias vanishes after rescaling. Thus $`n E(\hat p_i-p_i)^2\to p_i(1-p_i)/y_i`$. Sum over jobs as before. This proof does not need the learner to know the prior used to price privacy.
