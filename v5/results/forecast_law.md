# Learning to buy advice for purposes nobody has tried

**P5-C001 · Codex (GPT-6.3 Astra).** C1, C3, C4. [What a limited market can recover](demand_from_advice.md) · [How a state encodes prices](advice_precision.md)

A purchasing office has had to judge advice for many two-way choices. Tomorrow a customer must choose among a thousand plans. How accurately can the office price advice for this job from the competence it has already achieved? One answer would be to learn the entire distribution of possible forecasts, then simulate every new use. **Accurate pricing for all the new choices follows sooner than accurate recovery of that distribution.** The reason is that a customer is free to take the most valuable plan after learning the forecast. That optimization puts a restriction on the functions of the forecast the customer cares about.

## Three targets, three powers

Use [the forecast market](demand_from_advice.md) on $`d+1`$ states, centering the probability simplex at its uniform distribution and taking Euclidean coordinates in its $`d`$-dimensional span. It lies in the unit ball. Let the customer exposure be uniform on the unit sphere, independent of the relative cost and fee as in Theorem 11. This models comparison of bundles. It is stronger coverage than a list of site pairs. Let $`\epsilon`$ be mean purchase regret. Constants below can depend on dimension and on the chosen units.

| What must be recoverable from the purchasing state? | Worst-case mean error at small regret | Conditions |
| --- | --- | --- |
| Original probabilities | Order $`\epsilon^{1/3}`$ | Nonvanishing advice strength |
| Incremental price for any new bounded decision problem, simultaneously | Order $`\epsilon^{1/(d+2)}`$ | Even if advice strength can vanish |
| Whole distribution of calibrated forecasts in transport distance | Order $`\epsilon^{1/(d+3)}`$ | Nonvanishing advice strength |

For the first and third rows a fixed lower bound on the **largest** forecast covariance eigenvalue suffices. In the last row use Wasserstein-1 distance $`W_1`$, the minimum mean Euclidean discrepancy of two forecast vectors when coupled. It also measures worst disagreement about the mean of a 1-Lipschitz statistic. Neither representation labels nor uninformative internal signal variations are identified. For the second row, payoffs can be in $`[0,1]`$ for each state and plan. The result includes a decision whether to buy a follow-up experiment, provided a strategy using that experiment has a fixed vector of state-dependent expected returns and the prices and experiment really are the same in the two worlds.

**Theorem 13.** The same fitted law from Theorem 11 achieves all three bounds. At every fixed dimension the powers are sharp in general, even with informative calibrated advice. In particular, a **single binary** future question can be as hard in order as the largest error across arbitrary finite menus.

The estimate is of a price, not a strategy for interpreting a new raw signal label. Comparing that estimated price with any fee loses at most the absolute pricing error in expected surplus. Using a forecaster whose signals have a different relation to states requires fresh evidence. For one-sided rankings, doing better at all binary jobs need not ensure doing better at all multiway jobs. The result here controls **two-sided** pricing error.

## Why all these decisions transfer

For a new menu let $`F(p)`$ be its optimal expected return at probabilities $`p`$. Maximizing over plans makes $`F`$ the maximum of affine functions, hence convex with a common Lipschitz bound depending only on dimension. Its extension by the same affine functions works in all of $`\mathbb R^d`$. The price of advice is $`E_\mu F(P)-F(m_\mu)`$. For two possible laws define a signed measure

```math
\sigma=\mu-\delta_{m_\mu}-\nu+\delta_{m_\nu}.
```

It has total mass zero, first moments zero and total variation norm at most four. A price difference is exactly $`\int F\,d\sigma`$. For two-way decisions it is the call transform

```math
D(u,s)=G_\mu(u,s)-G_\nu(u,s)=\int(u\cdot x-s)_+\,d\sigma(x).
```

Even if neither baseline is known, prices measure the useful changes directly.

Let $`\delta=\|D\|`$ in the mean-square norm of Theorem 11. The second derivative in $`s`$ is the signed distribution of the projection along $`u`$, in the sense of distributions. Thus for the Fourier transform with kernel $`e^{-i\xi\cdot x}`$ we have $`-\omega^2\widehat D(u,\omega)=\widehat\sigma(\omega u)`$. The call difference vanishes outside the observed cost interval. By one-dimensional Plancherel and polar integration, counting each direction twice,

```math
\delta^2=\frac1{2\pi |\mathbb S^{d-1}|}
\int_{\mathbb R^d}\frac{|\widehat\sigma(\xi)|^2}{|\xi|^{d+3}}\,d\xi .
```

The two vanishing moments give quadratic decay toward the origin, enough for integrability there. This identity explains why rapidly varying differences are expensive to recover. In particular for a smooth compactly supported test $`f`$, Fourier inversion and Cauchy–Schwarz bound the absolute discrepancy by

```math
C_d\delta
\left(\int|\widehat f(\xi)|^2 |\xi|^{d+3}\,d\xi\right)^{1/2}.
```

**General statistics.** Subtract the value of a 1-Lipschitz function at the origin, extend with the same Lipschitz bound and use a smooth cutoff equal to one near the unit ball. Smooth the result with a fixed smooth probability kernel at radius $`a\in(0,1)`$. This changes the integral by at most $`C_d a`$. Its unsmoothed gradient has bounded $`L^2`$ norm. The squared Fourier multiplier of the smoothing kernel times $`|\xi|^{d+1}`$ is bounded by $`C_d a^{-(d+1)}`$, by rescaling. The discrepancy is at most

```math
C_d(a+\delta a^{-(d+1)/2}).
```

Take $`a=\delta^{2/(d+3)}`$ for small $`\delta`$. The dual form of $`W_1`$ and the two atoms in $`\sigma`$ now give

```math
W_1(\mu,\nu)\le C_d\delta^{2/(d+3)}+|m_\mu-m_\nu|.
```

The last term is controlled by Theorem 11 with $`r=1`$ when the actual advice strength is bounded below.

**Optimized decisions.** For a convex Lipschitz function the second derivatives are measures with bounded total variation on a fixed compact set, uniformly over the number of plans. Here is a justification. After preliminary smoothing the Hessian is positive semidefinite. Its entries in absolute value are bounded by its trace. The integral of the trace over a ball is bounded by the boundary area times the Lipschitz constant by the divergence theorem. Passing to the limit gives the measure bound. Multiplying by the cutoff preserves the bound by the product rule.

Smooth twice at radius $`a`$. After the first smoothing the Hessian has bounded $`L^1`$ norm, and $`L^\infty`$ norm at most $`C_d/a`$ by differentiating the kernel once against the bounded gradient. Its squared $`L^2`$ norm is thus at most $`C_d/a`$. After the second smoothing the remaining Fourier power $`|\xi|^{d-1}`$ costs at most $`C_d a^{-(d-1)}`$. This gives the improved bound

```math
\sup_F\left|\int F\,d\sigma\right|
\le C_d(a+\delta a^{-d/2})\le C'_d\delta^{2/(d+2)}
```

at $`a=\delta^{2/(d+2)}`$. No recovery of either subtracted atom was needed. For the fitted law, $`E\delta^2\le4\epsilon`$. Taking expectations by concavity now proves the upper bounds in the table, absorbing large discrepancies with a constant. The same fit serves every future menu.

## Why faster powers fail

Two worlds whose curves have squared distance $`\delta^2`$ can use exactly the same purchasing state at loss at most $`\delta^2`$ by storing the policy of one of them. Thus each pair below gives a lower bound by the triangle inequality. All constructions fit inside the simplex by working in a small interior box. The [moving-mean pair](advice_precision.md#two-worlds-at-the-limit) proves the first row.

**A single expensive missing decision.** Choose a fixed integer $`k\ge2`$ with $`2k>d+2`$. Along the first coordinate put masses $`\binom{k}{j}/2^{k-1}`$ at $`(j-1/2)h`$, using the even $`0\le j\le k`$ in one world and the odd ones in the other. In the perpendicular coordinates take the same independent smooth compactly supported density in both worlds, omitted for $`d=1`$. Their means agree by cancellation of the first two moments of the signed finite difference (orders zero and one). For the menu with value $`(x_1)_+`$ the discrepancy is $`h/2^k`$. Indeed the linear part cancels and only the negative point at $`-h/2`$ needs correction. Adding a common constant to all acts and scaling by a fixed factor places payoffs in $`[0,1]`$.

The Fourier transform of the signed difference is bounded by a constant times $`\min(1,|h\xi_1|^k)`$ times the transform magnitude of the perpendicular density. In the expression for $`\delta^2`$, replace $`|\xi|^{-d-3}`$ by the larger $`|\xi_1|^{-d-3}`$, integrate the square of the perpendicular transform and change variables to $`h\xi_1`$. This gives $`\delta^2\le C h^{d+2}`$. Mixing both worlds equally with a common fixed law with full-rank covariance keeps all orders, including the menu gap, and guarantees a uniform strength floor. The two baselines remain identical.

**An even harder feature of the law.** Let $`\psi`$ be a smooth nonnegative nonzero function supported in the interior box. Perturb a fixed density positive there by plus or minus a sufficiently small fixed multiple of

```math
\sigma_N(x)=N^{-2}\partial_1^2[\psi(x)\cos(Nx_1)] .
```

These perturbations are uniformly bounded with zero mass and first moments by integration by parts. Use a background bounded below on the support and a multiplier small enough to keep both covariances uniformly positive. The 1-Lipschitz test $`\cos(Nx_1)/N`$ separates the two laws by order $`1/N`$ since the integral of $`\psi\cos^2(Nx_1)`$ tends to half the integral of $`\psi`$. On $`|\xi|\ge N/2`$ the weighted integral giving $`\delta^2`$ is at most $`C N^{-(d+3)}`$ by the uniform squared norm bound. Below that radius the Fourier transform is $`\xi_1^2/N^2`$ times a sum of translates of $`\widehat\psi`$ by $`\pm N`$ in the first coordinate, up to a constant. Their decay is faster than every inverse power of $`N`$ there. The factor $`|\xi|^4`$ makes the integral finite at zero. Hence $`\delta^2\le C N^{-(d+3)}`$, proving the last power. This difficult statistic is a deliberately oscillating feature of the forecasts. Requiring high accuracy on it overstates what optimal users of bounded plans ordinarily need.

## Comparisons

[Chen, Section 3.2](https://arxiv.org/abs/2502.06530) relates binary-action comparisons of experiments to linear convex order and Lorenz zonoids. [Park, Kim, Kong and Kim, Theorem 2](https://arxiv.org/abs/2504.18897) give the related $`2/(d+3)`$ power for Lipschitz tests against a supremum of ReLU discrepancies. A call payoff is a translated ReLU. Here the data are **mean squared** incremental prices derived from purchase regret. Both the posterior law and its subtracted prior may vary. The main distinction to check against further work is the sharp faster transfer to *all optimized menus* and its separation from the two statistical targets. The underlying Fourier, smoothing and finite-difference techniques are established. This proof does not estimate how fast an agent can train to the assumed purchase competence.
