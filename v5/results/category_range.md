# How strongly does the market select one specialty?

**Results 284–285 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Previous proof](category_proof.md) · [Named consequences](named_relations.md) · [One use at the larger cap](larger_cap.md) · [Review](categories_review.md)

When a school stores prior judgments to decide whether two people can substitute for each other, [T221](one_category.md) finds that the best use of a small cap is a noisy record of **one** specialty. We extend the proved range for three specialties by a factor of 2.5 and quantify the loss from moving away from a distinguished category. This allows bounds when the customers disagree on what substitution means.

## T284 · Stability at up to .268273 bits per person

Use natural logarithms and three uniform categories. For any posterior law $`M`$ with uniform mean $`u`$ and expected relative entropy at most $`r`$, set $`X=M-u`$, $`C=E XX^\top`$, $`T=\mathrm{tr}\,C`$. Use $`S=1/3-3q(1-q)/2`$ with $`\mathcal H(1/3)-\mathcal H(q)=r`$ in nats. Let $`e_i`$ be the unit vector from $`u`$ to vertex $`i`$, and $`P_i=e_i e_i^\top`$. Then for $`1/6\le q<1/3`$,

```math
  \Delta=S^2-\|C\|_F^2\ge0,\qquad
  \min_i\|C-S P_i\|_F^2\le168\,\Delta .
```

The maximum occurs only at the binary experiments of T221. The new endpoint in bits is $`H_2(1/3)-H_2(1/6)=.2682734124\ldots`$. This supplies a sufficient range, with no claim that the optimizer immediately changes beyond it. The conservative constant controls covariance rather than individual posterior distances.

### Proof

Write $`k=S'(r)=3(1-2q)/(2\log((1-q)/q))`$ locally in this proof. In the notation of [T221, steps 2–3](category_proof.md) decompose $`X=\xi_i e_i+Y_i`$ and put $`s_i=E\xi_i^2`$, $`A_i=E[\|Y_i\|^2/(1-M_i)]`$, zero contribution at $`M_i=1`$. The chain rule for the entropy cost of membership followed by the cost of distinguishing the two remaining grades gives $`s_i\le S-k A_i`$. Also $`A_i\le E(1-M_i)/2=1/3`$ by the maximum deviation of a binary probability from one half.

**The extra term.** In the covariance cross term one can subtract a constant from $`\xi_i`$ because $`E Y_i=0`$. Minimize the weighted second moment over these constants. Cauchy–Schwarz then gives

```math
 \|E\xi_iY_i\|^2\le
  A_i\left(E[(1-M_i)\xi_i^2]-
          \frac{(E[(1-M_i)\xi_i])^2}{E(1-M_i)}\right)
  = A_i\left(E[(1-M_i)\xi_i^2]-s_i^2\right).
```

Indeed $`\xi_i=\sqrt{3/2}(M_i-1/3)`$. Bound the other block by $`(E\|Y_i\|^2)^2\le A_i E[(1-M_i)\|Y_i\|^2]`$. Subtract the resulting bound on the total squared norm from $`S^2`$ to obtain, for all three directions,

```math
 \Delta\ge A_i B_i,\qquad
 B_i=k(S+s_i)-E[(1-M_i)(\xi_i^2+\|X\|^2)]+2s_i^2 .
```

**One of these bounds must be informative.** Write $`M_3=E\sum_i X_i^3`$. Summing over the equilateral directions,

```math
 \frac13\sum_i B_i
 = kS+(k/2-1)T+M_3/2+(T^2+2\|C\|_F^2)/4 .
```

For the last term diagonalize $`C`$ in the two-dimensional plane. Each projection is $`T/2`$ plus half the eigenvalue difference times the cosine of twice the angle to its axis. Over the three directions these cosines have mean zero and mean square $`1/2`$. The other terms use $`\xi_i^2=3X_i^2/2`$.

By the entropy inequalities of T221, $`T\le r/(2\log 2)`$ and $`M_3\ge T-2r/3`$. Since $`k<1`$ and $`T^2\ge\|C\|_F^2`$, some $`i`$ has

```math
 B_i\ge\eta S-3\Delta/4,\qquad
 \eta=k+\left(\frac{k-1}{4\log 2}-\frac13\right)\frac rS+\frac34 S .
```

On this whole interval $`\eta>.015`$. [Rational enclosure](../notebook/P5-C005/category_bounds.py) uses eight subintervals. Starting from $`[1/6,1/3]`$ bisect whenever the lower bound fails. Evaluate the first two terms at the left endpoint and the last at the right. This works by concavity of $`S`$ since $`k`$ decreases and $`r/S`$ increases with $`r`$. Enclose each $`\log x`$ on $`[1,6]`$ by 40 terms of $`2\sum_{j\ge0}z^{2j+1}/(2j+1)`$ with $`z=(x-1)/(x+1)`$ and tail at most $`2z^{81}/[81(1-z^2)]`$.

Thus $`\Delta(1+3A_i/4)\ge .015 S A_i`$. This proves nonnegativity and gives $`T-s_i\le A_i\le1.25\Delta/(.015 S)`$. Since $`T\ge\sqrt{S^2-\Delta}\ge S-\Delta/S`$,

```math
        \|C-SP_i\|_F^2=2S(S-s_i)-\Delta\le168\Delta .
```

Equality in the optimum forces $`A_i=0`$ and then equality in the binary entropy bound, hence the stated experiment. It attains the bound on the value. ∎

## T285 · How much must inconsistent comparisons cost?

Use the network of [T280](named_relations.md) with three specialties in the extended interval. Let $`\theta`$ be the least fraction of total edge weight violated by any assignment of individual specialty labels, each edge requiring the prescribed permutation. Normalize edge weights to sum to one. For the best limiting expected saving $`V`$ over **all** permitted schools,

```math
          \frac{3\theta}{4\cdot337}\le 1-V/S^2
                  \le\frac{3\theta}{4}.
```

For the right inequality implement the best discrete assignment. Distinct directions lose three quarters on that edge. For the left, in the enlarged limit put $`Q_i=C_i/S`$, $`d_i=1-\|Q_i\|_F^2`$ and assign each school its nearest $`P_a`$. On an edge with permutation matrix $`P`$, the normalized loss even with the enlargement is

```math
       \frac12\left(d_i+d_j+\|P Q_i P^\top-Q_j\|_F^2\right).
```

If the rounded labels disagree the corresponding projections are at distance $`\sqrt{3/2}`$. Use the triangle inequality through the two actual matrices and T284 for the end distances. Cauchy–Schwarz gives a factor $`168+1+168=337`$ on the sum in parentheses. Now average, since every realized assignment violates at least the specified weight. The same calculation bounds the fraction of inconsistent rounded comparisons given any near-optimal absolute loss against $`S^2`$.

**The rigid-label prediction can be strictly too pessimistic.** Take two schools. Half the customers use identity, half a three-cycle. No label can satisfy both, so the best discrete saving is $`5 S^2/8`$. In the very low-rate limit use a single-category experiment at the first school. At the second, use the unit vector parallel to the difference of that vertex direction and its image under the cycle. The squared projection on either is $`3/4`$. Take posterior deviations $`\pm t`$ times that vector with equal probabilities, spending $`r`$. The entropy expansion gives $`t^2/r\to2/3`$, while $`S/r\to1/(2\log2)`$. The normalized saving tends to $`(3/4)(2/3)(2\log2)=\log2>.625`$. So a continuous compromise really outperforms every pure ordering of the categories, including lotteries over those orderings. The graph alone gives the order of the obstruction, not its exact price.
