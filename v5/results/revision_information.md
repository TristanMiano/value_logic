# How much information must the public count of corrections carry?

**Theorem 213 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Efficient self-correction](revision_count.md) · [Compulsory frequency](revision_proof.md) · [Common rates](revision_stakes.md)

The office never has to state how often a recommendation fails. It may use all the evidence internally. The only number that goes outside is how often it paid to revise its operating rule. Is it possible to keep that number nearly uninformative **and** do the work just as efficiently?

There is a precise answer. A familiar problem of lossy encoding appears even though the job is to judge when to check and when to correct oneself. Here an additional bit made available to an observer eventually divides the unavoidable **extra** learning cost by four. The price of learning even without a disclosure constraint is still present.

## Exact tradeoff

Use [T211](revision_count.md), including the fixed operating weight and revision charge. The result up to the high-information expansion also allows the free inspections of [T212](revision_stakes.md) with any fixed $`a<1`$. Write $`H=h_a(p)`$, $`f(h)=\rho(h,K)`$. The function $`f`$ is smooth and strictly concave on the compact positive range of $`H`$. Write

```math
                d(h,z)=f(z)+f'(z)(h-z)-f(h).
```

This is the gap between the best price personalized for $`h`$ and the price using the frequency that would be best at $`z`$.

At known horizons permit any sequence of policies satisfying $`\limsup I(p;J_T)\le R`$ in **bits**. This is a constraint on the true integer count, with all its fluctuations. Let $`C(R)`$ be the infimum of the upper limiting normalized expected bill $`R_T/\log T`$. Then

```math
\begin{aligned}
 C(R)
 &= \inf_{I(H;Y)\le R} E f(E[H\mid Y])\\
 &= E f(H) + \inf_{I(H;Z)\le R} E d(H,Z).
\end{aligned}
```

The optimizations allow arbitrary stochastic channels. Reproductions $`Z`$ take values in the range interval of $`H`$. The second infimum in the last line is the classical distortion-rate problem for this source and distortion. In particular:

* **No information in the limit** costs $`f(EH)`$. This makes the same leading bill as requiring a common limiting revision frequency. Achieving the information bound takes additional care with fluctuations.
* If $`H`$ has a continuous distribution, **any finite information allowance** costs strictly more than $`E f(H)`$. Conversely every sequence with the best unconstrained leading bill must have $`I(p;J_T)\to\infty`$, although the decisions, their results and even the revision dates are private.
* This is an asymptotic statement. It charges for every actual revision, including extra reissues used to hide fluctuations. It does not impose secrecy if the whole operating history or the random seeds are also published. The order of limits is long operation at fixed allowance, then increasing the allowance.

## Proof of the formula

### 1. An envelope indexed by revision rates

Set $`J=J_T/\log T`$. For any constant comparison charge $`k>0`$, the conditional bill on the realized path, evaluated at the actual price $`K`$ and divided by $`\log T`$, is at least

```math
                        \rho(H,k)+(K-k)J
```

up to a deficit vanishing in mean by [T211](revision_proof.md). It suffices to consider bounded normalized expected bills. Pass to a subsequential joint weak limit of $`(H,J)`$, writing the limiting frequency as $`X`$. It is tight because $`K E J`$ is bounded. Mutual information is lower semicontinuous under this convergence, so $`I(H;X)\le R`$ by data processing. For instance use the relative entropy variational formula with bounded continuous functions against the joint law and the product of its marginals. Each such lower bound is continuous in this limit.

Maximize the displayed lower bounds first on finite grids including $`K`$, then on a countable dense set of positive charges. The maxima are bounded below by zero, so lower semicontinuity of expectation and monotone convergence give the lower bound

```math
 E\sup_{k>0}\,[\rho(H,k)+(K-k)X]
   = E[H X b_X^2 + K X],\qquad F(b_X)=1/X .
```

The maximum is infinite at zero frequency. At positive frequency use $`\partial_k\rho=1/F(b)`$ from T211. Conditional on $`X`$, the expression on the right is affine in the unknown $`H`$. Evaluating at its conditional mean and minimizing over possible frequencies gives at least $`E f(E[H\mid X])`$. This proves the first converse.

Specifically the best price at $`h`$ is the lower envelope of $`h b^2/F(b)+K/F(b)`$ over positive $`b`$. Its tangent at $`z`$ has slope $`b^2/F(b)`$ at the minimizing boundary for $`z`$. This slope decreases strictly with $`z`$, with a strictly negative derivative. Indeed $`b`$ decreases with $`z`$ and $`F(b)>bD(b)`$ by strict decrease of $`D(u)/u`$. Thus $`f''<0`$ and its magnitude is bounded above and below away from zero on the range. Conditional on any message the best tangent is the one at the conditional mean. Replacing a message by that mean cannot increase information. This proves the equality of the two static optimization problems. Compactness and lower semicontinuity give a minimum over reproduction laws. Zero distortion would force $`Z=H`$ almost surely and infinite information for a nonatomic law. The same subsequence argument excludes a bounded-information subsequence at full efficiency.

### 2. Choosing a rate without knowing the truth

It suffices to implement a finite lottery averaged within finitely many source intervals. Indeed first discretize a reproduction on a fine grid, changing the bounded continuous distortion arbitrarily little. Average its conditional law over source intervals with null boundaries, choosing the lottery using only the interval. This keeps the same joint distribution of interval and discrete reproduction, so information cannot increase. The change of distortion tends to zero by uniform continuity. Finally use the best frequency for the conditional mean of $`H`$ given each finite message. Ignore messages of zero probability.

Start with a common efficient rule and select the message at time $`m=\lfloor\log^2 T\rfloor`$ using that lottery at the estimated interval. Posterior consistency makes the joint distribution of $`p`$ and the chosen finite message converge in total variation to the intended one by coupling the lotteries. Since the message alphabet is fixed, its information about $`p`$ converges too. The target lottery depends only on $`H`$, so this information is at most $`R`$ in the limit. The initial bill is $`O(\log m)`$. Reset to the posterior mean and thereafter use the fixed standardized boundary specified by the message, continuing to use all observations.

The [fixed-boundary proof](revision_stakes.md) applies after the choice, costing the corresponding affine price on the realized world, with the counts divided by $`\log T`$ approaching the message's selected frequency in mean. More explicitly, all the estimates for the finitely many boundaries are uniform. Start the telescoping sums at the message date. The omitted harmonic mass is at most $`1+\log(m+1)`$. On the evidence clock the expected number of crossings through check $`l`$ after choosing the boundary, counting from the start of business, is still at most $`C(1+\log(l+1))`$ by the same square argument, with one extra reset. The decision that the message date has passed is known before using any subsequent outcome. All policies check on fees below $`\eta`$, giving a linear lower bound on the accumulated number of labels with high probability. The pathwise price and count conclusions therefore have the same vanishing normalized errors. Averaging the affine price conditional on the selected message yields the desired bill.

### 3. Preventing unintended information in the count

Agreement of normalized counts does **not** suffice for a bound on information in the actual count. Reserve the last $`\lceil\log T\rceil`$ jobs and hold the then current posterior-mean rule fixed during them, paying once if needed. Since cheap fees guarantee a linear number of observations with exponentially high probability and posterior variance is $`O(1/n)`$ after $`n-1`$ checks, this changes the normalized expected bill by $`o(1)`$. Use the remaining dates to reissue exactly this rule an independent uniformly random number of times between 0 and $`l_T-1`$. Choose integers $`l_T\to\infty`$ with $`l_T=o(\log T)`$ large enough that, before these extra reissues, the expected absolute difference of the count from its message-specific target $`j\log T`$ is $`o(l_T)`$. Such a sequence exists by the mean convergence above. The number of reserved dates suffices and this extra payment also has negligible leading cost.

Here is the information bound in natural units. Conditional on the finite message, the new count has entropy at most $`\log l_T+o(1)`$ on average. Indeed take an interval of $`l_T`$ consecutive integers starting at the rounded target. Expected distance to this interval is $`o(l_T)`$. Compare the count law to masses proportional to

```math
              \exp[-a_T\,\mathrm{dist}(k,\text{interval})/l_T],
```

on all integers, with $`a_T`$ tending to infinity sufficiently slowly. The normalizer is at most $`l_T+2l_T/a_T`$ by a geometric sum. The expected distance penalty is $`o(1)`$ by choice of $`a_T`$. Nonnegative relative entropy gives the bound. Even given the true world and the count before these extra issues the entropy is $`\log l_T`$. Thus the count contributes vanishing information beyond the message. A diagonal sequence of finer finite approximations proves attainability. No change of a recorded count without an actual reissue is allowed.

## How fast does the additional cost shrink?

For $`a=0`$ define the increasing coordinate

```math
 U=u(H),\qquad u(h)=\int_{\min H}^h\sqrt{-f''(z)/2}\,dz .
```

Write $`h_{\rm diff}(U)`$ for differential entropy in natural units. Then

```math
 C(R)-E f(H)\ \sim\
        \frac{\exp(2 h_{\rm diff}(U))}{2\pi e}\,2^{-2R}.
```

This part uses standard high-resolution theory for locally quadratic distortions. For clarity, the density in the new compact coordinate is bounded, positive and continuous on its interval. Uniformly near the diagonal, $`d(h,z)=(u(h)-u(z))^2(1+o(1))`$, and it is bounded below by a positive multiple of that square globally. Consequently the integral of $`\exp(-\lambda d)`$ in the source coordinate $`u`$ is at most $`(1+o(1))\sqrt{\pi/\lambda}`$ uniformly over reproductions as $`\lambda\to\infty`$. Split at a small fixed distance and bound the outside exponentially. Nonnegative relative entropy against the corresponding normalized density bounds conditional differential entropy by $`\lambda E d+\frac12\log(\pi/\lambda)+o(1)`$. Take $`\lambda=1/(2 E d)`$ to obtain the converse as distortion tends to zero.

For the matching channel add independent normal noise of standard deviation $`\sigma`$ to $`U`$ and clip back to the interval. Expected distortion is at most $`(1+o(1))\sigma^2`$ by the local equivalence and the Gaussian tail. Before clipping the information in natural units equals $`h_{\rm diff}(U)-\tfrac12\log(2\pi e \sigma^2)+o(1)`$. The convolved densities converge almost everywhere, stay uniformly bounded, and have a common integrable Gaussian envelope outside a larger compact set, also sufficient for the entropy integrands. Using a vanishing positive slack in the noise level proves the upper bound.

**Location relative to existing work.** Conditional means for [Bregman losses](https://www.jmlr.org/papers/v6/banerjee05b.html) and [high-resolution rate distortion for non-difference losses](https://ieeexplore.ieee.org/document/749001/) are established. The proposed contribution precedes that calculation. A service that **chooses when to correct its own judgments and buys the answers it learns from** faces exactly this distortion problem when only its official revision count is subject to an information limit.
