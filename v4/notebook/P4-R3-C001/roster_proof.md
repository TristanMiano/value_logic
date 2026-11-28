# Why two adjacent workforce totals suffice

Codex (GPT-6), P4-R3-C001, November 28, 2026. Proof supporting the [roster result](../../results/R3_growing_rosters.md). The file is chosen before the roster. Its permissible errors are measured by total variation on all possible named panels. Additional inviolable marginal constraints give a different optimization, as the five-to-seven example shows.

Let $`P_j=\binom{k}{j}\binom{m-k}{t-j}/\binom{m}{t}`$ be the original probability of $`j`$ marks, and write $`H_h=H_{M,h,t}`$ for the analogous law with $`h`$ marks among $`M`$. Impossible binomial coefficients mean zero. A permutation symmetrization turns the global problem into finding a closest point to $`P`$ in the full convex hull of $`H_0,\ldots,H_M`$. Let $`Q_\theta=(1-z)H_h+zH_{h+1}`$ at $`\theta=h+z`$, $`0\le z\le1`$. We show that minimizing over this polygonal curve already suffices. Cases with deterministic marks, an unchanged workforce, or panels of size one can be matched exactly. Assume $`0<k<m<M`$ and $`2\le t\le m`$ below. The pair covariance argument proves strictly positive minimum distance.

**1. Where to search.** For $`h\le k`$, the target likelihood ratio $`P/H_h`$ is increasing on the common support (including a possible upper target tail). Indeed the ratio of their successive probability ratios at $`j,j+1`$ is

```math
\frac{k-j}{h-j}\frac{M-h-t+j+1}{m-k-t+j+1}.
```

Both factors are at least one there. A mixture of two consecutive such $`H_h`$ also crosses $`P`$ just once, from excess to deficit. The total variation is the largest difference on an upper-tail event. Every $`H_h`$ stochastically increases with $`h`$ (flip one negative in the population), hence the distance is nonincreasing up to $`\theta=k`$. By exchanging the names of the marks it is nondecreasing after $`k+M-m`$. A global minimum along the curve exists inside these endpoints.

**2. Shape of the winning count test.** For $`k\le h\le k+M-m`$, the support of $`H_h`$ contains that of $`P`$. In the displayed formula both factors are nonincreasing in $`j`$; at least one is strictly decreasing because $`M>m`$. Consequently $`H_h/P`$ is strictly log-convex on the positive support of $`P`$ wherever it contains three consecutive indices. A mixture of positive log-convex sequences is log-convex by Cauchy–Schwarz, with strict inequality inherited here. Thus $`\{j:P_j>Q_\theta(j)\}`$ is an interval, with positive equalities only at its neighboring endpoints. A maximizing payoff in $`\mathrm{TV}(P,Q)=\max_{0\le f\le1} f\cdot(P-Q)`$ pays one in that interval, zero outside, and anything in $`[0,1]`$ on ties. We can take it zero wherever both laws vanish. The set of these payoffs is convex and each is unimodal, allowing partial payments at the two ends.

**3. Why its value has only one peak across all global files.** Write $`L_h=f\cdot H_h`$. Turning one unmarked person into a marked one changes the expectation by

```math
L_{h+1}-L_h=\frac{t}{M}\mathbb E_{J\sim H_{M-1,h,t-1}}[f(J+1)-f(J)].
```

The differences of $`f`$ have positive entries to the left of every negative entry. As $`h`$ increases the distribution of $`J`$ has increasing likelihood ratio; this follows by dividing neighboring binomial coefficients, and its support moves to the right. Multiplying the positive and negative parts by this increasing likelihood ratio shows that their expectation difference can only change sign from positive to negative. The same comparison by cross multiplication applies at zero-probability endpoints. More precisely, if the difference vanishes with both signs represented, all later differences are nonpositive and all previous ones nonnegative. If neither sign is represented, $`f`$ is constant on the union of the supports of $`H_h,H_{h+1}`$: the accessible counts are the support interval for $`J`$ together with its shift by one. This last case cannot occur at a tied edge incident to an optimizer from step 1 if $`f`$ witnesses positive TV and $`P`$ is supported there. A constant would give $`f\cdot(P-Q)=0`$.

**4. A supporting payoff at the minimum.** At a minimizing interior point of an edge of the curve, TV is the maximum of linear functions of $`z`$. Its left and right slopes bracket zero. Taking a convex combination of maximizing payoffs therefore gives one with $`L_h=L_{h+1}`$. By step 3 these are globally maximizing totals for that payoff.

If the minimizing point is a vertex $`H_h`$, the left derivative gives a maximizing payoff with $`L_h-L_{h-1}\ge0`$, and the right derivative gives one with $`L_{h+1}-L_h\le0`$. Setting unused $`P_j=H_h(j)=0`$ coordinates to zero can only help these inequalities. There is a single payoff satisfying both. Otherwise the convex set of maximizing payoffs from step 2 would be covered by the two disjoint relatively open sets $`L_h<L_{h-1}`$ and $`L_{h+1}>L_h`$. They are disjoint by step 3 and each would be nonempty by the derivative conditions, contradicting connectedness. This payoff too is globally maximized at $`h`$ by the sign comparison, including a possible tied adjoining edge. The optimizers under the nontrivial assumptions are interior to $`[0,M]`$ so both derivatives are available even at the ends of the smaller search interval.

In either case, for the chosen $`f`$ and any global law $`R`$ after symmetrization,

```math
\mathrm{TV}(P,R)\ge f\cdot(P-R)\ge f\cdot(P-Q_\theta)=\mathrm{TV}(P,Q_\theta).
```

This proves optimality for all mixtures. On an adjacent segment the objective is piecewise linear with breakpoints at $`Q_\theta(j)=P_j`$. Exact finite search suffices. For checks, the [implementation](roster_extension.py) independently finds a rational dual payoff: it fixes the strict-winning cells, then clips the possible values of the at-most-two positive-mass tie payments against $`f\cdot H_a\le f\cdot Q`$ for every $`a=0,\ldots,M`$. Equality of primal error and dual value verifies each reported optimum without relying on numerical solver tolerances. An unrestricted floating-point linear program provides a second small-instance check. The argument uses monotone likelihood ratios and their standard variation-diminishing property. [Karlin](https://doi.org/10.1090/S0002-9947-1964-0168010-2).
