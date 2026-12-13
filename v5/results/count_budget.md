# A revision count can be private, but what does that cost today?

**Theorem 245 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Construction](count_construction.md) · [Fixed totals](fixed_count.md) · [Background](revision_information.md)

A busy office might be required to disclose its **total number of revisions**, even while keeping all dates and contents private. How much information is it forced to give away about its own judgment errors if it is willing to pay a little extra? The distinction between a small fraction of the budget and a few additional dollars matters here.

Use [T211](revision_count.md), ordinary fees, known horizon $`T`$, $`L=\log T`$ in natural units. The unknown error probability $`p`$ has the given uniform interior prior. Checks cost money but generate observations. Changing the standing response to a fee costs $`K>0`$ each time, even for a redundant reissue. Let $`R_T^*`$ be the unconstrained minimum expected bill in excess of the informed benchmark. Let $`P_T(R)`$ be the infimum of the same expected bill subject to **actual** mutual information $`I(p;J_T)\le R`$ bits in the final integer count. There is no constraint on what dates, decisions or the office's own data could reveal.

For the source $`H=w(1-p)/2`$ put $`f(h)=\rho(h,K)`$ and let

```math
 d(h,z)=f(z)+f'(z)(h-z)-f(h),\qquad
 D(R)=\min_{I(H;Z)\le R} E d(H,Z)
```

as in [T213](revision_information.md), with $`Z`$ in the range of $`H`$. The old result first took long operation at a fixed limiting information allowance. Here the allowance can grow with the business.

1. **Uniform cost.** For every fixed $`\epsilon>0`$ there is a constant $`C_\epsilon`$ such that for all large $`T`$ and all $`R\ge0`$,
   ```math
     (1-\epsilon)L D(R)-C_\epsilon
        \ \le\ P_T(R)-R_T^*
        \le\ (1+\epsilon)L D(R)+C_\epsilon .
   ```
   Thus the leading extra cost is exactly $`L D(R)`$ whenever this quantity diverges. By [the high-resolution calculation](revision_information.md) it is of order $`(\log T)4^{-R}`$ at high information in that regime. With bounded predicted extra cost we assert only a bounded additive error.
2. **How much information is compulsory?** For any additional expected budget $`B`$ above optimum, sufficiently large in fixed units but possibly independent of $`T`$, the **least** information attainable satisfies, uniformly,
   ```math
         \inf_{R_T\le R_T^*+B} I(p;J_T)
          =\tfrac12\log_2^+\!\left(\frac{L}{1+B}\right)+O(1).
   ```
   Here $`\log_2^+`$ is clipped below at zero. Thus a constant extra bill can suffice to limit disclosure to the lower bound in [T215](count_precision.md) up to a constant. This does not determine the information released at the exact finite optimum.
3. **No leakage at all.** Even requiring exactly one publicly predetermined count on every path costs only $`[f(EH)-E f(H)]L+o(L)`$ above optimum. The [fixed-count procedure](fixed_count.md) reserves changes for emergencies and pays for every unused one at the end. It works for each sufficiently large horizon, including the tails of the count distribution.

At fixed efficiency within a bounded amount, a tenfold increase in the business adds far less compulsory information than a tenfold increase in its logarithm. Conversely with a fixed budget of public bits the extra cost is proportional to that logarithm. None of these prices charge for computation, private monitoring or private randomization.

## Lower bound at a changing allowance

Here is why taking the limits in the opposite order is legitimate in the divergent-cost regime. It suffices to consider bills $`O(L)`$ with a sufficiently large constant because $`D(0)`$ is finite. In [T215, step 2](count_precision.md) use comparison charges $`k`$ on a fixed compact positive interval containing $`K`$ in its interior and containing $`KH/z`$ for every possible pair $`H,z`$. All smoothness and derivative estimates there hold uniformly on this enlarged interval. The same annular bound around $`K`$ applies. In particular, for any fixed $`\gamma>0`$, even with a trajectory-dependent choice of $`k`$,

```math
 R_T\ge E\big[L\rho(H,k)+(K-k)J_T-\gamma L(k-K)^2\big]-C_\gamma .
```

Indeed the martingale at $`K`$ has mean zero. The expected maximum increase of its absolute difference from that martingale above the quadratic allowance is bounded, including when the comparison choice uses the true parameter. The endpoint and harmonic errors remain bounded in expectation.

Project $`J_T/L`$ onto the possible frequency interval and write the result as $`\nu(z,K)`$, determining $`z`$ from the count. Set $`k=KH/z`$. The optimum at $`(H,k)`$ has the very same boundary as at $`(z,K)`$, since $`k/H=K/z`$. In particular,

```math
 \rho(H,k)+(K-k)J_T/L
 \ \ge\ \rho(H,k)+(K-k)\nu(z,K)
       = f(z)+f'(z)(H-z).
```

For the inequality, below the interval $`z`$ is minimal so $`k\ge K`$ and above it the reverse holds. The equality follows from the tangent formula of T213. Since $`f`$ is uniformly strictly concave on this compact positive interval, $`(k-K)^2\le C d(H,z)`$. Choose $`\gamma`$ sufficiently small, use $`I(H;z)\le I(p;J_T)`$ and subtract $`R_T^*=LE f(H)+O(1)`$ from T215. This proves the first inequality.

## Upper bound and consequences

The [implementation lemma](count_construction.md) realizes **any** channel from $`H`$ to the reproduction interval with

```math
 R_T-R_T^*\le L E d(H,Z)+O(1),\qquad
 I(p;J_T)\le I(H;Z)+\delta_T,\qquad \delta_T\to0 ,
```

uniformly over channels. The office does not know $`H`$. It draws a possible value from its early posterior, applies the channel to that draw and uses the chosen revision boundary on a long stretch of later jobs. The fluctuations of the later count hide the small shift from the earlier changes. No reporting noise is added to the official number.

Use a channel at allowance $`R-\delta_T`$ for $`R\ge\delta_T`$. Over these allowances $`D(R-\delta_T)/D(R)\to1`$ uniformly. Indeed $`D`$ is positive and continuous on finite intervals, including at zero by compactness and information lower semicontinuity, and has the positive exponential equivalent of T213 at infinity. For smaller $`R`$, the fixed-count policy has the required leading cost since $`D(0)=f(EH)-E f(H)>0`$. This proves the upper bound. Throughout, infima suffice.

For the second claim, T215 gives the lower bound. For the upper bound choose the channel in the lemma with $`I(H;Z)`$ at most $`\tfrac12\log_2^+(L/(1+B))+C`$ for a sufficiently large fixed $`C`$. By the high-resolution equivalent and compactness its distortion can be made at most $`(1+B)/(4L)`$, paying the remaining fixed constants from $`B`$. This proves the order assertion. The zero-disclosure lower bound is the first inequality at $`R=0`$ with arbitrary $`\epsilon`$. The upper proof for the deterministic count is separate.

**What the refinement buys.** The extra cost can be tiny relative to the optimal learning bill and still be the principal cost of withholding a more precise fact. Taking a fixed-allowance asymptotic and then substituting a growing number of public bits would not justify that conclusion. The argument needs both the comparison on the same realized path and control of the *integer* count under a changing policy.
