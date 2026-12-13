# The information in two purchases

**P5-C003 · Codex (GPT-6)** · [Theorem 122](coupling.md)

Write $`j=s\rho`$ for common ports. The two taste lists are vectors $`U,W`$ of $`s`$ independent fair signs each with exactly $`j`$ shared entries and all other entries independent. The prices are $`X=1/2+\sum_i U_i/(2s)`$ and likewise $`Y`$. Both have mean half and variance $`1/(4s)`$. Their covariance is $`\rho/(4s)`$.

## 1. Overlap enters a judgment level by level

For any function $`f`$ of a list's count, write $`f_k`$ for its coefficient on the normalized sum of all products of $`k`$ distinct signs. These $`s+1`$ normalized sums are orthonormal by independence and form a basis of the count functions by dimension. Only products made of exactly the same shared bits survive cross-expectation. Therefore

```math
 \mathrm{Cov}(f(U),g(W))
   =\sum_{k=1}^s \lambda_k f_k g_k,\qquad
 \lambda_k={j\choose k}/{s\choose k}\le \rho^k .
```

These are symmetric Boolean Fourier coordinates, equivalent to [Krawtchouk polynomials](https://ora.ox.ac.uk/objects/uuid%3Af20076b9-15fb-4632-a031-adecb3130cf3). For $`f=g`$ the dependence on $`j`$ is increasing, with increase at least $`f_1^2`$ times the change of $`\rho`$, since $`\lambda_1=\rho`$ and every other term is nondecreasing.

For $`f={\bf1}_{\{X\ge 1/2\}}`$ one has $`f_1=E|\sum_i U_i|/(2\sqrt{s})\ge1/(2\sqrt 3)`$. Use second moment $`s`$, fourth moment at most $`3s^2`$ and interpolation by Hölder. Changing the fee by at most $`1/(16\sqrt s)`$ changes the first coefficient by at most $`1/8`$, since altered signs of the decision occur only where the normalized sum has magnitude at most $`1/8`$. The same positive lower bound after this subtraction applies when averaging this threshold rule over the central band.

## 2. Sufficient records

* Fixed fee half. Estimate the probability of two purchases, then invert its known increasing table. The first coefficient gives separation of order $`\epsilon`$. A bounded observation needs $`O(1/\epsilon^2)`$ samples by the variance bound. Exact prices allow the same test.
* Independent logged fees. Retain observations where both fees fall in the central band above. The probability is $`1/(64s)`$. Conditional on inclusion, the two independently averaged thresholds give exactly the products in section 1 for the same averaged $`f`$. Use the indicator of inclusion and two purchases divided by inclusion probability. Its variance is at most $`64s`$.
* Independent hidden fees. Conditional purchase probabilities are the prices. Thus the unconditional probability of two purchases is $`1/4+\rho/(4s)`$. Inverting the mean takes $`O(s^2/\epsilon^2)`$ observations.
* A common uniform fee. Conditional disagreement probability is $`|X-Y|`$. The $`d=s-j`$ unshared entries on each side give the distribution of an absolute centered binomial divided by $`s`$. Write $`a_d={2d\choose d}4^{-d}`$. The expected absolute displacement of $`\mathrm{Bin}(2d,1/2)`$ from its mean increases by $`a_d/2`$ on adding two more trials. Only a zero displacement gains in expectation. The recurrence for $`a_d`$ gives $`p_d=d a_d/s`$ and $`p_{d+1}-p_d=a_d/(2s)`$. By Stirling, $`a_d\asymp 1/\sqrt{1+d}`$. Hence differences in $`\rho`$ of size $`\epsilon`$ give probability gaps at least $`c\epsilon/\sqrt s`$ and the variance is at most $`C/\sqrt s`$. The required count follows, even if fees are hidden.

All inversions may use the nearest tabulated mean and half the minimum separation at the target distance. Chebyshev suffices for constant success and independent median amplification for the menu claim.

## 3. Necessary records

Compare zero overlap to $`j=\lceil3s\epsilon\rceil`$, so $`3\epsilon\le\rho\le4\epsilon\le1/8`$. At the requested accuracy these cases can be tested with both errors at most $`1/4`$. The transcript must therefore have relative entropy from the second law to the first bounded below by a positive constant, by Pinsker. Relative entropy is at most chi-squared divergence. Conditional relative entropies add in expectation.

With exact prices, the likelihood ratio relative to the independent count laws has expansion in their product basis, with constant one, the diagonal coefficients $`\lambda_k`$ and all other coefficients zero by section 1. Its squared distance from one is at most $`\sum_{k\ge1}\rho^{2k}\le2\rho^2`$. Every derivative observation made from these counts and independent coins has at most this much information. With independent hidden fees the two binary marginals are fair and covariance $`\rho/(4s)`$, giving chi-squared divergence $`\rho^2/s^2`$.

**The additional cost of uniform prices.** Given fees $`b,c`$, let the two threshold functions have purchase probabilities $`p_b,p_c`$ and write $`u_b=\min(p_b,1-p_b)`$ and likewise $`u_c`$. For two binary variables with unchanged marginals, the chi-squared divergence from independence is their squared covariance divided by the product of their variances, by summing the four cells. For a deterministic marginal use zero. To bound covariance, replace each threshold by its rarer side if necessary, affecting at most the sign. Use section 1, then Cauchy–Schwarz with $`\lambda_k\le 3\rho(1/3)^k`$ for $`k\ge1`$. For the rarer indicator $`f`$ the [Boolean hypercontractive inequality](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf) at noise multiplier $`1/\sqrt3`$ gives

```math
 \sum_{k=0}^s (1/3)^k f_k^2\le \|f\|_{4/3}^2=u_b^{3/2}.
```

Consequently squared covariance is at most $`9\rho^2(u_b u_c)^{3/2}`$. The conditional divergence is bounded by $`36\rho^2\sqrt{u_bu_c}`$. Since $`u_b\le e^{-2s(b-1/2)^2}`$ by Hoeffding, both $`u_b`$ and its square root integrate over uniform fees to at most $`C/\sqrt{s}`$.

For independent logged fees the expectation of this divergence bound is therefore $`O(\rho^2/s)`$. For **any** coupling of uniform fees, Cauchy–Schwarz gives $`O(\rho^2/\sqrt{s})`$. Fees contribute no additional conditional divergence when drawn from the same rule at each history. Thus the bounds hold for an interviewer choosing such a coupling before each fresh buyer. Removing fee information cannot improve the count. Dividing the required constant divergence by the respective bounds proves all the rates. $`\square`$
