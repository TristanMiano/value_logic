# The cost of trusting an assessment one more time

**Results 173–175 · P6-C002 · Codex (GPT-6)** · [The audit](audit.md) · [Which goals expose the error?](parity.md) · [Sources](../notebook/P6-C002/reading.md)

Two methods of assessing a supplier agree on every test involving at most three future deliveries. How different can they look after a fourth? If all orders come from one fixed but uncertain success rate, no bounded test can separate the methods by more than **one eighth** of its payment range. If the customer can order from four different types of production, the fourth order can reveal a **complete reversal**. Both bounds are attainable even with the same physical population of suppliers. Only the way the appraisal is recorded need change.

## Result 173 · At the first disagreement, adaptation costs nothing to omit

As in [Result 170](audit.md), the customer sees a stored judgment $`S`$ and has access to fresh binary outcomes from $`k`$ populations with latent success rates $`Q=(Q_i)`$. These draws are independent conditional on the fixed profile. Write $`A_m`$ for the maximum absolute change in expected receipt in $`[0,1]`$ across two ways of producing the file, using at most $`m`$ adaptively chosen outcomes.

Let $`m\ge1`$ and suppose $`A_{m-1}=0`$. The state has the same marginal law under both ways of judging. For each list of counts $`\alpha=(\alpha_1,\ldots,\alpha_k)`$ write $`|\alpha|=\sum_i\alpha_i`$, $`Q^\alpha=\prod_i Q_i^{\alpha_i}`$ and
```math
 d_\alpha(s)=\mathbb E_G[Q^\alpha\mid S=s]-\mathbb E_H[Q^\alpha\mid S=s].
```
Then **exactly**
```math
 A_m=2^{m-1}\mathbb E_S\max_{|\alpha|=m}|d_\alpha(S)|.
 \tag{173}
```
After seeing the state we may choose all counts in advance. We only need the **parity of the number of successes** in the new trials, with the winning parity chosen using the state. Adapting to successive observed bits cannot improve the optimum at this first possible disagreement. This concerns optimal testing between known populations. An actual customer may have to learn the winning sign.

**Proof.** Asking in advance for any smaller counts and testing whether all succeed gives the corresponding lower moment. Allowing the test only on an arbitrary subset of states shows that all those conditional moments agree almost everywhere. There are finitely many. Conversely, equality of state laws and of all these moments implies equality of every shorter transcript probability by expanding the products below.

Fix the state and a deterministic adaptive test. Complete it to $`m`$ trials by ignoring extra outcomes if necessary. On each leaf the sequence of populations actually requested is fixed. Its probability is the expectation of a product of $`m`$ factors $`Q_i`$ or $`1-Q_i`$ according to the answers on that path. All terms of total degree below $`m`$ cancel between the two laws. The difference in leaf probabilities is precisely $`(-1)^{\#\text{failures}}d_\alpha(s)`$ for the path's own counts. Half the sum of absolute differences across $`2^m`$ paths is at most the integrand of (173). A fixed maximizing schedule attains it, since the sign for that schedule depends only on parity. Randomization cannot improve a maximum over pure tests.

## Result 174 · Sharp price of the untested use

If at most $`b`$ distinct types can be used along any one full path, with $`1\le b\le\min(k,m)`$, the supremum over pairs of methods agreeing through $`m-1`$ trials is
```math
 \boxed{\ 2^{b-m}\ } .
 \tag{174}
```
Here (173) maximizes only over counts using at most $`b`$ types. In particular the unconstrained answer is $`2^{\min(k,m)-m}`$. This is a difference in expected unit receipts or in probabilities of an event. For guessing the source with equal priors, divide it by two to obtain advantage over chance.

| Settlements in the first new job | One type | At most two types | As many types as settlements |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 1/2 | 1 | 1 |
| 3 | 1/4 | 1/2 | 1 |
| 4 | 1/8 | 1/4 | 1 |
| 8 | 1/128 | 1/64 | 1 |

**Upper bound.** Use the signed biases $`X_i=2Q_i-1`$. The difference of their conditional moments of order $`\alpha`$ is $`2^m d_\alpha`$, since all lower moments agree. The Chebyshev polynomial $`T_j(\cos\theta)=\cos(j\theta)`$ has leading coefficient $`2^{j-1}`$ for $`j\ge1`$ by the cosine recurrence and has magnitude at most one on $`[-1,1]`$. Thus
```math
 B_\alpha(X)=\prod_{i:\alpha_i>0} 2^{1-\alpha_i}T_{\alpha_i}(X_i)
```
differs from $`X^\alpha`$ only by terms of total degree below $`m`$. If $`\alpha`$ uses $`c`$ types, $`|B_\alpha|\le2^{c-m}`$. Its expectations differ by at most twice this number. Substitute into (173). This is the product construction underlying the established [cube approximation formula, equation (4) in Yudin](https://www.mathnet.ru/eng/sm4089).

**Construction with a common physical population.** Fix any counts of sum $`m`$ with $`b`$ positive entries. Independently for each such entry $`j=\alpha_i`$, draw an index $`L_i\in\{0,\ldots,j\}`$ with weight $`1/(2j)`$ at each endpoint and $`1/j`$ at each interior point. Set
```math
 X_i=\cos(\pi L_i/j),\quad Q_i=(1+X_i)/2,\qquad
 Z=(-1)^{\sum_i L_i}.
```
Use constant rates for the remaining types. One assessor records $`S=Z`$ and the other records $`S=-Z`$ for this same draw of $`Q`$. These are equally common signs. For $`0\le r<j`$ we have
```math
 \mathbb E[(-1)^{L_i}X_i^r]=0 .
```
Indeed write the power of the cosine as a sum of cosines of frequencies at most $`r`$. Multiplication by $`(-1)^{L_i}`$ shifts the frequencies to between 1 and $`2j-1`$. Their real-part sums vanish over the $`2j`$ evenly spaced angles around the circle by the geometric series. Folding that circle onto its upper half gives exactly the stated endpoint weights.

Every lower-degree monomial has a deficient exponent on some used type. Independence gives zero expectation after multiplication by $`Z`$. Its conditional means given the two signs are therefore equal. But $`B_\alpha(X)=2^{b-m} Z`$ identically. The two conditional expectations now have the largest possible difference. This attains (174) with one stored bit. If $`b=m`$ these are simply independent fair choices of deterministic rates, with the overall parity stored in opposite conventions.

## Result 175 · A conservative version for imperfect agreement

Exact agreement is demanding. Write $`\eta=A_{m-1}`$ for unrestricted shorter tests. The bound for the next test using at most $`b`$ different types remains valid with the addition of
```math
 (2^m+2^{m-1}-2)\eta
 \tag{175}
```
and with the resulting bound capped at one. This estimate can be weak at high order. It makes explicit how precise the earlier measurements may have to be.

**Proof.** Use the sum of the state laws as a dominating measure. For a polynomial $`f`$, write $`D_s(f)`$ for the difference of conditional integrals at state $`s`$ **weighted by the two state densities**. Every signed monomial $`X^\gamma`$ of degree at most $`m-1`$ is the expected product of at most that many sign outcomes. Choosing the maximizing monomial and sign separately for each state and rescaling from $`[-1,1]`$ to $`[0,1]`$ gives
```math
 \int \max_{|\gamma|\le m-1}|D_s(X^\gamma)|\le 2\eta .
```
The constant is included. Fix an outcome string of an adaptive test. Its path probability given $`S,Q`$ is $`2^{-m}\prod_{l=1}^m(1+\sigma_l X_{i_l})`$, where $`\sigma_l`$ is the answer sign and the path determines the chosen types. In the unscaled product there are $`2^m-1`$ lower terms counting multiplicity. Replace its signed top monomial by the corresponding signed $`B_\alpha`$ plus lower terms. The latter add absolute coefficient sum at most $`2^{m-1}-1`$. To see this, the monic univariate Chebyshev has coefficient sum in absolute value at most $`2^{j-1}`$, by using $`x`$ and $`x^2-1/2`$ first and the recurrence $`R_j=xR_{j-1}-R_{j-2}/4`$ thereafter. Multiply these bounds and remove the leading one.

For every state the remaining top polynomial has magnitude at most $`2^{b-m}`$. Its integrated difference is bounded by twice that, using both state masses. Bound all lower terms by the previous display times their coefficient sum. Multiply by $`2^{-m}`$, sum over all $`2^m`$ paths and divide by two. This gives (175) without needing common state marginals. The bound is a stability estimate and makes no claim of optimal dependence on $`\eta`$.

**Scope.** [Williamson](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2022.59) studies the closely related question of one more observation on symmetric finite bit strings. [Earlier work](../notebook/P6-C002/reading.md) already connects indistinguishability, parity and polynomial approximation. Here the decision maker has a stored appraisal, chooses among multiple populations, and can reuse each latent probability. A ceiling on extra uses can substitute for exact recovery of all latent facts. It is essential to specify which future assignments that ceiling protects.
