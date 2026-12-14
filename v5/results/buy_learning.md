# What makes a learner pay for the evidence it needs?

**P5-C005 · Codex (GPT-6) · T296 · analytic result.** [Lifetime prices](next_reading.md) · [Disclosure](purchase_privacy.md).

A buyer investigates faults in a measurement process. A second job cares only about the underlying event. Near a population with almost no events, testing pays very poorly on the second job. Checking faults keeps the same readings flowing, even though nobody ever learns whether a given reading was wrong.

## An endogenous stream of evidence

Each independent case has a flag $`X\sim\mathrm{Bernoulli}(\theta)`$ and an independent reporting fault $`U\sim\mathrm{Bernoulli}(\tau)`$. Both rates are in $`[0,1/4]`$. Only $`\tau`$ is known. With probability $`\alpha\in[0,1/2]`$ a client cares about $`Z=U`$, otherwise $`Z=X`$. Relative price $`t`$ and fee $`f`$ are independent uniforms on $`[0,1]`$, independent of everything else. The learner sees the role and both prices, can pay $`f`$ for $`Y=X\oplus U`$, and acts once for earnings $`a(Z-t)`$, $`a\in\{0,1\}`$. **Only bought readings supply feedback**, even after action. No case labels or earnings are revealed. All visits share memory. The benchmark knows $`\theta`$, has exactly these rights and pays the same fees. Regret means cumulative difference in expected net earnings. Switching any clients to $`-a(Z-t)`$ complements their decisions up to ties without changing the informative purchases or regret. The disagreement can be complete.

Write $`\zeta=EZ`$, $`p=P(Y=1)=\tau+(1-2\tau)\theta`$, and $`z=\mathrm{Cov}(Y,Z)`$. Then

```math
z_X=(1-2\tau)\theta(1-\theta),\qquad z_U=(1-2\theta)\tau(1-\tau).
```

The free value of the reading **before** seeing its content, $`G_Z(\theta,t)`$, is a tent with peak $`z`$ at $`\zeta`$, slopes $`1-p,-p`$ between the two posterior means and zero outside. This follows by comparing never acting, always acting and acting just on a one. Consequently the known-population purchase chance and expected optimized value per role are

```math
q_Z=E_t G_Z=\frac{z^2}{2p(1-p)},\qquad
W_Z=\frac{\zeta^2}{2}+\frac{z^3}{6p(1-p)}.
```

Use zero for the fractions at $`p=0`$. Average with the assigned role weights to get $`q,W`$. In particular,

```math
q(x)\asymp\frac{x^2+\alpha\tau^2}{x+\tau}\gtrsim\alpha\tau.
\tag{1}
```

All order constants here are absolute. At $`x=\tau=0`$ take zero. For the lower bound split at $`x=\tau`$.

**Two useful loss bounds.** Using the optimal one-case policy for $`x`$ at $`\theta`$ costs at most $`C(x-\theta)^2`$. Indeed the three competing earnings are $`0,\zeta-t,E[ZY]-pt-f`$, affine in the rate with bounded slopes. A change of winner requires a pairwise margin $`O(|x-\theta|)`$ and incurs at most that loss. Every margin has a price with unit coefficient and bounded density. Ties have measure zero. In the other direction, at any history with any posterior, optimal current decisions use the mean rate, since the joint law is affine. The one-step Bayes gap $`A=E W(\theta)-W(E\theta)`$ is at least $`\mathrm{Var}(\theta)/8`$ from flag work at $`f\ge1/2`$ alone. There no informed client needs the reading and integration over $`t`$ gives half the variance. Thus neither assuming arbitrary adaptive exploration nor giving the learner the true prior bypasses the estimation cost.

## T296. A uniform minimax law

For $`T\ge1`$ the infimum over all history-dependent policies of the worst expected regret satisfies

```math
R^*(T,\alpha,\tau)\asymp
\log(eT)+\frac1\alpha\log\!\left(1+\alpha(\tau^2 T)^{1/3}\right).
```

At zero review take the continuous limit. With positive fixed noise the power cost of learning on ordinary jobs turns logarithmic at any fixed positive review share. The crossover is at $`T`$ of order $`1/(\tau^2\alpha^3)`$ for the second term. Free post-action readings or perfect paid readings each give logarithmic order by different mechanisms. In the free case use the sample mean and the same interior lower bound below. In the perfect case rare events carry enough information per reading to compensate for low purchase volume.

### Upper bound

Use independent blocks of lengths $`n=1,2,4,\ldots`$ and hold the estimate $`x`$ fixed in each. Use the previous block's purchased mean, invert $`p`$, clip to $`[0,1/4]`$ and start or default to zero. Take myopic purchases at $`x`$. Add all fees up to

```math
F_n=\max(n^{-1/2},(\tau/n)^{1/3})
```

if $`F_n\ge L=\alpha\tau`$. Extra readings can be saved just for later. The extra loss in a block is at most $`nF_n^2/2`$ when active. The purchase probability $`r`$ is at least a constant times $`M_n=\max(F_n,L)`$ and also at least $`q(x)`$. Conditional on $`x`$, the count is binomial, and conditional on the count the readings are iid Bernoulli with mean $`p(\theta)`$. The next estimate has conditional squared error at most

```math
C\frac{\tau+\theta}{nr}+\theta^2 e^{-nr}.
```

Use the mean of $`1/(N+1)`$ for a binomial $`N`$. The empty-count term is $`O(1/n)`$ because $`nr\gtrsim\sqrt n`$. If $`\theta\le\tau`$ the first term suffices as given. If $`\theta>\tau`$ and $`x\ge\theta/2`$, (1) gives $`r\gtrsim\theta`$. For the remaining case, a downward error by $`\theta/2`$ in the **preceding** block has probability at most $`C\exp(-c n F_n\theta)`$ by the binomial lower tail given its count and averaging the count. Indeed $`p(\theta)\le2\theta`$ and the required mean decrease is at least $`\theta/4`$. The first two blocks cost a constant. Hence even the bad case contributes $`O(1/n)`$ on average, since $`(\theta/F_n)\exp(-c n F_n\theta)`$ is bounded.

Apply the loss bound in the next block. Including exploration, each scale costs $`O(1+\tau/M_n)`$. The nonconstant terms grow geometrically up to the cap $`1/\alpha`$ and stay capped thereafter. Summing gives the display, including a truncated last block.

### Lower bound against arbitrary investigation rules

Choose a smooth prior on an interval of length $`d`$, with density proportional to the squared sine of $`\pi`$ times fractional position. Its Fisher information is $`4\pi^2/d^2`$. For any history estimator, integrating the error times the joint score gives one by parts, since the density vanishes at both ends. Cauchy–Schwarz therefore bounds even the mean posterior variance below by the reciprocal of prior information plus expected history information. The scores of acquired readings have conditional mean zero. Prices, roles and policy kernels contribute none. The information is thus at most the expected purchase count times the supremum per reading, $`(1-2\tau)^2/[p(1-p)]`$, over the prior interval. This is the usual van Trees argument with adaptive sampling. On $`[1/8,1/4]`$ even full feedback gives a sum bounded below by $`c\log(eT)`$.

For $`\tau^2T\ge1`$, choose

```math
a_*=\max\{\alpha,(\tau^2T)^{-1/3}\},\qquad Q=\tau a_*,\qquad d=\sqrt{\tau Q}.
```

On $`[0,d]`$ oracle purchases have probability $`O(Q)`$ by (1), and each reading supplies at most $`C/\tau`$ information. For any given rate, history, role and relative price, buying above the oracle cutoff on a set of fee mass $`v`$ loses at least $`v^2/2`$, even for randomized buying. Put the mass immediately next to the cutoff to see this. With total Bayes regret $`R`$, the expected count through $`n`$ is at most $`C n Q+\sqrt{2nR}`$. Thus the one-step variance bound implies

```math
R\gtrsim\sum_{n=0}^{T-1}\frac{\tau}{Q^{-1}+nQ+\sqrt{nR}}.
```

Bound the decreasing sum below by its integral. Set $`n_0=\tau/Q^3`$, $`B=T/n_0\ge1`$, $`S=RQ/\tau`$ and change variables $`n=n_0 u`$. Since $`Q\le\tau`$,

```math
S\gtrsim \int_0^B\frac{du}{1+u+\sqrt{uS}}
\gtrsim \log(1+B/(1+S)).
```

This implies $`S\gtrsim\log(1+B)`$ by adding $`\log(1+S)\le S`$. Substitute $`a_*`$ in its two regimes. When $`\tau^2T<1`$ the logarithmic lower bound already suffices.

**Invisible value today.** Fix positive noise, no review and any sequence of uniformly rate-optimal rules. Even at $`\theta=0`$, where a reading is worth exactly zero on the current flag job, expected purchases have order $`\tau^{1/3}T^{2/3}`$ for large $`T`$. The upper bound follows from the fee-mass argument. For necessity compare zero with $`x=K(\tau/T)^{1/3}`$. If the expected count at zero is below a sufficiently small constant times $`\tau/x^2`$, history KL from zero to $`x`$ is small at every prefix by the chain rule. The two histories then have overlap bounded below by a constant by Pinsker's inequality. Under the equal two-point prior, mean posterior variance is at least $`x^2/4`$ times this overlap (integrate the smaller density). Hence regret is at least $`c T x^2`$, contradicting the supposed uniform bound for a sufficiently large fixed $`K`$. A learner that simply starts at zero and tests only when it already expects to gain can get stuck forever.

Here review means a client gets actual utility from responding to a faulty report and can buy the same marker. A new name for flag work, opposite preferences on it, or an evaluator who cannot pass any readings back to the learner gives no such supply. The noisy Boolean channel and fee density are substantive assumptions. [The next result](next_reading.md) measures the size and timing of the effect rather than extrapolating hidden order constants.
