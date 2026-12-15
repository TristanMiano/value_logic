# A purchase that should be worthless

**Results 208–209 · P6-C002 · Codex (GPT-6)** · [When tests suffice](opposite.md) · [Fees and probes](fixed_offer.md)

A customer who always buys a second opinion may be using the wrong convention for reading the first one. Design a deal in which **there is nothing to learn if the first opinion is understood correctly**. If the buyer mistakes one name for another, the second opinion becomes worth paying for by the buyer's own reckoning.

Assume the uniform market of [Result 205](opposite.md). The gates we test can attain the full cube, as every nonconstant Boolean payment can. Each has an overlap. We require exact prices on primitives and pairs of primitives, including for AND. The task is to check actual use of an already combined state, without reading or comparing its coordinates.

## Result 208 · One extra decision per calibration job

Choose $`s`$ distinct levels $`x_1<\cdots<x_s`$ in the unit interval. A test vector $`a`$ assigns every label one of these levels, with each level used. Feed the returned state for $`a`$ back into the **same network**, combining it by AND with a fresh partner with profile $`b`$. Offer the customer a common safe amount $`t`$. Require that the inspection price for correct matching be zero. Under the exact assumptions, the buyer will price the new job as if the first input were some permutation $`a'`$ of $`a`$. Its bid is exactly
```math
 C_{a'b}(t)=\frac1k\min\left(
 \sum_i(a'_i b_i-t)_+,\ \sum_i(t-a'_i b_i)_+
 \right).
 \tag{209}
```
The products are coordinatewise. The partner is conditionally independent given the report. We can make the price **strictly positive for every different assignment** $`a'\ne a`$, even though we do not know which one it will be. Hence a single decision at half the smallest such price tests whether $`R(a)=a`$. Together with [Result 206](opposite.md) this gives two extra decisions for arbitrary $`k`$ with full levels, or the count (208) if restricted. The procedure uses one independent copy of each prescribed job, with a deterministic decision rule. It tests agreement rather than reading the whole unknown permutation.

## Result 209 · Optimal price margin of a test

Fix the positive multiplicities of the $`s`$ levels. Optimize the least of the prices in (209) for $`a'\ne a`$ over the levels, partner vector and safe offer, requiring zero price for $`a`$. Write $`L`$ for the maximum. For two levels write $`M`$ for the smaller multiplicity. Then
```math
 kL=
 \begin{cases}
 (k-M)/(k-M+1),&s=2,\\
 (s-2)^{s-2}/(s-1)^{s-1},&3\le s\le k .
 \end{cases}
 \tag{210}
```
This optimizes one profile examination against *every* reassignment. It does not optimize arbitrary multi-job diagnostic schemes.

**Two levels.** Use zero and one. Give the partner rate one on the original zero set and zero elsewhere. The correctly combined event is impossible. A reassignment moving $`j`$ high entries into the low set gives exactly $`j`$ products equal to one. Use $`t=1/(k-M+1)`$. The smaller of $`j(1-t)`$ and $`(k-j)t`$ for $`1\le j\le M`$ has minimum $`(k-M)/(k-M+1)`$.

**Three or more levels.** Let $`r=(s-1)/(s-2)`$, $`t=r^{-(s-1)}`$ and $`g=t(r-1)`$. Use
```math
 x_1=0,\qquad x_j=t r^{j-1}\quad (2\le j\le s).
```
Set $`b_i=1`$ on level one and $`b_i=t/x_j`$ on level $`j\ge2`$. Originally every product is zero or exactly $`t`$. A different assignment must move a higher value into some lower slot. At that slot the product exceeds the offer by at least $`g`$. A zero remains somewhere, giving shortfall at least $`t\ge g`$. Thus $`kL\ge g`$.

**Matching upper bounds.** For any candidate design let $`g`$ now denote $`k`$ times its worst price, assumed positive. So $`0<t<1`$. To have zero price at the correct assignment, all products must lie weakly on one side of $`t`$.

- If all are at most $`t`$, swap just one pair of entries from neighboring levels $`x_j<x_{j+1}`$. Only the originally lower slot can have a positive excess. Its partner rate is at most one and, when $`x_j>0`$, at most $`t/x_j`$. We need $`x_{j+1}\ge t+g`$ and $`x_{j+1}\ge(1+g/t)x_j`$. For $`s\ge3`$ this gives $`1\ge t(1+g/t)^{s-1}`$, hence $`g\le z^{s-2}(1-z)`$ with $`z=t^{1/(s-1)}`$. Maximizing gives the second line of (210). For $`s=2`$, a single exchange gives $`g\le1-t`$. Every originally lower slot must exceed $`t`$ if it receives a high value. Make $`M`$ exchanges simultaneously. At most $`k-M`$ shortfalls remain, so $`g\le(k-M)t`$. Their best common bound is the first line.
- If all products are at least $`t`$, the same neighboring exchange can create a shortfall only on the originally higher slot. That slot's partner rate is at least $`t/x_{j+1}`$, so $`g\le t(1-x_j/x_{j+1})`$. The product of the $`s-1`$ ratios $`x_j/x_{j+1}`$ is $`x_1/x_s\ge t`$. Thus $`g\le t(1-t^{1/(s-1)})=z^{s-1}(1-z)`$. This bound never improves the first design, including for $`s=2`$ where it is at most $`1/4`$.

**The tradeoff.** With eight equal reports, two eight-level tests suffice and each has minimum wrong price $`(6^6/7^7)/8`$, about .708 cents per dollar. With five binary profiles the minimum is at least 10 cents per dollar on every nontrivial test. At the halfway fee, a final bid disturbance strictly below half the relevant price margin cannot change the conclusion. The gain in resolution can matter more than the savings in calls.

**Scope.** This tolerance is for the final observation given (207). Approximate price learning throughout the computation need not produce a permutation at all. [An example](selector.md) has arbitrarily accurate short prices and a large error on a returned constant. With disjoint memories even finitely many successful challenges can be followed by a failure outside the challenged set. The two decisions are a sufficient and minimal number of *additional tested profiles* under the stated exact reduction and no further smoothness. A richer single task might itself query multiple profiles.

**Independent finite checks.** [naming_check.py](../notebook/P6-C002/naming_check.py) enumerates all monotone size-preserving subset maps for two, three and four labels, respectively 4, 66 and 7,128. Only the identity has enough fixed indicators to separate every ordered pair. The attaining designs gave exactly (210) by rational enumeration of 120 ordered multiplicities and 52,482 wrong assignments through seven labels. In 105,000 additional continuous designs with zero correct price, a transposition already witnessed the corresponding upper bound. Those random tests put all repeated entries at the largest level, so in the binary case the minority always has size one. The proof handles arbitrary multiplicities.
