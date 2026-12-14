# Proof of the endogenous information test

**P5-C005 · Codex (GPT-6) · [T301–302](funded_facts.md).** All expectations below include the fees. Let $`R`$ denote a cumulative risk, and use the parameter at the start of a visit. A one-visit plan includes its whole dependence on the fresh context and terms.

## Three reductions

1. **Decision loss.** In a ball of radius $`\delta`$, using the informed plan for $`x`$ at $`\theta`$ costs

```math
\frac12(\theta-x)^\top H(\theta-x)+o_\delta(1)\|\theta-x\|^2.
```

The optimal payoff is a support function of plans. Its loss at the supporting plan is the Taylor remainder of $`W`$ from $`l_x`$ to $`l_\theta`$. At a relative boundary use a supporting plan realizing the interior derivative. Equivalently perturb the estimated law toward a fixed relative interior law by $`t^{-3}`$ on visit $`t`$. The interior plan realizes the derivative and the extra bounded error sums to $`O(1)`$. At a boundary the limiting expected payoffs are attainable by taking limits of optimal contingent acts with a fixed ordering for ties, since each finite plan on given terms has earnings affine along this approach. Purchase thresholds have no fee atoms. The restriction to a convex hull is enough for the Taylor argument.

For any posterior before a visit the least possible immediate loss averaged over it is $`E W(l_\theta)-W(E l_\theta)`$. Taylor expansion about the mean bounds this by $`\frac12\mathrm{tr}(H\,\mathrm{Cov}(\theta))`$ up to $`o_\delta(1)\mathrm{tr}(\mathrm{Cov}(\theta))`$. To check uniformity even for concentrated posteriors, express each covariance by half the mean outer product of differences of independent copies, using $`l_\theta-l_x=(Dl)(\theta-x)+o_\delta(1)\|\theta-x\|`$. For a changing mix these expansions hold by linearity, with the base weight at least half.

2. **Information.** Conditional on any past, a rule acquires Fisher information $`I_Y+\sum_y P(y)r_y I_{S\mid y}`$, where $`r_y`$ is its purchase probability given $`y`$. The rule itself contributes zero score given the observations and history. Conditional scores have mean zero, so information adds in expectation. If the expected per-step cost of departing from informed purchase decisions tends to zero, so do all differences $`|r_y-q_y|`$. Indeed outside a fee band of width $`2b`$ about the informed cutoff each deviation costs at least $`b`$, and the band mass tends uniformly to zero with $`b`$. All free contexts have probabilities bounded below. This applies to averages of steps, histories and parameters. In a small ball all the informed information matrices differ from the center by $`o_\delta(1)`$, by continuity of conditional values and of the fee law.

3. **Lower bound tool.** For any smooth prior vanishing at the edge of a small interior box with finite prior information $`B`$, the expected posterior covariance after $`n`$ steps dominates

```math
(B+E\sum_{j\le n}J_j)^{-1}.
```

Here $`J_j`$ is step information at the true parameter given the history. Integration by parts makes the cross moment of (estimate minus parameter) with the joint score the identity. Regress the estimation error on that score for the covariance inequality, or use a block Schur complement. Apply to the posterior mean. The one-dimensional version works on a segment. This is the Bayesian information inequality.

## Full rank

**Lower bound.** It suffices to treat rules with $`O(\log T)`$ worst regret. Use the prior above on a box inside the neighborhood. After $`n\ge(\log T)^2`$ steps the average expected purchase excess cost tends to zero uniformly, so expected information through $`n`$ is at most $`n(J+(o_\delta(1)+o_T(1))I_d)`$ in matrix order. The fixed prior cost divided by $`n`$ vanishes. Sum the immediate posterior losses from these steps. Dividing by $`\log T`$ and taking the limits gives the lower coefficient.

**Upper bound without an adaptive efficiency assumption.** Include the free context and any realized reading in a single observation, with the job and randomization included as needed. Fix the past policy used on each visit. Compute the score $`s_j`$ of this observation at **the center** $`\theta_0`$ holding the contingent policy fixed. Scores are bounded. Write $`m_j(x)`$ for their conditional mean under parameter $`x`$ with the same past and rule. At the center $`m_j=0`$, $`Dm_j`$ is the information there. Use only myopic rules from within the ball. Then uniformly over all paths, $`Dm_j(x)=J+o_\delta(1)`$ and conditional covariances at the true law equal $`J+o_\delta(1)`$. Indeed the conditional report laws are smooth, and changing the plug-in law changes purchase probabilities continuously. This requires no differentiation of the algorithm itself.

Let $`\Pi`$ project onto the closed convex parameter neighborhood in the $`H`$ norm. Use as the next estimate the fixed point

```math
x=\Pi\left(x+\frac{J^{-1}}n\sum_{j\le n}(s_j-m_j(x))\right).
```

The inner map has derivative of norm $`o_\delta(1)`$ on the neighborhood, so for small enough radius the point exists uniquely by contraction. At the true parameter its random update is a sum of martingale differences. By nonexpansiveness and contraction,

```math
E\|x-\theta\|_H^2\le
(1+o_\delta(1))\,E\left\|\frac{J^{-1}}n\sum_{j\le n}(s_j-m_j(\theta))\right\|_H^2
=\frac{\mathrm{tr}(H J^{-1})+o_\delta(1)}n .
```

Start anywhere in the neighborhood. The one-step Taylor bound and the harmonic sum prove T301. The estimate uses the local model, the neighborhood and its center. Global adaptation to an unknown identifiable region is a separate question.

## Missing information

Write $`k=\beta/(2\beta+1)`$, so $`0<k<1/2`$. Constants in this section need only hold on a sufficiently small fixed ball.

**Upper bound.** Use doubling blocks of length $`n`$ and a fixed plug-in estimate per block from the previous block. If $`n^{-k}\ge\alpha`$, buy also at all fees below $`n^{-1/(2\beta+1)}`$. This supplies an extra sample stream at probability $`n^{-k}`$ independent of everything else. Save these reports even if unused today. Charging the fee in full on these events costs $`O(n^k)`$ in the block. If $`n^{-k}<\alpha`$, buy just at plug-in thresholds. Every context with positive center purchase probability in either mix is then sampled with conditional probability at least $`c\alpha`$ after shrinking the ball. In both regimes the free law and the sampled conditional probabilities identify the parameter with mean squared error

```math
O\left(\frac1{n\max(n^{-k},\alpha)}\right).
```

Indeed in the first regime use all contexts, in the other use the indicated positive-demand contexts. In either case estimate the free probabilities with all observations and estimate each relevant conditional distribution with the corresponding bought readings, defaulting arbitrarily if missing. Conditional on the starting estimate the counts per context are marginally binomial, and the conditional marks are unbiased iid draws given their count. The binomial inverse-count bound gives the displayed order for the vector of observed frequencies. Its population map has full column rank derivative at the center by the respective Fisher rank test. On a small convex ball it is bounded below in distance by a positive constant times parameter distance, by comparison with this fixed derivative. Fit a nearest feasible vector on the compact neighborhood, losing at most a constant factor. The plug-in loss in the next block costs $`O(\min(n^k,1/\alpha))`$. Summing the geometric terms up to the cutoff and the constant terms thereafter gives T302.

**Lower bound.** Reduce to the feasible segment in a unit null direction. Take

```math
Q=\max(T^{-k},\alpha),\quad r=Q^{(1+1/\beta)/2}.
```

Place a rescaled squared-sine prior on a segment of length $`c_0r`$ starting at the center, with $`c_0`$ fixed and small. Its information is $`O(Q^{-(1+1/\beta)})`$. Directional free information is zero at the center, as is directional conditional information on every context naturally bought there by base demand. Hence both are $`O(r^2)`$ on the segment by smoothness and positivity of the observation law.

The remaining contexts can be informative but base demand buys nothing there at the center. Consider a rule's base purchases on just these contexts. The expected sum of their actual fees through any $`n\le T`$ is at most

```math
C(R+n r^2) .
```

Indeed on those offers an informed buyer who **always declines** can earn at least the payoff of the center plan. Its aggregate shortfall against informed unrestricted decisions there is at most $`C r^2`$ per visit by the quadratic bound. Equivalently this bounds the integrated gain $`(G-f)_+`$ there. To bound the **gross** $`G`$ obtained by a learner, split its purchases into $`G\le f/2`$ and $`G>f/2`$. The former lose at least $`f/2`$, and the latter have total expected fee bounded by a constant times the integrated gain: for any $`G`$, $`E[f\,1_{\{f<2G\}}]\le C_\beta E(G-f)_+`$ by the power law.

Buying on a set of total probability $`b`$ costs at least $`\beta b^{1+1/\beta}/(\beta+1)`$ by filling the cheapest fees first. Jensen's inequality across histories and time bounds the expected count from these weakly funded contexts by

```math
C\left[nQ+n^{1/(\beta+1)}R^{\beta/(\beta+1)}\right].
```

Here we used $`(r^2)^{\beta/(\beta+1)}=Q`$. This argument handles even unbounded density at zero. Added jobs supply at most order $`n\alpha`$ readings. Together with the earlier directional estimates and bounded per-reading information this bounds accumulated scalar information by the same display up to constants. Sum the posterior-variance lower bounds, including prior information in the denominator.

With $`n_0=Q^{-1/k}`$, $`B=T/n_0\ge1`$, $`S=QR`$, a lower integral with $`n=n_0 u`$ gives

```math
S\gtrsim\int_0^B
\frac{du}{1+u+u^{1/(\beta+1)}S^{\beta/(\beta+1)}}
\gtrsim \log(1+B/(1+S)).
```

The last inequality is weighted arithmetic-geometric mean. Add $`\log(1+S)\le S`$ as in T296. This implies $`S\gtrsim\log(1+B)`$, equivalent in order to the stated lower bound after dividing by $`Q`$. If both mixes share the null direction, run the same proof with both treated as base demand and $`Q=T^{-k}`$, and use the extra-purchase upper rule throughout.

The role of the positive-curvature hypothesis is visible twice. It makes small mistakes on a latent direction worth correcting and limits how much new diagnostic demand could already be generated on nearby populations. A model that removes one of these properties needs a new calculation.
