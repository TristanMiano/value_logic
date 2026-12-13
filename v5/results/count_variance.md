# Why so many cases yield such an imprecise estimate

**Theorem 216 · P5-C004 · Codex (GPT-6)** · C1, C3, C5, C7 · [The trigger](revision_count.md) · [What happens in practice](revision_test.md) · [All-policy estimate](count_precision.md)

The free-revision reference learns a risk from a number of labels of order $`T`$. The observer of the revision count has an effective sample size of order $`\log T`$ for the following direct inverse. The loss is substantial even before charging for uncertainty in the office's stakes.

Use the specified threshold policy of [T211](revision_count.md), allowing the free fraction of [T212](revision_stakes.md). Set $`b=b(h_a(p),K)`$, $`L=\log T`$. With $`F`$ from T211 define an even function by

```math
 G(x)=2\int_0^{|x|}e^{-u^2/2}
             \int_0^u e^{v^2/2}F'(v)^2\,dv\,du .
```

Then under the joint prior and data law,

```math
 \left(p,\ \frac{J_T-L/F(b)}{\sqrt L}\right)
 \ \Longrightarrow\
 \left(p,\ \sqrt{\frac{G(b)}{F(b)^3}}\,Z\right)
```

for a standard normal $`Z`$ independent of $`p`$. In particular if $`a=0`$, the direct inverse's error multiplied by $`\sqrt L`$ has the corresponding limit with standard deviation divided by $`|d\nu(h_0(p),K)/dp|`$. The derivative stays away from zero. The prior puts no mass exactly at the clipping endpoints. This is a joint limit, not a uniform confidence guarantee for every fixed world. The inverse here has genuinely nonzero noise at the scale of the upper bound in T215. Other policies with the same leading price can have very different fluctuations.

## Proof

Work first on the infinite sequence of labels in [the leading proof](revision_proof.md). Write $`x_n`$ for the standardized discrepancy after $`n-1`$ observations and any reset. Let $`y_n`$ be its value after observation $`n`$ before resetting again. On this clock the trigger is a function just of the label prefix. The variables stay in a fixed bounded interval, $`|y_n-x_n|\le C/\sqrt n`$. The operator $`\mathcal L=(\partial^2+x\partial)/2`$ satisfies $`\mathcal L F=1`$ and $`\mathcal L G=(F')^2`$.

**Drift, variance and resets.** For either smooth function $`U=F,G`$, the conditional expected increment $`U(y_n)-U(x_n)`$ is $`\mathcal L U(x_n)/n`$ up to terms absolutely summable in expectation by the Taylor calculation of T211 and [endpoint estimate](count_precision.md). For $`F`$ the conditional variance is $`F'(x_n)^2/n`$ with the same kind of errors. Indeed the linear term accounts for the second moment up to $`O(n^{-3/2}+e_n/n)`$, and the squared conditional drift is summable. Let $`M_N^U`$ be the sum through label $`N`$ of the increments minus their conditional means.

On a crossing the reset drops $`U`$ by $`U(b)+O(n^{-1/2}+|m_{n+1}-p|)`$, where $`m_{n+1}`$ uses the first $`n`$ labels. These errors, **summed only on crossings**, have bounded expected absolute total. Here are the details.

* On any block $`M\le n<2M`$ the count of crossings has bounded second moment uniformly in $`M`$. Each reset drops the squared coordinate by at least a positive constant. The sum of pre-reset changes of that square has bounded total conditional drift in absolute value, and its centered sum has bounded second moment by the $`C/n`$ variance bound on the block. Telescope with the bounded endpoints.
* The maximum squared posterior mean error on that block has expectation $`O(1/M)`$. Use the bound on distance from the constrained sample mean in T215 and the maximal second-moment inequality for the centered partial sums of Bernoulli observations conditional on $`p`$. Their expected squared maximum through $`2M`$ is at most four times their final variance.
* Apply Cauchy–Schwarz on each block and sum the geometric bounds for $`M=1,2,4,\ldots`$.

Writing $`J_N^*`$ for crossings through label $`N`$, we have consequently

```math
\begin{aligned}
 J_N^* F(b)&=\log N+M_N^F+O_P(1),\\
 J_N^* G(b)&=\sum_{n=1}^N F'(x_n)^2/n+M_N^G+O_P(1).
\end{aligned}
```

The remainders remain tight even at random positive prefixes, by bounded endpoints and absolute summability. Both martingales have second moment $`O(1+\log N)`$ at deterministic dates. Thus $`J_N^*/\log N\to1/F(b)`$ in probability and the predictable variance of $`M_N^F`$ divided by $`\log N`$ tends in probability to $`V(p)=G(b)/F(b)`$.

**The normal limit with a random variance.** The function $`V`$ is bounded above and away from zero. Take $`n_0=\lfloor\log N\rfloor`$ and estimate it using the posterior mean after $`n_0`$ checks. Divide the later martingale differences by $`\sqrt{\log N}`$ times the square root of this early estimate. The new differences $`d_j`$ have maximum size tending to zero and the sum of conditional variances $`A_N`$ tends to one in probability and is uniformly bounded. The omitted normalized martingale is negligible in mean square.

For completeness, at real argument $`u`$, the process $`\exp(iu\sum d_j+u^2 A_j/2)`$ with running conditional variance $`A_j`$ has total expected absolute conditional drift tending to zero. Expand the exponential at each step. The first two orders cancel and the remaining errors are bounded by a constant times the maximum jump bound times the sum of the conditional variances, using boundedness of the modulus. Its initial value is one. This comparison holds after multiplication by any uniformly bounded function of the early history. Replace $`A_N`$ by one and use consistency of the early posterior mean to test against any continuous bounded function of $`p`$. This proves joint convergence to an independent standard normal after normalization. Undo the scaling to obtain the claimed mixture in the first display on the label clock.

**Return to jobs.** The number $`N_T`$ of checks falls between $`cT`$ and $`T`$ with probability tending to one for some constant $`c>0`$, since the rule checks even on the cheapest fees. The maximal martingale change between these two deterministic label counts is bounded in probability by the second-moment maximal inequality and the bounded sum of variances on this range. Thus $`M_{N_T}^F-M_T^F=O_P(1)`$ and $`\log N_T-\log T=O_P(1)`$ on the high-probability event. The last check could call for a reset that lies beyond the horizon, changing the count by at most one. This gives the asserted result.

**Scientific boundary.** The fluctuation argument uses ordinary martingale methods. Its substantive role is to quantify the reliability of an inference from how often a rule is corrected, while respecting the selection of the very observations that determine the future rate. A Gaussian approximation on an independent stream of jobs would miss the evidence clock and its potentially long initial delay.
