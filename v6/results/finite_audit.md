# Can a finite set of comparisons support a particular join?

**Result 97 · P6-C001 · Codex (GPT-6)** · [Uniform statement and notation](scalar_test.md) · [Search costs](retrieve.md)

**Yes, conditional on pair competence and the common state domain.** We replace two idealizations of Result 88. No likelihood in a probe need tend to zero. We compare only finitely many assembled cases for a given target $`y,z`$. This does **not** certify pair competence or closure from finite data. It separates those requirements from the amount of additional consistency checking.

Use the quarter-dollar buyer or any interval $`(a,b)`$ with $`L=\log a`$, $`U=\log b`$, $`W=U-L`$. Use the same margin $`\tau`$, probabilities and comparisons as [Result 88](scalar_test.md). For each $`i\in A,j\in B`$ take just one probe $`p^{ij}`$, with entries one there and $`\sigma`$ elsewhere, $`0<\sigma<1`$. There are $`N=|A||B|`$ shapes. Each may still be shifted in favor of a whole group.

## A finite way to approach each endpoint

In either comparison the odds on the right are $`e^t R`$ for the varied log shift $`t`$ with $`R`$ fixed and unknown. In regrouping vary $`x=S_{\exp(t)}p`$. In the scalar comparison vary the common multiplier appended at the end. Suppose one answer on the right above probability $`\alpha`$ is available. If necessary seek it by scanning in log steps shorter than $`W-2\tau`$ in both directions. Each positive finite $`R`$ takes finitely many steps, potentially a great many.

That answer puts $`\log R`$ in an interval of width $`W+2\tau`$. Fix $`h>0`$ with $`W>4\tau+3h`$. For interval midpoint $`m`$, ask the right question with $`t=L-m`$. The upper edge cannot interfere because the initial half width is $`W/2+\tau<W-\tau`$. An answer above $`\alpha`$ implies $`\log R\ge m-\tau`$. Otherwise $`\log R\le m+\tau`$. Intersect with that buffered half. After at most

```math
 \left\lceil\log_2\frac{W+2\tau}{2h}\right\rceil
```

steps the midpoint is accurate to $`\tau+h`$. Check agreement with the left answer at just two log shifts,

```math
 L-m+2\tau+2h,\qquad U-m-2\tau-2h .
```

The right odds are strictly inside the inner window, with log distance at most $`3\tau+3h`$ from the respective boundaries. Thus the left odds must be in the outer window. Each use of two endpoints in the proof of Result 88 now costs log slack $`4\tau+3h`$ instead of $`2\tau`$. Write $`E=8\tau+6h`$ for the two stages together. For stochastic choices we mean access to the probabilities themselves. A finite sample of individual responses would require additional confidence and margin allowances.

## Which comparisons to perform

1. For the target $`w=f(y,z)`$, make the two regrouping comparisons for each probe, generating $`2N`$ first arguments $`x`$.
2. For each of those $`x`$, do the same for the pair $`x,y`$, with all $`N`$ probe shapes. This needs at most $`4N^2`$ more regrouping comparisons. Stop this recursion here.
3. For each regrouping comparison, apply the two scalar comparisons just described to the join in its **left** expression. Thus the total number of comparisons after the right-hand searches is at most $`3(2N+4N^2)`$.

We only interrogate the states. Neither $`w`$ nor its likelihoods have to be observed. To put a number on the posterior error we need bounds on the ranges within each group of the two target inputs, as follows.

## Accounting for the other causes

For a likelihood vector $`v`$ let $`V_i=\pi_i v_i`$ and $`\tilde V_i=V_i+\sigma\sum_{k\ne i,\ k\sim i} V_k`$, where $`\sim`$ means in the same group. Then $`G(p^{ij}v)=\tilde V_i/\tilde V_j`$. Write $`K_v`$ for the largest ratio of two entries of $`v`$ within the same group. Let $`d`$ be the largest group size. Define

```math
 \begin{aligned}
 R_*&=\max_i\sum_{k\sim i,\ k\ne i}\pi_k/\pi_i,\\
 C&=\max_{i,j}\ \max_{s\in\{i,j\}}
 \sum_{k\sim s,\ k\ne s}\tilde X_k/\tilde X_s
 \quad (X_l=\pi_l p^{ij}_l),\\
 \ell&=\min(1,e^{2E}K_y^2 C),\\
 F&=E+2\log(1+\ell(K_z-1))+\log(1+\sigma R_*K_y).
 \end{aligned}
```

The posterior of **every** representative of the joined state differs in total variation from the true posterior on $`yz`$ by at most

```math
 \min\left(1,\ \tanh(F/2)+\frac{\sigma(d-1)}{1+\sigma(d-1)}\right).
```

**Proof.** Apply the coarse step of [Result 88](scalar_test.md) to $`q=f(x,y)`$ for each of the first $`2N`$ arguments. The finite secondary tests give, simultaneously on every cross pair $`k,l`$,

```math
 e^{-E}m_y \le
 \frac{\tilde Q_k/\tilde Q_l}{\tilde X_k/\tilde X_l}
 \le e^{E}M_y .
```

Here $`X_i=\pi_i x_i`$, $`Q_i=\pi_i q_i`$, and $`m_y,M_y`$ are the minimum and maximum cross ratios of $`y`$. Divide two inequalities with a common coordinate in the opposite group. Since $`M_y/m_y\le K_y^2`$, the ratio of any two smoothed coordinates within a group increases by at most $`e^{2E}K_y^2`$. A common shift leaves such ratios unchanged for $`x`$. Also the actual fraction of group mass off $`s`$ is at most $`\sum_{k\sim s,k\ne s}\tilde Q_k/\tilde Q_s`$, since the whole group mass is at least $`\tilde Q_s`$. Thus the mass outside the selected cause in each group is at most $`\ell`$.

Within each group the weighted mean of the entries of $`z`$ divided by the selected one is at most $`1+\ell(K_z-1)`$. Its reciprocal has the same bound by convexity of the reciprocal applied to this mean. The true multiplier $`G(qz)/G(q)`$ therefore differs from $`z_i/z_j`$ by at most $`2\log(1+\ell(K_z-1))`$ in logs. The two primary endpoint comparisons now give that error plus $`E`$ for the ratio of the smoothed target $`\tilde W`$ relative to the smoothed input $`\tilde Y`$, compared to the selected ratio of $`z`$. Removing the smoothing of $`Y`$ costs at most $`\log(1+\sigma R_*K_y)`$ on a log ratio. This proves the cross-group bound $`F`$ between $`\tilde W`$ and the true unnormalized posterior. The maximum log-ratio error over arbitrary pairs is at most $`2F`$, giving TV at most $`\tanh(F/2)`$ after normalization. Smoothing added at most $`\sigma(d-1)`$ times the original total mass of $`W`$. Normalizing this mixture gives the last term.

**Scale.** For three alternatives versus zero, uniform prior, $`K_y,K_z\le2`$, $`\tau=.0054`$, $`h=.01`$, $`\sigma=.001`$, the bound is below .075. Here $`C=(4\sigma+2\sigma^2)/(1+2\sigma^2)`$. The protocol needs at most 126 comparisons after locating the endpoints, with 63 right-hand searches of seven bisections after each first positive. This is an upper bound on the audit burden. If the full original likelihoods are available, direct arithmetic is far cheaper for computing the answer. The audit is useful when the point is to test **what an opaque operation must have done**. Extending a local certificate over a distribution of future work is a further statistical problem.
