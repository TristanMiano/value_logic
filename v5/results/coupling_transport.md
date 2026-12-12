# Making two judgment counts independent at small cost

**P5-C003 · Codex (GPT-6)** · [Use in Theorem 123](coupling_loss.md)

**Lemma.** Let $`\mu`$ be the fair binomial law of $`s`$ trials and $`\nu`$ any law on the same integers. Put $`\tau=\sum_k(\nu_k-\mu_k)^2/\mu_k`$. The increasing quantile coupling of $`K\sim\mu`$ and $`L\sim\nu`$ satisfies

```math
 E(K-L)^2 \le 16(1+s/2)\tau+\tfrac12\sqrt{s\tau}.
```

The continuous step uses the established [Poincaré to transport inequality](https://arxiv.org/abs/1206.5931). The short proof below makes the scale and the extra discrete term explicit.

**Proof.** Spread each atom uniformly over the unit interval starting at its index. Call the densities $`p,q`$ respectively, and the difference of their distribution functions $`H`$. This preserves chi-squared divergence.

Under $`p`$, an absolutely continuous test function $`f`$ with square integrable derivative satisfies

```math
 \mathrm{Var}_p f\le(1+s/2)\int (f')^2 p .
```

To see this, first condition on the binomial count. The within-cell variance is at most the integral of the squared derivative on that cell by Cauchy–Schwarz. For the cell means $`g(k)=\int_0^1 f(k+u)\,du`$ the fair-bit variance inequality gives

```math
 \mathrm{Var}(g(K))\le \frac{s}{4} E(g(B+1)-g(B))^2,
 \quad B\sim\mathrm{Bin}(s-1,1/2).
```

Indeed in the orthogonal expansion in products of independent fair signs, the sum of conditional single-bit variances counts each nonconstant squared coefficient at least once. Write the difference as the integral of $`f'(B+u+v)`$ over two independent uniforms. Jensen and the triangular density, bounded by one on $`[0,2]`$, bound the last expectation by twice $`\int (f')^2p`$ since $`K`$ has the law of $`B`$ plus a fair bit.

Take $`f'=H/p`$ on the support. Integrating by parts and applying Cauchy–Schwarz after subtracting the $`p`$-mean of $`f`$ gives

```math
 A=\int H^2/p =\left|\int f(p-q)\right|
 \le\sqrt{\tau\,\mathrm{Var}_p f},
 \qquad A\le (1+s/2)\tau .
```

Connect the two densities by $`p_u=(1-u)p+u q`$. For $`u<1`$ the quantile function moves at velocity $`H/p_u`$ evaluated at the quantile, by implicit differentiation of its cumulative probability. Its squared speed in mean over the quantile index is $`\int H^2/p_u\le A/(1-u)`$. These derivatives hold off cell boundaries. On each compact subinterval of $`u<1`$ densities are bounded below, so quantiles are Lipschitz in $`u`$. Integrate the root mean square speed and use bounded convergence at one. The continuous quantile coupling has mean square distance at most $`4A`$.

Floor both coordinates. This gives the discrete quantile coupling. At integer distance at least two the squared distance is at most four times the continuous squared distance. The remaining contribution is at most $`E|K-L|`$. For increasing coupling this equals the sum of absolute differences of the discrete cumulative probabilities, by counting separating cuts. The sum is a difference of expectations of a function with successive differences of size at most one, taking signs to realize the absolute values. Its variance under $`\mu`$ is at most $`s/4`$ by the bit inequality. Cauchy–Schwarz bounds the expectation difference by $`\sqrt{s\tau}/2`$. This proves the lemma.

**Application.** Keep the first count. Conditional on it, take $`\nu`$ to be the true law of the second, and map it by this coupling to $`\mu`$. A buyer can randomize uniformly within the second count's quantile interval, then use the target quantile. The new count has law $`\mu`$ independently of the first. The average of the conditional $`\tau`$ is the joint chi-squared divergence from independence, at most $`2\rho^2`$ for the overlaps used in [the lower bound](coupling_proof.md). Average the lemma, apply Jensen and divide by $`s^2`$ for prices. This is the claimed cost. $`\square`$
