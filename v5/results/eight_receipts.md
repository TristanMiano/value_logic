# How much can two visitors learn? What if nobody kept the bills?

**T326–327 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [Four clues](partial_access.md) · [General guarantee](arrival_groups.md) · [Checks](../notebook/P5-C005/checks.md)

Keep a judge's case and private plan fixed. It sees one of four clues with probabilities $`(8,2,4,4)/18`$. Trusting its earlier opinion costs $`z=(1/2,1/2,1,0)`$. It may instead pay an independent uniform fee to verify. The observer wants to predict a separate binary fact with prior $`1/2`$ and conditional probabilities $`(5/8,1,1/4,1/4)`$. The best gain over a judge without clues is $`W=1/18`$. Require **two thirds** of that gain. Relative to perfect use of the clue the loss budget is $`1/54`$.

**T326.** One observation can hide the fact at this floor even with the fee. Two independent fee and action pairs give a common reader **at least 0.697%** of the fact's variance. No reader can guarantee **0.755%**. For comparison, access to the clue itself would give $`E[(2P(Y=1\mid X)-1)^2]=1/4`$. There can be a sharp change in what can be hidden even when the resulting predictive advantage is modest. The [general magnitude bound](arrival_groups.md) has considerable slack in this market.

**T327.** For an office that drops the fee, eight decisions give the same **threshold** as observing the whole rule, and seven do not. The precise thresholds as a fraction of the available gain follow. Greater competence than the right column forces some recovery, with no promise of the same quantity of information as the whole plan.

| What the office keeps | Least loss to hide, divided by $`W`$ | Greatest fraction of available gain still compatible with hiding |
| --- | ---: | ---: |
| One act without fee | 0 | 100% |
| Two or three acts without fees | 1/3 | 66.667% |
| Four or five without fees | 0.4385791–0.4385795 | about 56.142% |
| Six or seven without fees | 0.4925392–0.4925402 | about 50.746% |
| Eight or more without fees | 1/2 | 50% |
| One act with fee | 1/3 | 66.667% |
| Two or more with fees, or entire response rule | 1/2 | 50% |

## T326 proof · A reader and an adversary

Encode the fact as $`2Y-1`$ so its variance is one, and write $`r_i=E[2Y-1\mid i]`$. [Stored integers](../notebook/P5-C005/receipt_bounds.json) give both witnesses. [The verifier](../notebook/P5-C005/receipt_bounds.py) uses exact rationals independent of the [search](../notebook/P5-C005/receipt_fit.py).

**Reader.** Divide the price range into $`n=16`$ equal intervals. Read a signed forecast $`g`$ from a symmetric table with one axis per observation, indexed by fee cell plus $`n`$ times the check indicator, counting from zero. Divide integer entries by the stored unit. For a deterministic private plan let $`x_j`$ be its check rate in cell $`j`$. Given the plan, the distribution of an index is $`d=(1-x,x)/n`$ and the joint law is $`dd^\top`$. This includes two fees falling in the same cell. Within each cell at the specified rate it is cheapest to check at the bottom. Hence the conditional expected improvement plus multiplier $`\lambda`$ times the actual loss is at least

```math
 F_i(x)=\sum_{a,b}d_a d_b(2r_i g_{ab}-g_{ab}^2)
 +\lambda\left[\frac{z_i^2}{2}-\sum_{j=0}^{n-1}
 \left(\frac{(z_i-j/n)x_j}{n}-\frac{x_j^2}{2n^2}\right)\right].
```

The multiplier uses the same unit as the forecasts. Minimize over the box **separately at every clue**. This bound survives any mixture of plans. The verifier gives $`\sum_i p_i\min F_i-\lambda/54>0.00697300`$.

These quadratics can be indefinite. A local minimizer gave an erroneous apparent lower bound in exploratory work. The exact search takes a minimum on a face of smallest possible dimension. Its free gradient vanishes and its free Hessian is positive definite, since a null direction would permit moving to the boundary without loss. Use either endpoint or the free case per coordinate, discarding interior coordinates with impossible derivative signs and fixing strictly monotone coordinates. Solve the remaining positive definite systems by integer elimination. This covers the continuous box, including actions taken differently at different points in each cell.

**Adversary.** Use the four rows of nonnegative integer weights as distributions over thresholds $`0,1/28,\ldots,1`$, normalizing each row separately. Draw once, check below that price. The exact loss is below $`1/54`$ (slack over $`5.5\times10^{-7}`$). Within each of the 28 fee cells precise prices cannot help. For each joint output let $`a`$ be its probability and $`b`$ its unnormalized signed mean. The best possible improvement is $`\sum b^2/a`$ over positive masses, below $`0.007545`$. This is an upper bound even for someone who knows the adversary's lottery. ∎

## T327 proof · An office that throws prices away

Conditional on a plan, the unpriced actions are independent Bernoulli with parameter $`q=\int D(t)\,dt`$. Concealment through $`k`$ visits is exactly equality through degree $`k`$ of moments of $`q`$ on the two sides, each giving equal weight to its two clues. Indeed the four absolute covariance weights coincide. The cheapest such plan for any $`q`$ is a threshold and loses $`(z_i-q)^2/2`$.

Reflect $`q`$ to $`1-q`$ and interchange the last two clues. Randomly combining a plan and its reflection preserves payoffs and concealment. Put $`x=|2q-1|`$. On the first two clues the sign may be made fair. On the last two we may orient the deviation toward the correct extreme while sharing the same distribution of $`x`$. This only improves earnings and preserves the reflected side law. The remaining conditions equate the first $`\lfloor k/2\rfloor`$ moments of $`x^2`$ across sides. With distributions of mass $`1,1,2`$ on the two plus clues and combined minus clues, respectively, minimize the sum of integrals of

```math
 8x^2,\qquad 2x^2,\qquad 4(1-x)^2
```

and divide by eight to obtain loss relative to $`W`$. This reduction is reversible. With no moments the loss vanishes. With one, let $`v`$ be the common side mean of $`x^2`$. The relative cost is at least $`v/2+(1-\sqrt v)^2`$, minimized at $`v=4/9`$. Achieve it with plus radii $`0,\sqrt{8/9}`$ and minus radius $`2/3`$.

**Two and three moments.** [Rational certificates](../notebook/P5-C005/receipt_moments.py) use supports in units of $`1/1800`$.

| Moments | First plus | Second plus | Combined minus |
| --- | --- | --- | --- |
| Two | 0 | 1335 | 743, 744, 1800 |
| Three | 522 | 1165, 1800 | 687, 688, 1420 |

Solve for the three masses and moment differences (right sides $`1,1,2,0,\ldots`$) using those columns. Nonnegative weights give the upper bounds. Solving the transposed systems with point costs gives dual prices. For each clue, the worst deficit of the resulting polynomial lower bound on the unit interval is bounded by the worst grid deficit on 6,000 subintervals plus the sum of absolute second derivative coefficients divided by $`8\cdot 6000^2`$, by the linear interpolation remainder. The verifier debits that amount at each mass. The ordinary finite moment duality is just a certificate here. No assertion of attainment by the grid is required.

**Four moments.** Put $`t=x^2`$ and

```math
 Q(t)=\frac94 t^3-3t^2+\frac{25}{12}t+\frac{11}{81}
 -\frac74(t-1/9)^2(t-4/9)^2.
```

On the unit interval $`x\le Q(t)\le (a+t/a)/2`$ for each $`a=1/3,2/3`$. Indeed the numerator of $`Q(x^2)-x`$ over 26244 factors as $`(3x-1)^2(3x-2)^2`$ times $`863+1206x-90x^2-1134x^3-567x^4`$, bounded below in the last factor by the positive concave quadratic $`863+1206x-1791x^2`$. The two tangent gaps after division by $`(9t-1)^2`$ and $`(9t-4)^2`$ respectively are

```math
 \frac{10-9t}{324}+\frac7{324}(t-4/9)^2,\qquad
 \frac{27(t-7/9)^2+(t-1/9)^2}{1296}.
```

Add $`4(1+t)-8Q(t)`$ to the two plus costs and subtract it on minus. The moment constraints cancel the change. The tangent bounds give at least $`4-4/3`$ and $`4-8/3`$ on plus and the square-root bound gives at least zero on minus. Their sum divided by eight is $`1/2`$. Use plus radii $`1/3,2/3`$ and the identical combined distribution on minus to achieve it for any larger number of visits. ∎

What is special is the *number* of moments that exposes the cost of concealment in this market. More generally the [binomial mixture comparison](depth_review.md) explains why recording the action alone leaves a moment problem. Dropping the bill makes one learn about the distribution of the check rate from repetition. Keeping it tests which prices the judge thought worth paying.
