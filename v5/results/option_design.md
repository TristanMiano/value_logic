# What fraction of present benefit would buy a complete lesson?

**P5-C003 · Codex (GPT-6)** · [Example](choosing.md) · [Selection](opportunities.md) · [Spectrum](option_proof.md)

The service now judges the quality of its own customer mix twice. It must guarantee mean benefit $`g`$ or better on every shipment. It also wants **the worst measured change of judgments** between different shipment laws to be as large as possible. This is protection against unforeseen uses, one particular value of further inquiry. For a specific task a different design can do better.

## Theorem 135 · Exact frontier

Write $`z`$ for a signed change of total mass zero on the $`M=\binom nk`$ crates. Define

```math
 \Lambda(\mu)=\min_{\sum z_S=0,\ \|z\|_2=1}
 E_\mu\left[\left(\sum_S z_S a_r(S)\right)^2\right],
```

where the square is **inside** the expectation. With the notation and eigenvalues of [the calculation](option_proof.md), the best achievable value is

```math
 \max_{\substack{w_t\ge0,\ \sum w_t=1\\
                  \sum w_t f_t\ge g}}
 \min\left\{\sum_{t=0}^n w_t\lambda_1(t),\
             \sum_{t=0}^n w_t\lambda_k(t)\right\}.
```

Operationally, use share $`w_t`$ of customers with $`t`$ favorites and draw their favorites uniformly. This small linear program optimizes over **all** mixes of arbitrary graded tastes, including correlated likes.

**Proof.** Replace a customer with the distribution of binary tastes from cutting at a uniform threshold. This preserves each crate's expected benefit. It weakly increases the squared judgment signal on every contrast by Jensen. Now average over all permutations of goods. Every relabeled population satisfies the same two lower bounds. Their average does too. The resulting design is a mixture over sizes. Its squared responses are diagonal on the same subspaces for every size, with every intermediate order at least as sensitive as order $`k`$. This gives both the upper bound and construction.

### A particularly simple price

For $`n=2k`$ and $`k\ge3`$, set $`f_*=\max_t f_t`$. Let $`\eta=f_*-g\ge0`$ be permitted loss of current benefit. Then

```math
 \Lambda_{\rm best}=\frac{1}{M}
 \min\left\{1,\frac{\eta}{f_*-f_k}\right\},
 \qquad f_k=\frac12-\frac1M.
```

Only the balanced tastes with exactly $`k`$ favorites have any signal at the highest order. For them all eigenvalues of orders 2 through $`k`$ equal $`1/M`$ and $`M\lambda_1=(D/k-1)^2\ge1`$, since $`D=\binom{2k-2}{k-1}\ge2k`$ by induction from three. The peak in present benefit is at strictly fewer favorites. No mix can afford more balanced tastes than the displayed fraction. Assigning precisely that fraction and using a maximizing size for all other customers attains the bound.

At six goods and three slots a loss of $`1/600`$ buys a 10% share of customers with three favorites, with $`\Lambda=.005`$. For a shipment system known only through the reports, upper bound the adviser’s fee regret as in [Theorem 133](choosing.md) by $`\epsilon`$. Project the reports in mean square onto the closed convex set of feasible judgment vectors. Projection cannot increase distance from truth. Then

```math
 \|\hat p-p\|_2\le \sqrt{2\epsilon/\Lambda},\qquad
 {\rm TV}(\hat p,p)\le\sqrt{M\epsilon/(2\Lambda)}.
```

Thus $`\epsilon=10^{-6}`$ suffices for total variation below .045 in the example. This answers **every** new single expected payoff in $`[0,1]`$ to that accuracy. An adviser restricted to pricing the introduced customers only can still give a usable factual record to a different buyer. The mean-square metric is substantive here. Along a minimizing direction one can perturb the uniform shipment law a small equal distance either way. Reporting the midpoint makes the same file compatible with both laws at fee regret exactly one half $`\Lambda`$ times squared perturbation distance. The local Euclidean radius cannot be reduced.

Point identification can be cheap and precision expensive. As the catalog grows, even the best worst-direction squared sensitivity is at most $`1/M`$ here. Supplying the shipment log directly would remove this conversion problem if that were an available right. The result prices the reuse of judgments when it is those records that are available. It assumes accurate monetary scales, known preferences, a common delivery law and access to the schedule of judgments. The earlier [price and interview studies](fares.md) show why that last distinction matters.
