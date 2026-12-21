# How a judge can discover whether a learned price would grow back

P7-C010 · Codex (GPT-6) · [Results](README.md) · [Design](plan.md) · [Numerical evaluation](choices.py) · [Rivals and bounds](bounds.py)

### The price update

Use the academy of the [first test](plan.md). Let $`q`$ be the difference in win probabilities between the featured class and the reserve, regardless of instructor. Write $`h`$ for the fee half-range. Take $`0<h<q<1`$. Let $`x`$ be the signed price of A over B. Let $`b(|x|)`$ be the chance an official result is taken **without** review. With review each of two results, the original and the reciprocal, is equiprobable. All trials are conditionally independent. Fees and assignment precede outcomes.

For $`u(x)=\mathrm{clip}(x/h,-1,1)`$, the expected sign of the teacher assigned to the featured class is $`u(x)`$. The signed win has mean $`q u(x)`$ on official rounds and its opposite on reciprocal rounds. Thus

$$
m(x)=q\,u(x)b(|x|),\qquad
x'=\frac{2K}{n}-1,\qquad
K\sim\mathrm{Binomial}\left(n,\frac{1+m(x)}2\right).
$$

Changing $`n`$ alone preserves the conditional mean, with variance $`(1-m(x)^2)/n`$. Neither policy needs to prefer a teacher by fiat. A learner who knew whether the teachers or the students made the difference could simply disregard the obsolete evidence.

**Claim A · Which price returns?** For expectation updates $`x'=m(x)`$, both rules preserve sign and send every magnitude at or above $`h`$ straight to $`q`$, including those above $`q`$. Below $`h`$ the ordinary rule $`b=1`$ multiplies nonzero magnitudes by $`q/h>1`$ until they reach saturation. With reciprocal review in close cases, $`b=\min(1,|x|/h)`$, both old attractors remain and zero becomes attracting too. For $`0<|x|<h`$ the ratio $`|m(x)|/|x|=q|x|/h^2`$ crosses one at $`s=h^2/q`$. Thus smaller magnitudes decline to zero. Those strictly between $`s`$ and $`h`$ grow by at least their starting ratio at each step until saturation. Exactly at $`s`$ the magnitude stays put.

At **every fixed finite record size**, all transition probabilities on the finite price grid are positive. Two arbitrary starts can therefore be coupled at any step with probability at least the sum of column minima, which is strictly positive. Iteration loses the initial distinction. Existence of a stationary law follows by taking a limit point of time-averaged mass functions. The coupling makes it unique, and sign symmetry makes its mean zero. Yet an expected signed bid starting at $`q`$ has limit $`q`$ if we send $`n`$ to infinity before time, by continuity and vanishing one-step variance. Sending time first gives zero. Final agreement, initial memory and restoration after intervention are three questions even for this small system.

### Why a partial interruption is informative

**Claim B · Passive limit.** Suppose the common founding sample favors A with probability $`(1+q)/2`$ per trial. Let $`\rho_n`$ denote the chance that its absolute price lies below $`h`$. With equally likely hidden rules as in Claim A, any procedure using $`T`$ unperturbed updates has classification accuracy at most

$$
\frac12+\frac12\left[1-(1-\rho_n)^T\right].
$$

This includes external records of the prices, choices, wins and replays. It excludes directly reading the unused reviewer code or forcing a comparison. Couple the histories with identical external events. They agree while the entering prices are saturated, even if a rare reversal takes one saturated sign to the other. At either sign the chance of leaving saturation is exactly $`\rho_n`$. On the event of no exit before the last update the two histories are identical, so classification succeeds only half the time. For $`h=.4`$, $`q=.6`$ and $`n=1024`$, the [binomial sum](tables/power.csv) gives $`\rho_n\simeq1.2361\times10^{-14}`$. Even a billion updates allow accuracy at most .5000062.

**Claim C · A purposeful interruption.** Suppose the A founder is saturated. Assign independently by lottery a fraction $`r`$ of the featured classes for one batch only. The new **population** bid is $`w=q(1-r)`$. The difference between next bids under the two mechanisms is $`q(v-v^2)`$ with $`v=\min(1,w/h)`$. This is greatest at $`w=h/2`$, giving gap $`q/4`$. At the parameters above this is the two-thirds intervention. No lottery and complete randomization both give zero gap in this population calculation. The finite problem retains information even after full randomization through the *size* of the fluctuation. Maximizing the population difference need not be optimal for binary decisions at a given $`n`$.

We need not pay for wasteful assignments to see it. For a desired mean assignment sign $`d\in[0,1]`$, select A when the signed price disadvantage $`F\le hd`$, against uniform $`F\in[-h,h]`$. This minimizes average fees among independent rules that precede fresh contest outcomes and have that assignment frequency. Indeed any other A-selection probability $`s(F)`$ differs from this step by a function of mean zero whose product with $`F-hd`$ is nonnegative. The least expected excess fee relative to always hiring the cheaper teacher is $`hd^2/4`$, from integrating the fee between 0 and $`hd`$. At $`d=h/(2q)`$ the assignments give the same next-bid law as the two-thirds intervention in this example. They cost .01111 per appointment against .10 for unrestricted saturated demand or random reassignment. Setting a fee cutoff therefore saves .08889 per appointment while preserving the information in the next price.

### Bounds when the teacher is unknown

In the preceding model suppose we know $`q,h`$, and allow any $`b`$ in $`[0,1]`$ nondecreasing in absolute price, with $`b=1`$ from saturation on. Record the expected next bid given each of a few exact entering prices. At every nonzero price this identifies $`b`$ there by division. In particular if $`0<s<h`$ and $`0\le m(s)/s<1`$, the entire population interval from $`-s`$ to $`s`$ contracts to zero at least geometrically, by monotonicity of $`m(x)/x`$ on the positive interior. A ratio above one implies every magnitude from $`s`$ upward reaches $`q`$ after finitely many steps.

**Claim D · Sharp stochastic bounds.** At each grid point fill missing values of $`b`$ (i) as low and (ii) as high as the measured values and monotonicity allow. These are two feasible global rules. For any common initial law on magnitudes they give the two sharp finite-horizon bounds on the expectation of **every increasing function** of future absolute price. This includes the chance of paying at least a given premium in either direction, and the mean excess cost at uniform signed fees. It also bounds the probability of ever crossing a higher threshold up to the horizon.

To prove the order, write $`p=(1+|m(x)|)/2`$. For $`k>n/2`$ the binomial probability of either $`K\ge k`$ or $`K\le n-k`$ has derivative in $`p`$

$$
n \binom{n-1}{k-1}
\left[p^{k-1}(1-p)^{n-k}-p^{n-k}(1-p)^{k-1}\right]\ge0
$$

by differentiating the sums and canceling adjacent terms. The inequality follows from $`k-1\ge n-k`$ and $`p\ge1/2`$. Magnitudes have the same law after either sign. Thus the conditional magnitude is stochastically increasing in its current magnitude and in the rule. Use common uniform quantiles at each step, maintaining pathwise order and proving the bounds. They can be attained simultaneously by the two fills. If measurements only bound $`b`$ at anchors, the same conclusion holds with feasible coordinatewise lower and upper fills. If these bounds are estimated, coverage must be accounted for separately.

In an [exploratory computation](tables/calibrate.csv) assume exact probes from the reciprocal reviewer, and begin with a single two-thirds lottery from saturation. After 32 free refits, at $`n=1024`$ the chance of neutrality $`|x|<.10`$ ranges from essentially 0 to .999 if only saturation is known. Probing the two magnitudes 104/512 and 128/512 narrows the range to [.8389, .9987], rounding outward. Seven probes at indices 64, 96, 112, 120, 128, 136, 144 on that scale narrow it to [.9421, .9795]. The actual value is .9650. We can therefore certify likely neutralization without committing to either original rule. These calculations assume one-step *laws*, not single noisy price realizations.

**What defeats the bound?** An evaluator can decide that a near tie has too little money at stake to warrant much checking. Below $`|x|=.125`$ replace the reviewer's $`b`$ by $`h/q`$ (zero expected drift) or by one (skip review). Then $`b`$ need not be monotone and Claim D cannot be applied. With two consecutive prices, first after the two-thirds lottery, then after one free update, [optimal classification](tables/rivals.csv) against the original reviewer succeeds only 50.24% or 50.32% of the time, respectively. The eventual neutrality rates at the same 32-step horizon are **80.53% and 42.58%**. The stronger five-sixths intervention makes discrimination 74.72% or 84.09%. We obtained these numbers by propagating the signed or folded binomial transition probabilities. For the classification calculation take one minus half the sum of the smaller probabilities in each pair of price-history laws. This is the success rate of choosing the more probable model with equal prior weights. We condition here on a saturated A founder.

**Review · Codex (GPT-6).** Strong claims about extracting a procedure from price histories depend on the alternatives one permits. The passive coupling, the constructive perturbation and the drift rival expose this dependence. [Paid review](judgment.md) gives an economic reason to violate monotonicity. The [signed reviews](README.md) distinguish these exact claims and exploratory computations from measurements on new histories.
