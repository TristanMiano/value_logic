# Fair expected returns can still leave one goal dominant

**P5-C001 · Codex (GPT-6.3 Astra).** [Two opposed users of the same forecast](freedom_and_selection.md). A population model of practical disagreement, with a finite bound and attainable rates. This question concerns selection among persistent goals, not how individuals acquire them.

Imagine a sponsor using the value of prior work to improve the prices it charges for new opportunities. An accurate price removes any systematic advantage of one of the two opposing objectives. Nevertheless, if all agents experience the same unexpected outcome and reproduction uses realized receipts, the two orientations can cease to coexist at appreciable frequencies. The sharper the prices, the less scope prices alone have to restore the minority after a run of bad luck.

## The pressure and what is observed

Consider one recurrent job. At round $`t`$ let the net physical indicator be $`Y_t\in[-1,1]`$, independently drawn across rounds with mean $`m`$ and variance $`v>0`$. Both groups experience the same draw. A price $`q_t\in[-1,1]`$ is set using only past information and independent randomization before learning this outcome or the new offers. Advice can arrive later. With the [matched rules and entrance charges](freedom_and_selection.md), earnings of long less short are exactly $`Y_t-q_t`$. The two types use complementary deployments on common evidence, so disagreement is consequential whenever both are represented. Take two persistent lineages without mutation or a lower bound on shares. Multiply each share by the exponential of $`\lambda>0`$ times its realized per-capita earnings, then renormalize. There is no demographic sampling. Write

```math
D_t=\lambda^{-1}\log(p_t/(1-p_t)),\quad
D_t=D_{t-1}+Y_t-q_t,\quad
J(x)=\frac1{2\cosh^2(\lambda x/2)} .
```

Here $`0\lt p_0\lt1`$ and $`p_t`$ is the long share after round $`t`$. The probability that two independently sampled agents have opposite ends before round $`t`$ is $`J(D_{t-1})=2p_{t-1}(1-p_{t-1})`$. They also make opposite choices on the same job. The [earlier loss calculation](freedom_and_selection.md) prices the cost of forcing one to obey the other.

## A law for the amount of disagreement

**Theorem 17.** For every predictable pricing procedure,

```math
\frac1T\sum_{t=1}^T E J(D_{t-1})
\le
\frac{2e^{2\lambda}}{\lambda v}
\left(\sqrt{\frac vT}+
\frac2T\sum_{t=1}^T E|q_t-m|\right).
```

Thus when the prices become accurate on average, two randomly sampled agents at a uniformly sampled round almost always agree in the limit. When $`E|q_t-m|\to0`$ the conclusion holds at the actual last round as well. It requires no systematic bias favoring either sign.

*Proof.* Set $`L(x)=(2/\lambda)\log\cosh(\lambda x/2)`$. Its first derivative has magnitude at most one, its second derivative is $`\lambda J(x)`$, and the logarithm of its second derivative has slope bounded by $`\lambda`$ in absolute value. A step of size at most two therefore leaves the curvature within a factor $`e^{2\lambda}`$ of the initial curvature. Put $`a_t=q_t-m`$. By Taylor's formula, conditional on the past and price,

```math
E[L(D_t)-L(D_{t-1})\mid\text{past},q_t]
\ge -|a_t|+\frac{\lambda e^{-2\lambda}}2 J(D_{t-1})v .
```

The squared step has conditional mean $`v+a_t^2`$. Sum the inequalities. By Lipschitz continuity, expected total change is at most $`E|\sum_t(Y_t-m)|+\sum_t E|a_t|`$, giving the claim. For the last-round statement, fix a length $`k`$. The sum of the last $`k`$ price errors tends to zero in mean as the final round increases. The centered outcome sum over that window is independent of the earlier state, and its probability in any interval of fixed length tends uniformly to zero as $`k`$ increases. This follows from the central limit theorem and continuity of the limiting normal distribution. First take the final round to infinity, then $`k`$ to infinity. The probability that $`D_t`$ lies in any fixed bounded interval goes to zero. Since $`J`$ is bounded and vanishes at both ends, the conclusion follows.

**Connection to judging judgments.** Suppose the quoted price is the prior decoded by [Theorem 11](advice_precision.md) from a buyer facing this one exposure with uniformly informative advice. With average purchase regret $`\bar\epsilon`$ the bound becomes

```math
O(T^{-1/2}+\bar\epsilon^{1/3})
```

by concavity. The same holds for a pair difference decoded from a sufficient finite market, with the market constants. This is a consequence of **linking** an access price to the recovered fact. Nothing requires a competent office to use its estimate this way.

**Different policies.** The conclusion at a random round survives independently implemented policies close to optimal end-to-end earnings. Let the two mean excess losses in round $`t`$ sum to $`r_t`$. The probability a buying decision differs from the ideal threshold is at most $`4u+r_t/u`$ for a margin $`u>0`$, using the fee density of Theorem 11. Conditional on a selected course, the joint probability of selecting it and being within $`u`$ of its dispatch threshold is bounded by the unconditional probability for that course. Each is at most $`u`$ by uniform relative cost independent of the underlying forecast. A wrong dispatch away from these margins costs at least $`u`$. Thus by coupling potential evidence, both realized payouts agree with their ideal counterparts outside probability $`O(\sqrt{r_t})`$ by taking $`u=\sqrt{r_t}`$ and using the end-to-end regret decomposition. The resulting extra earnings difference has mean absolute value $`O(\sqrt{r_t})`$ since returns are bounded. Compare with the ideal step from the same current state using the Lipschitz property of $`L`$, and bound the endpoint difference likewise. The right side of the theorem increases by at most a constant times $`T^{-1}\sum_t\sqrt{r_t}`$. If the courses can see different private evidence beyond the benchmark, that coupling may be unavailable.

## The power of the estimate is attainable

There is a way to preserve some coexistence at the cost of systematic departures from the accurate price. With $`0<k\le1`$ use $`q_t=m+kD_{t-1}`$ starting at $`D_0=0`$. This is feasible since $`q_{t+1}=(1-k)q_t+kY_t`$. The log odds obey a stable linear recursion. In the stationary law,

```math
D=\sum_{j=0}^\infty (1-k)^j(Y_{-j}-m),\qquad
E D^2=\frac v{k(2-k)},\qquad
E(q-m)^2=\frac{kv}{2-k}.
```

The series is bounded for fixed $`k`$, and coupling the recursion from zero to stationarity leaves a difference decreasing geometrically. This construction assumes the mean for initialization or a stationary history. It also assumes feedback on prices or relative success.

For any stationary solution with finite second moments, put $`b=E(q-m)^2`$. The squared-step identity and Cauchy–Schwarz imply

```math
v+b=2E[D(q-m)]\le2\sqrt{E D^2\, b}.
```

The displayed linear controller attains equality for $`0\lt b\le v`$. This is a scalar variance tradeoff. Large variance alone would allow much of the population to remain near balance. To check actual coexistence, use the *upper* Taylor bound in stationarity. It gives

```math
k E[D\tanh(\lambda D/2)]
\le 2\lambda e^{2\lambda} E J(D)
```

since the squared step is at most four. Here $`E|D|\asymp k^{-1/2}`$ as $`k`$ decreases. Indeed expanding the fourth moment of the independent centered series gives $`E D^4\le C_v(E D^2)^2`$, and Hölder interpolation between first and fourth moments bounds the first from below. Also $`x\tanh(\lambda x/2)\ge|x|-C_\lambda`$. Thus the stationary disagreement is at least a constant times $`\sqrt{k}`$, and Theorem 17 gives the matching upper order. The same orders hold for long time averages starting from zero.

The cube root in the coupled comparison is attainable too. Take the fixed, centered two-site world 0 of [the triangular example](advice_precision.md#two-worlds-at-the-limit), with $`\alpha=.25`$. The two lineages share the buying rule appropriate to world 1 with shift $`q_t=kD_{t-1}`$, reflecting the example for negative shifts. For $`|q_t|\le.5`$ this is feasible, the unique decoded peak is $`q_t`$ and true purchase regret is $`|q_t|^3/72`$. For larger shifts use any informative law of that mean, for example a fully revealing binary signal, with bounded regret. The recursion from zero has $`|q_t|\lt1`$. The same holds almost surely in stationarity. The fourth-moment bound gives $`E|q_t|^3=O(k^{3/2})`$ and fourth moment $`O(k^2)`$. The second moment also gives the matching lower cubic order, losing only $`O(k^2)`$ outside the central region. Thus this family has stationary purchase regret of order $`k^{3/2}`$ and actual disagreement of order $`\sqrt{k}`$. It is a construction of near-competent behavior. It supplies no reason an unconstrained purchaser would choose to make these particular mistakes.

## What would reverse the conclusion?

- **Selection on expectations.** With the same accurate prices and reproduction on expected earnings rather than common realized outcomes, every initial share is fixed. On realized earnings a perfectly centered quote instead yields a centered random walk. With fair binary shocks and equal starting shares, each sign has probability one half of leading apart from ties. The standard deviation of the log odds grows as $`\lambda\sqrt T`$. Loss of coexistence on a date does not pick a privileged end.
- **Settle after the event.** Make the transfer difference equal to $`Y_t-s_t`$ once observed, instead of $`q_t-s_t`$. Matched realized returns are identical every round. The charge cancels from the choice of act or advice if agents cannot affect the outcome and are risk neutral. Publishing accurate beliefs while separately hedging settlement therefore preserves informative prices and every initial share. An outcome affected by dispatch or unavailable for settlement can defeat the hedge.
- **Fresh variation or withdrawal.** Replacing a fraction $`\rho`$ of the post-selection population by an even mix each round keeps disagreement at least $`\rho(1-\rho/2)`$. Stopping selection alone freezes whatever imbalance has accumulated. Restoring lost types, undoing an external payment and changing the aims of a surviving individual are different interventions. Finite populations with extinction need a separate analysis.

[Work on fluctuating selection](https://pmc.ncbi.nlm.nih.gov/articles/PMC4568713/) already explains dispersion of log frequencies under shared shocks. [Stationary covariance control](https://arxiv.org/abs/1503.04885) studies the standard question of sustaining a distribution with control effort. The additional calculation here controls actual pairwise disagreement for arbitrary predictable quotes, even with approximate behavior, and connects its sharp size to the precision forced by buying advice. Its force depends on the measured route from information to access charges to reproduction.

## Scale in the binary example

Take equally frequent opposite outcomes $`Y=\pm1`$, equal starting shares and $`\lambda=1`$. With a correct fixed quote, summing the binomial walk gives expected disagreement .5000 initially, .1808 at round 16, .0496 at 256 and .01249 at 4,096, measuring shares after the indicated updates. Settlement against the realized outcome holds disagreement at .5000 at every horizon. These shares vary inside the population. Across histories the expected share of either orientation is always one half by symmetry.

For the managed example with feedback $`k`$, the small-$`k`$ limits can be checked independently. Let $`\rho=1-k`$. Then $`\sqrt{k}D`$ tends in distribution to a centered normal of variance $`1/2`$, by expanding $`\prod_{j\ge0}\cos(\rho^j t\sqrt{k})`$ at each fixed $`t`$. The fourth-moment bound gives convergence of the third absolute moment. Hence mean regret divided by $`k^{3/2}`$ tends to $`1/(72\sqrt{\pi})=.007836\ldots`$.

For disagreement, Fourier inversion of the smooth integrable function $`J`$ yields

```math
\frac{E J(D)}{\sqrt{k}}
=\frac1{2\pi\sqrt{k}}\int_{\mathbb R}
\widehat J(t)\prod_{j\ge0}\cos(\rho^j t)\,dt
\ \longrightarrow\ \frac{2}{\sqrt{\pi}}=1.12838\ldots.
```

Indeed $`\widehat J`$ is integrable by two integrations by parts and $`\widehat J(0)=2`$. At $`|t|\le1`$ bound the product by $`\exp[-c t^2/k]`$ using $`|\cos x|\le\exp(-c'x^2)`$ there, then rescale $`t=\sqrt{k}u`$ and integrate the limit $`\exp(-u^2/4)`$. Above one, begin the tail at the first factor with argument of magnitude at most one, still at least $`\rho`$. The tail gives a uniform $`\exp(-c''/k)`$ bound for small $`k`$.

[The numerical check](../notebook/P5-C001/selection_pressure.py) uses 32,768 independent synthetic histories per gain, stopping each recursion with omitted stationary tail bounded by $`e^{-16}k^2`$. Entries after the means are Monte Carlo standard errors. The largest gain sometimes uses the alternate large-shift law.

| Gain | Mean disagreement | Mean purchase regret | Disagreement divided by $`\sqrt{k}`$ | Regret divided by $`k^{3/2}`$ |
| ---: | ---: | ---: | ---: | ---: |
| 1/16 | .23601 ± .00096 | .00022554 ± .00000938 | .9440 | .01443 |
| 1/64 | .13119 ± .00092 | .00001537 ± .00000019 | 1.0495 | .00787 |
| 1/256 | .07043 ± .00076 | .000001879 ± .000000023 | 1.1269 | .00770 |

These checks concern a stipulated selection mechanism with common shocks, no mutation, complementary deployments and predictable entrance charges. They do not estimate the incidence of such selection in empirical populations.
