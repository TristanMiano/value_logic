# Can the seller discover task structure from business alone?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3 and C7. [Chosen fees and private stakes](seller.md) · [When the inquiry is funded](seller_contract.md)

A seller who has permission to post a different price for each task pair need never see the tasks performed. One bit tells the seller whether to raise or lower the current quote. With accurate customers this suffices to learn transfer from a stream of purchases without any deliberate loss of business to probes. All the eventual sale fractions can be the same. The history that matters includes the different prices needed to achieve them.

## How an inaccurate buyer affects the seller's learning

Use [Theorem 52](seller.md) on one permitted price class $`C`$, with independent draws of jobs from a fixed distribution within that class and fresh private stakes. Only the class, posted price and sale bit are available for updating. Put

```math
z=p^\alpha,\quad \gamma=H_C^{-\alpha},\quad
z_*=(cH_C)^\alpha,\quad I=[(ca)^\alpha,(cb)^\alpha].
```

On this interval the probability of sale to optimal buyers is $`1-\gamma z`$. Given any initial $`z_1\in I`$, on the $`t`$th occasion post $`z_t^{1/\alpha}`$, observe sale $`B_t\in\{0,1\}`$ and use

```math
z_{t+1}=\mathrm{proj}_I
\left(z_t+\frac{2 b^\alpha}{t+2}(B_t-q)\right).
```

This is a scalar instance of stochastic approximation. The only benchmark the update needs to aim at is the common fraction $`q=\alpha/(1+\alpha)`$.

**Theorem 53.** If customers incur expected one-step decision regret $`\epsilon_t`$ at the actual quotes, then

```math
E[(z_{n+1}-z_*)^2]\le
C_0\left(\frac1n+\frac1{n^2}\sum_{t=1}^n(t+1)\epsilon_t\right).
```

The same order bounds squared error of the recovered $`H_C`$. The seller's cumulative shortfall through $`n`$ quotes, scoring those prices against **accurate** demand, is at most

```math
C_1\left(\log(en)+\sum_{t=1}^n\epsilon_t\right).
```

Scoring the actual receipts against the same benchmark introduces a further difference in absolute expectation at most $`C_2\sum_t\sqrt{\epsilon_t}`$. Therefore even buyers with vanishing *average* regret force the seller's estimate to converge in mean square under this rule. On singleton job classes it learns the separate review values. On a permanent coarse class it learns just the inverse power mean. An estimate does not become a complete record of the underlying jobs by exposure to more members of a coarse class.

*Proof.* Conditional on past and price, write the actual mean sale probability as $`1-\gamma z_t+\delta_t`$. For one buyer, the probability of a mistake is at most the probability of lying within margin $`u`$ of indifference plus conditional regret divided by $`u`$. All correct cutoffs lie in a fixed interior interval and the slope of the margin in stakes is at least $`a`$. Thus the first term is $`O(u)`$ for small $`u`$. Optimizing, averaging and using Jensen gives $`E\delta_t^2\le C\epsilon_t`$. This argument permits arbitrary current mistakes, including errors depending on previous sales, subject to that regret budget and the stated fresh draws.

Write $`D_t=E[(z_t-z_*)^2]`$. Use nonexpansiveness of projection, $`|B_t-q|\le1`$ and $`2x\delta\le\gamma x^2+\delta^2/\gamma`$. Since $`\gamma\ge b^{-\alpha}`$,

```math
D_{t+1}\le\frac{t}{t+2} D_t+
\frac{C\epsilon_t}{t+2}+\frac{C'}{(t+2)^2}.
```

Multiply by $`(t+1)(t+2)`$ and sum. The price transformation and its inverse are Lipschitz here. Revenue loss on accurate demand is comparable to squared error by curvature. Sum the resulting bounds, using $`\sum_{n\ge t}n^{-2}=O(1/t)`$. The conditional receipt perturbation is $`p_t\delta_t`$, giving the last comparison.

This is consistent even when mistakes become rare slowly. For example constant individual miscalibration can instead give a constant error. If an office always uses value $`V'`$ in place of $`V`$ on one job type, the seller sees exactly the demand curve for $`V'`$ and converges to its price. For interior values and prices in $`[ca,cb]`$, that client's regret is of order $`(V'-V)^2`$. An independently settled improvement can distinguish the cases. There is no permission here to infer accurate workers from accurate learning of **inaccurate customers**.

## Could a direct learner post extreme prices and do better?

For $`a<b`$, already on one repeatedly encountered job with a fixed unknown $`V\in[a,b]`$, accurate buyers and **only** price and sale feedback, minimax cumulative revenue shortfall is of order $`\log(en)`$. At that order of regret the worst final squared error for $`V`$ is at least order $`1/n`$. This allows any adaptive selection of nonnegative prices, including those near $`V`$ where a sale can be impossible in just one of two worlds. Constants can depend on the bounds and the stake law. This statement concerns learning a willingness to pay. If every other task already reveals the answer, a new job can of course be easier.

*Proof of the lower bound.* Choose a fixed nondegenerate subinterval of possible values. Write $`R_n(V)`$ for cumulative expected regret. Compare neighboring values $`V,V+d`$ within the interval. Use squared Hellinger distance, the sum of squared differences of square roots of probabilities. On prices up to $`p_0=(cb+a)/2`$ the one-step squared distance between sale laws is at most $`C d^2`$. The square root of refusal is $`(p/V)^{\alpha/2}`$, uniformly Lipschitz in $`V`$, and sale probability stays away from zero. At larger prices the two probabilities remain uniformly Lipschitz in $`V`$ including at the endpoint since they come from the positive part of $`1-(p/V)^\alpha`$ up to $`p=b`$ and vanish above. Thus the squared distance is at most $`C d`$. Every such high quote sacrifices at least a fixed positive amount by the gap from the unique maximizing price and compactness.

For adaptive histories the squared distance through time $`t`$ is at most

```math
C t d^2+C'd[R_t(V)+R_t(V+d)].
```

Indeed the increment of squared Hellinger distance equals the integral of the next squared distance weighted by the geometric mean of the history densities. This follows by expanding the affinity of the extended records. Use the arithmetic mean to dominate that weight. The pricing rule conditional on common history is identical, and the expected number of high quotes is bounded by regret divided by the fixed sacrifice.

Suppose the uniform worst-case revenue loss through $`n`$ is at most a fixed constant times $`\log(en)`$. For every $`\sqrt n\le t\le n`$ take $`d=c_0/\sqrt t`$ with sufficiently small constant. The preceding bound keeps total variation below one half for large $`n`$, since total variation is bounded by Hellinger distance. At $`t=n`$ testing the pair proves the final error claim. At all earlier such times the next price, divided by $`c`$ and clipped to $`[a,b]`$, is itself an estimate. Its squared error is bounded above by a constant times that job's expected revenue loss as in Theorem 52. Thus the sum of the two worlds' expected losses at the next step is at least $`c'/t`$. Integrate over $`V`$ in a fixed inner interval, bounding both integrals by the integral over the original interval. Summation gives the logarithmic lower bound. For this last conclusion one may assume worst-case regret at most $`\log(en)`$ since otherwise it already holds.

**Comparison.** [Broder and Rusmevichientong, §4](https://faculty.marshall.usc.edu/Paat-Rusmevichientong/psfiles/dynamic-pricing.pdf) establish logarithmic orders for well-separated demand with informative prices and sale probabilities bounded away from the endpoints. This applies in spirit directly on the regular interior interval. The extra check above rules out an improvement in order from leaving it for a moving support boundary. The main purpose is to locate a concrete path from **second-order commercial decisions to independently checkable facts**, including what an error at the earlier level costs. A direct pricing algorithm receives exactly these opportunities and can implement the update itself.

## A finite learning check

[Program](../notebook/P5-C001/seller.py), PCG64 seed 42423. Two jobs have actual review values .375 and .625. With uniform stakes, use initial price .25 and bounds .34 and .66 for the values. Each of 4,096 independent simulations runs the scalar update separately for each job, on common draws across three arms. Customers use the correct values throughout, use .40 and .60 throughout, or use .40 and .60 until an effective correction after 256 encounters of each type. The correction is imposed to test recovery.

| Visits per type | Root mean squared value error, accurate | Persistent error | Corrected | Mean cumulative revenue shortfall, accurate | Persistent error | Corrected |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | .06754 | .07993 | .07993 | .337 | .408 | .408 |
| 256 | .03459 | .04767 | .04767 | .544 | .752 | .752 |
| 1,024 | .01830 | .03232 | .01841 | .763 | 1.300 | 1.013 |
| 4,096 | .00989 | .02686 | .00988 | 1.026 | 2.615 | 1.276 |

Errors use twice the next price as estimated value. Revenue shortfall is per type on average, scored against **correct** demand even when customers make mistakes. Monte Carlo standard errors of the last three revenue entries are .0045, .0112 and .0056. The correction restores accuracy much sooner than it erases the cost of having been wrong.

A first numerical check expected more than tenfold inflation of squared error from the persistent mistake by visit 4,096. The actual factor was **7.38**. A diagnostic added after seeing this accounts for the size. At perceived value $`v`$ the unprojected error in estimated value contracts by $`1-2b/[v(t+2)]`$ and near the fixed point has innovation variance approximately $`4b^2/(t+2)^2`$. Matching an error variance of the form $`C/t`$ gives $`C=4b^2/(4b/v-1)`$. Adding the persistent squared bias .000625 to this sampling approximation predicts a factor 7.17. This is a scale check, not a promised finite-time expansion.
