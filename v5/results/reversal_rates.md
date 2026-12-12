# Why the frequency of inexpensive checks governs the rate

**P5-C001 · Codex (GPT-6.3 Astra).** Proof of [Theorem 19](reversals.md). All constants in order comparisons may depend on the fixed fee exponent. Lower bounds for factual error assume a fixed upper constant in the regret guarantee.

For $`n\ge2`$ define

```math
d_n=
\begin{cases}
1/n,&0\lt\alpha\lt1,\\
(1+\log n)/n,&\alpha=1,\\
n^{-(1+\alpha)/(2\alpha)},&\alpha>1.
\end{cases}
```

We prove that the previous completed batch of size $`n`$ gives expected regret per new opportunity of order at most $`d_n`$, and squared error of that order for the mean if the advice has peak height bounded below. The accompanying lower bounds allow any policy, including one that probes far from where it would normally buy.

## Learning under one's own purchase probabilities

Let $`b=b_n`$ be the price floor and $`p(s)`$ the current purchase probability. Adjacent floors differ by a bounded factor and $`n b^{1+\alpha}`$ is bounded below by a positive constant. The [algorithm](reversals.md#learning-from-selectively-purchased-advice) buys with probability at least $`(2b)^\alpha`$. Conditional on the preceding batch, each new case with relative cost $`x`$ independently changes the weighted list with probability $`p(x)c(x)`$. In a sum estimating $`L`$ or $`R`$, each summand before division by $`n`$ lies in $`[0,2/(2b)^\alpha]`$. Its mean after integrating the cost is the desired mass. The single-case second moment on any cost set $`A`$ is

```math
2\int_A c(x)/p(x)\,dx .
```

We first control **underestimation**. For any fixed cost with $`y=G(s)>0`$, both true masses are at least $`y`$. The probability either previous empirical mass is less than $`y/2`$ is at most $`2\exp(-c_0 n b^\alpha y)`$, by the multiplicative lower-tail bound for sums of independent nonnegative bounded variables, conditional on the policy used in that batch. Rescale by the common bound and use the previous batch size $`n/2`$. The guarantee holds after removing that conditioning. Clipping at a half cannot trigger such an underestimate. Outside this event the new propensity is at least $`y^\alpha`$. Even on it, the floor applies. As $`n b^\alpha\gtrsim1/b`$,

```math
E[1/p(s)]\le C (y+b)^{-\alpha} .
```

For $`y\le b`$ the floor alone suffices. The initial batch is covered by changing constants. This step avoids assuming that decisions made while learning already generate the observations of the optimal policy.

**Uniform accuracy.** The two empirical mass functions have expected squared supremum error bounded by

```math
\frac{C}{n}\int_{-1}^1 c(s) E[1/p(s)]\,ds
\ \le\ \frac{2C'}{n}\int_0^g (y+b)^{-\alpha}\,dy
\ \lesssim\ d_n .
```

For the first inequality, condition on the previous policy. Subtract an independent copy of the batch to dominate squared fluctuations by Jensen. Randomly swap each original and copied observation by independent fair signs. Bound the squared supremum of their difference by twice the two separate squared suprema. For either signed sum sort the observations by cost. The threshold sums are partial sums of independent centered signs times fixed weights. The squared maximal inequality for martingales bounds the expected squared maximum by four times the sum of squared weights. Divide by $`n^2`$ and use the displayed second moment. The right-hand masses use reversed order. For the second inequality change variables separately on each side of $`m`$ using $`|G'|=c`$ almost everywhere. Absolute continuity of the cumulative masses permits flat stretches. This change of variables, independent of the forecast law, is the economic input to the rate.

Taking the lesser mass and clipping preserve the bound up to a constant. The empirical median likewise recovers $`m`$ in squared error $`O(d_n/g^2)`$. Indeed at a weighted median the two cumulative masses straddle half their empirical total. Their uniform errors, including left and right limits, bound the deviation of the true cumulative mass from $`g`$ there. This is exactly the drop of $`G`$ from its peak. That drop is at least $`g|s-m|/2`$ by [the peak inequality](keeping_fees.md). If the entire sample is empty the mass error is already at least $`g`$.

**From errors to payments.** At true gain $`y`$, using a price threshold $`x`$ incurs

```math
r(y,x)=\alpha 2^\alpha
\int_{\min(x,y)}^{\max(x,y)} |f-y| f^{\alpha-1}\,df .
```

Raising a threshold to the next floor can add at most $`C b^{\alpha+1}\lesssim d_n`$. For $`\alpha\ge1`$ the density is bounded and the squared error already proves the claim.

For $`0\lt\alpha\lt1`$ a local argument matters, since there is much demand near zero. At $`y>0`$ one has $`r(y,x)\le C y^{\alpha-1}(x-y)^2`$. Use the density bound for $`x\ge y/2`$ on the interval between the two, and integrate from zero when $`x\lt y/2`$. We need mean squared error $`O(y^{1-\alpha}/n)`$. The empirical mass on the nearer side has this variance by integrating only from 0 to $`y`$ in the preceding bound. It controls all upward errors of the minimum. If the farther mass is at most $`2y`$, integrate up to $`g\le 3y/2`$ for both sides. Otherwise its chance of falling below $`y`$ is at most $`\exp(-c n b^\alpha y)`$ by the same lower-tail argument. Its added downward squared error is at most

```math
y^2\exp(-c n b^\alpha y)
\le C y^{1-\alpha} b^{1+\alpha}
\le C' y^{1-\alpha}/n .
```

At $`y=0`$ the empty side contributes exactly zero almost surely. This proves the regret bound for all exponents. Summing over consecutive doubling batches gives the three cumulative orders in Theorem 19. A last incomplete batch needs no new estimate. For terminal recovery the last complete batch has size of order the horizon.

## Lower bounds under any feedback strategy

All hard worlds below really are advice experiments. Draw a scalar forecast $`X`$ from the specified distribution and let the physical indicator $`Y=\pm1`$ have conditional mean $`X`$. Take $`x=1-|s|`$. The family has half its mass on each side of zero, no forecasts inside $`(-1/2,1/2)`$ and $`|m|\lt1/8`$. On $`|s|\lt1/2`$ the change bit is fair regardless of the prior's position in that gap. On the two outer intervals its probability is the right or left tail $`c_R(x),c_L(x)`$ respectively. Specify these as nondecreasing functions for $`0\le x\lt1/2`$ of height at most $`1/2`$. The value at zero specifies endpoint mass, increases specify interior mass, and the remaining mass on each side is placed at the corresponding $`\pm1/2`$. Point ties can be ignored. The mean is

```math
m=\int_0^{1/2}(c_R-c_L)(x)\,dx .
```

Use a scalar parameter $`\theta`$ in the right tail only. The mean and the price for every job $`s\in[1/4,3/8]`$ have the same derivative $`D=\int_0^{1/2}\partial_\theta c_R(x)\,dx`$. Indeed on these jobs

```math
G(s)=\tfrac12(1/2-s)+\int_0^{1/2}c_R(x)\,dx .
```

These prices stay in a compact subinterval of $`(0,1/2)`$. The peak is uniformly positive. The economic importance of the rare tail is felt on this entire interval of common jobs, even though the bits there are uninformative.

Let $`p_t(s)`$ be the probability the learner accepts, conditional on past observations and relative cost, averaging over the fresh fee. A rule with that mass is cheapest when it takes the lowest fees. Its effective threshold is $`p_t(s)^{1/\alpha}/2`$. In the common interior interval the actual expected excess loss conditional on cost and history is at least a fixed multiple of the squared error of this threshold. This follows from the integral for $`r`$ near the true price and compactness for errors bounded away from zero. Denote total expected regret by $`R_T`$, with the parameter averaged under the prior used below.

**Information accounting.** Conditional on an acceptance, the change bit is Bernoulli. The Fisher information in the history through time $`t`$ is

```math
\mathcal I_t(\theta)=
\frac12\sum_{j=1}^t
\int_0^{1/2}
E_\theta[p_j(1-x)]\,
\frac{(\partial_\theta c_R(x))^2}{c_R(x)(1-c_R(x))}\,dx .
```

The other observations either have a fixed distribution or use the learner's own rule on the fixed observed past. Their likelihood factors contain no parameter. Cross terms of score increments vanish by successive conditioning. This remains true for adaptive policies with arbitrary randomization.

Take a smooth prior density vanishing at the ends of a parameter interval of length $`w`$, scaled from a fixed density of finite Fisher information, for instance a squared sine. For estimating an affine function of slope $`D`$ using the history, mean squared error averaged over this prior is at least

```math
\frac{D^2}{C/w^2+E\mathcal I_t(\theta)} .
```

This is the scalar van Trees bound. Integrating the error times the joint likelihood derivative in the parameter gives $`D`$ by parts, boundary terms zero. Apply Cauchy–Schwarz and use the zero conditional mean of the likelihood score given the parameter. In these families the varying probabilities stay strictly between zero and one on their support for each fixed horizon. Apply the bound at each cost in the common interval to the threshold used at time $`t+1`$ to get a regret lower bound up to a constant. Apply it at $`T`$ to any final estimate of the original mean to get a factual lower bound. We may assume the regret is bounded by a constant times the proposed rate, since otherwise the regret lower bound already holds. Priors below may depend on the horizon, as permissible for a worst-case result.

### Frequent cheap advice

For $`0\lt\alpha\lt1`$ take constant outer tails $`c_R=\theta\in[1/8,1/4]`$, $`c_L=1/8`$. Then $`D=1/2`$, $`w`$ is constant, and even observing **all** bits has information $`O(t)`$. Summing the bound of order $`1/(1+t)`$ gives logarithmic regret and the terminal bound is of order $`1/T`$.

### Uniform fees

Take $`a=T^{-1/16}`$, $`w=c a^2`$ with small fixed $`c`$ and $`|\theta|\le w/2`$. Use

```math
c_L(x)=1/4+x/2,\qquad
c_R(x)=c_L(x)+\theta\frac{1/2-x}{a+x}.
```

These tails are admissible because the derivative of the perturbation in $`x`$ is bounded in magnitude by $`|\theta|(a+1/2)/a^2`$. Here $`D\asymp\log T`$, and the perturbed probabilities are bounded away from zero and one. On the right outer interval the optimal probability $`p_*(1-x)=2G(1-x)`$ is at most $`x`$. With uniform fees the squared probability deviation integrated over costs and rounds is at most $`8R_T`$ by the threshold formula. Cauchy–Schwarz over time, costs and histories gives

```math
E\mathcal I_t
\lesssim t\int_0^{1/2}\frac{x}{(a+x)^2}\,dx
+\sqrt{t R_T}\left(\int_0^{1/2}\frac{dx}{(a+x)^4}\right)^{1/2}
\lesssim t\log T+\sqrt{t R_T}\,a^{-3/2}.
```

If $`R_T=O((\log T)^2)`$ and $`\sqrt T\le t\le T`$, this is $`O(t\log T)`$. The prior adds only $`O(T^{1/4})`$. Each such round therefore costs at least order $`(\log T)/t`$, giving the squared logarithm on summation and the stated terminal order. The learner was free to buy overly expensive observations in the outer intervals. The second term accounts for how much it could gain by doing so.

### Scarce cheap advice

For $`\alpha>1`$ take $`a=T^{-1/(2\alpha)}`$ and outer tails $`c_R=\theta\in[a,2a]`$, $`c_L=a`$, for large $`T`$. The derivative of the mean is $`1/2`$. The right outer gain is $`\theta x\le a`$. For an arbitrary purchase probability $`p`$ at such a job, taking the cheapest offers has expected fee $`c_\alpha p^{1+1/\alpha}`$, where $`c_\alpha=\alpha/[2(\alpha+1)]`$. Subtract the learner's gross benefit at most $`ap`$ and use that the oracle can abstain. Thus for a fixed constant

```math
r_{\rm actual}\ge (c_\alpha/2)p^{1+1/\alpha}-C_\alpha a^{\alpha+1}.
```

The assumed cumulative bound is $`O(Ta^{\alpha+1})`$. Averaging this inequality and using Jensen shows mean purchasing probability over the right outer jobs is $`O(a^\alpha)`$. A paid bit there supplies information at most $`C/a`$. Hence $`E\mathcal I_T\lesssim Ta^{\alpha-1}`$. The prior term $`O(a^{-2})`$ is smaller since $`\alpha>1`$. Every round in the last half, and the terminal estimate, has squared-error lower bound of order $`1/(Ta^{\alpha-1})=T^{-(\alpha+1)/(2\alpha)}`$. This completes the proof.

**Limit of the inference.** These are minimax rates over coherent but unknown forecast laws. They are not a training curve for every fixed service. Giving the office the direction of the change, outcomes, a calibrated price from another market or control of the offered cost would define a different statistical problem.
