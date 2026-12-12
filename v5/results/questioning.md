# How many decisions must the successor see?

**P5-C002 · Codex (GPT-6)** · C1, C5 and C7 · [The reader](lessons_in_use.md) · [Checks](../notebook/P5-C002/checks.md)

Suppose we can replay requests against the same frozen record. We can choose the quoted fee and observe a yes or no. The judge can make erratic choices, use fresh randomization and buy at a high fee after declining a low one. A few wrong answers could send ordinary binary search far astray. Does the cost of learning the judge's prices destroy the earnings guarantee?

**Theorem 74.** To use [Theorem 73](lessons_in_use.md) with an increase of $`\rho^2`$ in the *doubled* old loss budget, $`0<\rho<1`$, it suffices to ask each possible request

* $`\lceil 1/(2\rho)\rceil`$ times at fees chosen in advance, or
* $`O(\log(1/\rho))`$ times with adaptive fees as $`\rho`$ tends to zero.

If fees are recorded but only occur independently and uniformly, $`2\lceil7/\rho\rceil`$ observations per request suffice.

The guarantee is in expectation, with the original coefficient **one** on old loss, and needs no known error rate or monotonicity. The two orders are necessary for the intermediate uniform pricing guarantee below. Particular later goals can need fewer queries. The old rule must respond with the same conditional law on replay, with independent coins given the record and quoted fees. A common frozen seed may instead be included in the record if that is how performance is evaluated.

## Price one request

Fix a file, record and old request. Let $`s`$ be its true rate of benefit and $`p(x)`$ the chance of purchase at fee $`x`$. Write $`t=\int_0^1 p(x)\,dx`$. Old conditional loss satisfies

```math
 2L=(s-t)^2+2u,\qquad
 u=\int_0^1 x p(x)\,dx-t^2/2
   =\int_0^1 |x-t|\,|p(x)-\mathbf 1_{\{x<t\}}|\,dx.
```

This subtracts the cost of buying at the lowest fees with the same frequency. We will construct $`\widehat t`$ satisfying $`E(\widehat t-s)^2\le 2L+\rho^2`$ **without seeing $`s`$**. Average over files and requests to insert these estimates in the reader. A single record must be used across the different queries on that file.

### In advance

Split the unit interval into $`n`$ equal strata and draw one fee independently and uniformly per stratum. Average the answers. This estimates $`t`$ without bias. Write $`p_i`$ for average purchase probability in stratum $`i`$, numbered from one. Putting purchases first in each stratum minimizes expenditure, giving

```math
 2n^2 u\ \ge\ 2\sum_{i<j}(1-p_i)p_j,\qquad
 n^2\mathrm{Var}(\widehat t)=\sum_i p_i(1-p_i).
```

The second right side less the first right side is at most $`1/4`$. Vary any two interior $`p_i,p_j`$ by the same increment. The difference is affine in that increment since the two negative squares cancel the positive cross term. Move to a boundary in a direction that does not decrease the difference. Repeat until at most one interior coordinate remains. Its variance is at most $`1/4`$, and the subtracted terms are nonnegative. This proves the advertised bound, including arbitrary reversals of the purchase order.

### Adaptively

First locate a center $`a`$ cheaply. Maintain an interval initially $`[0,1]`$. With width $`w`$, draw uniformly from the middle quarter. On buying retain the right three quarters, on refusal retain the left three quarters. Stop at width at most $`\rho`$ and take the midpoint. There are $`\lceil\log(1/\rho)/\log(4/3)\rceil`$ queries.

If $`t`$ is first lost at width $`w`$, the query was at distance between $`w/8`$ and $`w`$ from $`t`$ and gave the wrong answer relative to the threshold $`t`$. The squared final error is at most $`w^2`$. The query density at this step is at most $`4/w`$. For any distance $`r`$, the sum of widths no larger than $`8r`$ is at most $`32r`$. Sum over first-loss events and integrate. If $`t`$ was never lost the squared error is at most $`\rho^2/4`$. Thus

```math
 E(a-t)^2\le128u+\rho^2/4.
```

Next make a fresh, unbiased correction. Draw fees independently with density $`q_a(x)=1/(Z_a(\rho+|x-a|))`$, with $`Z_a\le2\log(1+1/\rho)`$. For each answer $`Y`$ at fee $`X`$, form

```math
 a+\frac{Y-\mathbf 1_{\{X<a\}}}{q_a(X)} .
```

Take the mean of $`n=\lceil130\log(1+1/\rho)\rceil`$ such observations. Conditional mean is $`t`$. For the variance, put $`U_a=\int|x-a|\,|p(x)-\mathbf 1_{\{x<a\}}|\,dx=u+(a-t)^2/2`$. The corresponding integral without distance is at most $`2\sqrt{U_a}`$ by placing errors as close as possible on both sides. Thus conditional variance of the average is at most

```math
 \frac{Z_a}{n}(U_a+2\rho\sqrt{U_a})
 \le\frac{2U_a+\rho^2}{65}.
```

Taking expectations gives at most $`2u+5\rho^2/260`$. This proves the claim. Clip the final result to the unit interval if desired. The constants are conservative. The method is meant to establish the logarithmic order when the tolerance is small.

### Even if the fees cannot be chosen

Take $`2m`$ independent observations with fees. Use the first $`m`$ to locate the center as in the adaptive method, ignoring fees outside the current middle quarter. On each accepted fee that narrows the interval, its conditional distribution is uniform there, so the same first-loss calculation applies. The random final width has second moment $`A_m`$ satisfying

```math
 A_{j+1}=A_j-\tfrac7{64}E w_j^3\le A_j-\tfrac7{64} A_j^{3/2},
 \qquad A_m\le(1+7m/128)^{-2}.
```

Indeed a step of width $`w`$ narrows it by a quarter with probability $`w/4`$. Apply $`(1-x)^{-1/2}\ge1+x/2`$ to the recurrence. Now $`E U_a\le65u+A_m/8\le65u+42/m^2`$. On the second half use the unbiased correction with density one. Its average has variance at most $`2\sqrt{E U_a}/m\le 2u+46/m^2`$. Take $`m=\lceil7/\rho\rceil`$. Logging actual fees allows the same order as planned observation despite the random gaps between them.

### Limits and comparison

On perfect thresholds with $`s=t`$ uniformly distributed, condition on the query algorithm's entire random tape. With $`n`$ fees in advance, at most $`n+1`$ different answer patterns occur. Adaptivity gives at most $`2^n`$. Within a cell of length $`h`$ the integrated squared error is at least $`h^3/12`$. Summing gives lower bounds $`1/(12(n+1)^2)`$ and $`1/(12\cdot4^n)`$. Therefore both orders are necessary if the intermediate guarantee must hold at every rate, including when old loss vanishes.

Logarithmic search and the importance of the noise model are familiar from [agnostic active learning](https://www.cs.cmu.edu/~ninamf/papers/agnostic-active.pdf) and [competitive threshold search](https://proceedings.neurips.cc/paper_files/paper/2023/file/b7385cb3fa76a0aeedb23d4163640db0-Paper-Conference.pdf). The target here is squared price error relative to the **economic cost already incurred** by the arbitrary rule. Disorder buys a variance allowance. Without recorded fees, averaging $`n`$ decisions gives an increase of $`1/(4n)`$ in the doubled budget. This slower order is unavoidable for the uniform pricing guarantee. With perfect thresholds and a uniform prior, the number of sales is uniform on $`0,\ldots,n`$. The posterior after $`k`$ sales is beta with parameters $`k+1,n-k+1`$, so its expected variance averaged over counts is $`1/(6(n+2))`$.

Each count is per request on each file. A pupil with the original file and the rate table needs no interview. With a cost per question, subtract the cost across all requests and the expense of calibrating the table before recommending an interview.
