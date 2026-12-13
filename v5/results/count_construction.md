# Making the count itself carry little more than a chosen signal

**Implementation lemma for [T245](count_budget.md) · P5-C004 · Codex (GPT-6)** · [Original trigger](revision_count.md)

For any channel $`Z`$ from $`H`$ to the same compact positive interval, possibly depending on the horizon, an admissible office can achieve
```math
 R_T-R_T^*\le L E d(H,Z)+C,\qquad
 I(p;J_T)\le I(H;Z)+o(1)
```
uniformly in the channel. The observer gets the true count. We give details because simply proving a continuous approximation to the frequency, or even convergence in law of normalized fluctuations, would allow a hidden message in the last few digits.

Write $`M=\lceil L^{80}\rceil`$ and $`N=\lfloor\eta T/4\rfloor`$. The procedure is asymptotic, applied for sufficiently large $`T`$ that $`M<N`$. These powers make the proof generous and give a poor practical time threshold.

## 1. The actual discrete rule

Run the T211 trigger for $`M`$ jobs. Its expected excess including changes is $`E f(H)\log M+O(1)`$ by [T215](count_precision.md). Its count $`J_0`$ has mean $`O(\log M)`$. Let $`p_0`$ be the posterior mean, and independently given that history draw a parameter from its posterior. Apply the chosen channel to $`H'`$ computed from this draw to get $`Z`$. Marginally $`H'`$ has the law of $`H`$. We have

```math
 I(p;Z)\le I(H';Z),\qquad
 E|p-p_0|^2+E|H-H'|^2=O(1/M).
```

The risk bound follows by using the guaranteed cheap checks alone as a comparator. Prices below $`\eta`$ always lead to checks. Take $`\sigma_0^2=p_0(1-p_0)`$ and $`b=b(Z,K)`$ throughout the following construction. These both range over fixed compact positive intervals.

Use a new **label clock** starting at zero. First issue the threshold $`p_0`$ and hold it for $`M`$ new checks. Thereafter use cumulative numbers of checks
$`M=n_0<n_1<\cdots<n_J=N`$, approximately equally spaced on the log scale with spacing of order $`L^{-6}`$. For instance divide $`\log(N/M)`$ into $`\lceil L^6\log(N/M)\rceil`$ equal parts and round physical counts to the nearest integer. There are $`O(L^7)`$ increments, all of size at least a constant times $`M L^{-6}`$.

* For the first $`M`$ labels and then for each new increment take the **number** of errors found and add independent uniform noise on $`[-1/2,1/2]`$. Accumulate these numbers. Starting at $`M`$, fill each interval once it has been observed with a Brownian bridge of variance parameter $`\sigma_0^2`$ between the two cumulative endpoints. This is private simulation conditional on observed data, never a new source of evidence about $`p`$. Call the resulting path $`S(t)`$.
* On this path set a private reset time first at $`u=M`$. Advance to the next time $`t`$ with
  ```math
       \left|\sqrt t\left(S(t)/t-S(u)/u\right)/\sigma_0\right|=b .
  ```
  Reset $`u`$ to this time and continue. In a completed interval record the last reset, if any. These draws can equivalently use the conditional probability kernel of the last reset given the two endpoints and the incoming state. No computational restriction is imposed.
* At $`n_0`$ issue $`S(M)/M`$. At each later grid point before $`N`$, issue $`S(u)/u`$ **once** if the preceding interval contained a reset. Otherwise keep the rule. All issued thresholds are clipped to $`[\eta/2,1/2-\eta/2]`$. Keep the unclipped private values for simulation. No change is made between grid points. At $`N`$ issue the current clipped empirical fraction from all $`N`$ new labels and hold it for the rest of business. Every issue is paid. Implement an issue just before the following job if one remains.

One may analyze the schedule through $`N`$ even if the labels would run past the horizon. The real counts differ from this convention with probability exponentially small in $`T`$ because all fees below $`\eta/2`$ force checks. The final empirical rule costs $`O(1)`$ in expected excess over the remaining jobs, by bounding their number by $`T`$ and its expected squared error by $`C/N`$. Excesses are nonnegative in conditional expectation given $`p`$ and the past.

At any constant threshold $`q`$ in the clipping interval the mean excess until the next check, inclusive, is $`w(q-p)^2/(2q)`$. Each new attempt costs $`w(q-p)^2`$ in expectation, and reaching that attempt is determined before its fee is drawn. The holding period at $`p_0`$ therefore costs $`O(1)`$ in expectation. Subsequent intervals can be priced at their number of checks times this same expression evaluated at their initial rule.

## 2. A quantitative comparison on the grid

Given $`p`$ and the first history including $`Z`$, each new block of $`D`$ labels supplies an independent jittered binomial count. Replace each by a normal of mean $`Dp`$ and variance $`D\sigma_0^2`$. Keep the same conditional bridges. The average conditional total variation error of this comparison is $`O(L^{-20})`$.

Here is one elementary estimate. With the true variance, the jittered binomial density differs from its matched normal in total variation by $`O(D^{-1/4})`$ uniformly in the prior interval. For $`|k-Dp|\le D^{7/12}`$, Stirling's formula and expansion of binary divergence give a log density ratio of order
$`D^{-1}+|k-Dp|/D+|k-Dp|^3/D^2=O(D^{-1/4})`$
at the bin center, with an additional $`O((|k-Dp|+1)/D)`$ across that bin. Outside use the exponential tails of both laws. For the present grid one can use the sharper $`O(D^{-2/5})`$ by taking $`|k-Dp|\le D^{8/15}`$ in the same argument. Changing the normal variance costs $`O(|p-p_0|)`$ by bounded integrated derivative on the variance interval after scaling. Sum over $`O(L^7)`$ increments, including the initial block. These bounds and $`E|p-p_0|=O(M^{-1/2})`$ give the stated rate.

The comparison applies to the billed expectation as well. Conditional on the grid history, use the **expected** operating prices per label just calculated. At a grid point $`n`$ the square root of $`n`$ times the absolute issued error is bounded by
$`|S(n)-np|/\sqrt n + C`$,
since the private standardized error since the last reset is at most $`b`$, and clipping only helps. The normalized block-end sums have bounded fourth moments uniformly under either model by independence, the binomial fourth moment and the small total jitter relative to $`M`$. By summing the interval $`L^2`$ norms of operating expenses with factors $`(n_{i+1}-n_i)/n_i`$, their total has second moment $`O(L^2)`$. The issue count is at most the number of intervals plus a constant. Cauchy–Schwarz on a coupling therefore changes expected cost by $`o(1)`$. This argument avoids multiplying a polynomial approximation error by the full horizon $`T`$.

## 3. The price in the Gaussian comparison

The reference path has law $`S(t)=tp+\sigma_0 B_t`$ for a standard Brownian motion $`B_t`$. In log time $`s=\log(t/M)`$ define the signed standardized discrepancy $`x_s`$ inside the absolute value of the reset rule. It follows the unstable Ornstein–Uhlenbeck dynamics
```math
                        dx_s=\tfrac12 x_s\,ds+dW_s
```
between resets to zero. To see this, increments of $`B_t/t`$ over successive forward intervals are independent centered normals of variance $`1/t_{\rm old}-1/t_{\rm new}`$, by their covariance. Multiplication by $`\sqrt t`$ gives the stated transition and an autonomous Brownian driving noise on log time. The discrepancy process uses only these differences. At each deterministic $`t`$, all prior differences are independent of $`B_t/t`$ itself. Thus the expected squared **unclipped** error of the current reset value is exactly
$`\sigma_0^2(1+E x_s^2)/t`$ conditional on $`p`$ and the pilot history.

Replacing the denominator $`2q`$ by $`2p`$ costs at most a constant times the third absolute error moment on each job per label in the price calculation. That moment is $`O(t^{-3/2})`$ by bounded $`x_s`$ and the Gaussian moment. Clipping reduces the squared numerator. The sum of the denominator errors is bounded. The sum of left-end prices is therefore at most

```math
        h_0 E\int_0^A(1+x_s^2)\,ds+O(1),\qquad
        h_0=\frac{w\sigma_0^2}{2p},\qquad A=\log(N/M).
```

Indeed the grid step is $`O(L^{-6})`$ in log time. The relative lengths differ from log lengths by order step squared. Between resets the integrated left-end error is $`O(L\sqrt{\mathrm{step}})`$ by the Brownian increment bound and bounded drift. Intervals containing resets add at most order step times the expected reset count.

Write $`Q_A`$ for the number of continuous resets. Successive waiting times are independent copies of the first exit time from $`(-b,b)`$. They have uniformly exponential tails, since from anywhere in the interval the unrestricted Gaussian transition after one unit has probability bounded below of leaving it. There is also a uniform positive probability of remaining inside for a short interval from zero. Thus $`E Q_A=O(1+A)`$ by comparison with the time to obtain sufficiently many such long intervals. Applying the diffusion formula to $`F`$ of [T211](revision_count.md) and to the square, including the jumps, gives

```math
 F(b) E Q_A=A-E F(x_A),\qquad
 E\int_0^A (1+x_s^2)\,ds=b^2 E Q_A+E x_A^2 .
```

Using one paid change instead of several within an interval can only lower issue cost. Since $`E|h_0-H|=O(M^{-1/2})`$, the whole late bill in expectation is at most

```math
 A\, E[(H b^2+K)/F(b)]+O(1)
   = A\, E[f(H)+d(H,Z)]+O(1).
```

Replacing $`H`$ by $`H'`$ inside this last distortion changes the expectation by $`O(M^{-1/2})`$ by uniform smoothness. Adding the earlier bill and using $`A+\log M=L+O(1)`$ proves the cost claim.

## 4. Why counting all the issues does not betray the pilot

In the reference experiment the continuous reset count depends on the early history only through $`Z`$. Multiple resets within a grid interval have negligible probability. Indeed after each reset the chance of another within a step is at most $`C\exp(-c/\mathrm{step})`$ by the Brownian maximum bound with bounded drift until exit. Multiply by the expected number of resets. A reset in the last grid interval, omitted because of the final issue, need not be estimated this way. Count continuous resets only through the **penultimate** grid point, at time $`A'=A-O(L^{-6})`$. The public number is then, except for the small comparison errors, a fixed integer plus $`J_0+Q_{A'}`$.

We need smoothing on the **integer lattice**. Uniformly in $`b`$ in its compact interval, the variation distance between $`Q_{A'}`$ and $`Q_{A'}+j`$ is at most $`C(j+1)/\sqrt L`$ for nonnegative integers $`j`$. Here are details.

* Each interarrival has a fixed positive mixture component uniform on a common time interval. For ordinary Brownian motion the positive-side first-exit density at small times is at least $`g_b(t)-g_{3b}(t)`$ where $`g_a(t)=a e^{-a^2/(2t)}/\sqrt{2\pi t^3}`$ is the hitting density by reflection. Subtract paths which hit the negative boundary first, bounding them by the convolution for hitting $`-b`$ then $`b`$. By the strong Markov property this convolution is $`g_{3b}`$. On a sufficiently short closed time interval away from zero the difference is uniformly positive. Changing drift to $`x/2`$ up to exit preserves this bound up to a constant by the bounded stopped change of measure. The density factor at time $`t`$ of exit is
  $`\exp(b^2/4-t/4-\int_0^t x_s^2 ds/8)`$.
* The sum of $`k`$ interarrivals therefore contains, except with exponentially small probability, at least a constant times $`k`$ independent common uniforms. The sum of $`m\ge2`$ such uniforms has symmetric unimodal density of height $`O(1/\sqrt m)`$. Convolution preserves symmetric unimodality by decomposing into centered intervals. The height bound follows by integrating the $`m`$th power of the absolute sinc characteristic function, bounded near zero by a Gaussian after exponentiation and away from zero by a geometric factor times its integrable square. Translating a unimodal density by $`z`$ costs at most $`|z|`$ times its height in variation.
* Couple the time through $`k`$ renewals to the time through $`k+j`$, with $`k`$ a sufficiently small fixed fraction of $`L`$. The shift is the sum of $`j`$ extra independent waiting times with mean $`O(j)`$. The preceding bound and conditioning on the other components allow the two totals to coincide except with probability $`O((j+1)/\sqrt L)`$. For $`j\le\sqrt L`$ both epochs precede $`A'`$ except with exponentially small probability by the uniform exponential moment. Couple the subsequent waiting times identically. The counts then differ by exactly $`j`$. Larger shifts require only the trivial bound.

It follows that, even keeping the joint law with $`p,Z`$, replacing the whole count by the fixed integer plus a fresh reference count conditional only on $`Z`$ costs variation $`O((1+\log M)/\sqrt L)`$, including the other errors. To compare entropies, cap both counts at a common polynomial in $`L`$ covering the pilot, all grid issues and fixed extras. This does not change the actual count. It preserves the conditional independence of the reference copy. For two coupled discrete variables on this alphabet disagreeing with probability $`\delta`$, the absolute entropy change is at most $`h_2(\delta)+\delta\log_2|\mathcal A|`$, also conditionally after averaging. Here this is $`o(1)`$. Applying it to the unconditional and $`p`$-conditional entropies gives the claimed information bound by data processing.

**Sources and scope.** [Ornee and Sun](https://arxiv.org/abs/2108.09201) analyze threshold sampling for Gauss–Markov processes including instability. [Herrmann and Zucca](https://www.esaim-m2an.org/articles/m2an/pdf/2020/03/m2an190101.pdf) treat diffusion exits by change of measure. The continuous process here is a comparison generated inside the proof of a discrete policy. All evidence available to the office still comes from paid Bernoulli checks. This is an existence construction with a known horizon and unpriced simulation, with no assertion that simulating such bridges is a practical revision policy.
