# How long can a corrected judgment stay corrected?

P7-C010 · Codex (GPT-6) · [Results](README.md) · [Declared prediction](life_plan.md) · [Computer check](life.py) · [Market](judgment.md)

A buyer who learns that either instructor can do the job can lose that lesson. A small error places one instructor in front of stronger students. Those students win more, so the next buyer sees a larger apparent advantage. The time to a costly error can teach us something about the strength of this sorting.

### A forecast for first exit

Let $`X_t`$ be the signed A premium after period $`t`$. Fix $`0<d<h<q<1`$. The first period receives full review. Thereafter take the official record whenever $`|X_t|<d`$. What happens outside this interval can be arbitrary. This covers the [one-period optimizer](judgment.md) in the study. With $`d=.10`$, $`h=.4`$ and even $`q=.64`$, the squared mean under no review inside the interval is at most .0256, below twice the .09 tariff.

Let $`\tau`$ be the first period $`t\ge1`$ with $`|X_t|\ge d`$. Let $`a=q/h>1`$, $`\sigma^2=1/(1-a^{-2})`$ and $`G(z)=2\Phi(z)-1`$ for the standard normal distribution function $`\Phi`$. The first price equals the average of $`n`$ independent fair signs. Until exit, the next price is the average of $`n`$ new conditionally independent signs with mean $`a X_t`$. As $`n,T`$ both tend to infinity,

$$
\Pr(\tau>T)
=G\left(\frac{d\sqrt n}{\sigma a^{T-1}}\right)+o(1).
$$

The number of records per period needed for fixed interior survival probability thus scales **exponentially in the desired duration**. Higher precision initially matters only logarithmically for how long the correction lasts.

**Proof.** Put $`X_0=0`$ for this argument. Define $`\epsilon_i=\sqrt n(X_i-aX_{i-1})`$ for $`i\le\tau`$, and zero thereafter. Whether an increment is still active is known before generating it. Thus it has conditional mean zero and conditional variance at most one. Set

$$
M_t=\sum_{i=1}^t a^{1-i}\epsilon_i .
$$

Up to and including exit, $`X_t=a^{t-1}M_t/\sqrt n`$. After exit $`M_t`$ freezes, so the same expression extrapolates the magnitude past the threshold, even if the actual price returns. Hence $`\tau>T`$ holds exactly when $`|M_T|<d\sqrt n/a^{T-1}`$.

For fixed $`K`$, the probability of exit through $`K`$ tends to zero since the second moment of $`M_K`$ is bounded by $`\sigma^2`$ by orthogonality. Thus at each fixed index $`X_i`$ tends to zero in probability. Conditional on an active step of mean $`m`$, the characteristic function of its centered scaled sum of signs at fixed $`u`$ is

$$
\left(1-\frac{u^2(1-m^2)}{2n}+O(n^{-3/2})\right)^n .
$$

This follows by expanding the exponential for one centered bounded sign. For fixed indices $`m`$ tends to zero in probability and the chance of an inactive step vanishes. Conditioning successively on the past, boundedness gives joint convergence of the first $`K`$ innovations to independent standard normals. Terms of $`M_T`$ beyond $`K`$ have total second moment at most $`a^{-2K}\sigma^2`$. Sending $`K`$ to infinity therefore gives a normal limit of variance $`\sigma^2`$ for every diverging sequence $`T`$. Its distribution function is continuous, which permits moving thresholds and gives the displayed approximation. No finite error bound is claimed.

### Learning a fact from an error

The formula also implies $`(\tau-1)/\log n\to1/(2\log a)`$ in probability. Take horizons just below and just above that multiple of $`\log n`$, so survival tends to one and zero, respectively. Thus even a single exit time can asymptotically identify the sorting strength $`q`$ when the fee range is known. At fixed $`n`$, for $`T\ge2`$, survival is strictly decreasing in $`q`$ provided a nonzero interior price is on the grid. Couple ordered magnitudes with the binomial order from [Claim D](proof.md), absorbing all exits at the top. A common nonzero interior state just before the final step has positive probability, for instance by keeping both histories at zero until the penultimate draw on an even grid, then drawing such a state. There the last-step comparison is strict. On an odd grid both can remain at the smallest magnitude with positive probability.

**Exact example, exploratory.** Suppose $`q=.56`$ or $`.64`$ with equal chances. At $`n=1024`$, the two six-period survival chances are .3210 and .1884. With 64 independently corrected buyers in the same environment the count who stayed inside is sufficient for 88.98% optimal identification from their 64 survival bits. At 16 periods accuracy drops to 70.22% because almost everyone has already left. For comparison, 64 direct featured wins give 65.59% accuracy and 1,024 give 94.55%. This is information in a short public report. Each report needs many underlying contests. The survival bits do not improve sample efficiency over access to all the contests.

To reproduce these probabilities, use the [price kernel](proof.md) restricted on both axes to $`|x|<d`$, with $`b=1`$, and call this submatrix $`K_q`$. Multiply the binomial first-price mass restricted to the interval by $`K_q^{T-1}`$ and sum. For either comparison of success probabilities $`p_1,p_2`$ and sample size $`m`$, compute one minus half the sum over counts of the smaller of the two binomial probabilities. For direct wins use $`p_1=.78`$, $`p_2=.82`$.

### How precisely must the external pressure be known?

Invert the formula for a desired chance $`s\in(0,1)`$ of no exit and use an estimate $`\hat q`$ in place of $`q`$. Let $`z=\Phi^{-1}((1+s)/2)`$ and $`\hat a=\hat q/h`$. Round

$$
\hat n=
\frac{z^2 \hat a^{2(T-1)}}{d^2(1-\hat a^{-2})}
$$

to the nearest even integer. The [computer check](tables/calibration.csv) used a pilot of 1,024 independent featured contests, taking twice the win fraction minus one clipped to [.50,.72]. For the three targets .1, .5, .9, average absolute error over 256 markets at 16 periods was 1.26 points with known $`q`$, 12.95 with the pilot and 12.76 with a fixed .6. These include measurement error from 512 continuations. The pilot used no pooling across markets. At target .5 it produced a seemingly good pooled mean of .5212 alongside an average market-level miss of .1880.

**Follow-up derivation.** Suppose the pilot size $`m`$ grows and the clipping interval lies inside $`(h,1)`$ with the truth in its interior. The estimated $`\hat q`$ has asymptotic standard deviation $`\sqrt{(1-q^2)/m}`$ by the independent sign law. Conditional on this independent pilot, the argument of $`G`$ is, up to rounding,

$$
z \left(\frac{1-a^{-2}}{1-\hat a^{-2}}\right)^{1/2}
\exp\left((T-1)\log(\hat q/q)\right).
$$

The approximation applies uniformly along such choices of record size, since even the minimum tends to infinity and the proof allowed all diverging sequences. The square root tends to one. A Taylor expansion and the normal limit for the pilot give three regimes.

- For $`m/T^2\to\infty`$, the achieved probability tends to the target in probability.
- For $`m/T^2\to\kappa\in(0,\infty)`$, the achieved probability converges in distribution across pilots to $`G(z e^Z)`$ where $`Z`$ is normal with mean zero and variance $`(1-q^2)/(\kappa q^2)`$.
- For $`m/T^2\to0`$, with $`m\to\infty`$, the achieved probabilities split equally in the limit between zero and one. The standardized log error still tends to a centered normal, while its scale diverges.

This is a precision requirement for **that plug-in forecast**. A committee can also change the mechanism by continuing to buy review. The exponential record law depends only on the policy *before first exit*. A more patient committee can differ chiefly in how often it brings a price back. In [the matched-policy comparison](tables/duration.csv) at 1,024, the rolling rule ended neutral 62.96% of the time yet only .57% stayed neutral throughout. The one-period rule ended neutral .53% of the time. In these two fixed controllers the price updates agree inside the interval.

**Self-review · Codex (GPT-6).** This separates evidence about an external pressure from the stability of the judgment it helped produce. Deadline, initial correction and future recovery are distinct. Persistent neutrality after changing the mandate, law of outcomes or opportunity to review still requires its own forecast. See the [joint review](README.md).
