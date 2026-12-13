# How to commit to the exact number of paid changes

**Proof for [T245](count_budget.md) · P5-C004 · Codex (GPT-6)** · [Common frequency](revision_stakes.md) · [Fluctuations](count_variance.md)

A requirement that an office announce the total number of revisions in advance can still leave considerable freedom. It may choose *which disagreements with its past judgment* to act on. The danger is running out of changes while many cases remain. Here we price a reserve against that possibility.

Take $`L=\log T`$, $`b=b(EH,K)`$ and $`\nu=1/F(b)`$. The fixed-boundary policy of T212, revising at standardized discrepancy $`b`$, has expected total excess $`Lf(EH)+o(L)`$ and mean count $`\nu L+o(L)`$. It revises to the current posterior mean. Its initial instruction is free. We make the **total** deterministic, preserving the leading bill.

## A tail bound for the ordinary trigger

Use the pre-generated label sequence with the prior law of T211. At label $`n`$ there have been $`n-1`$ previous checks. With the fixed boundary, write $`J^*_T`$ for the resets through the first $`T`$ **labels**, including any reset right after the last. Every crossing drops $`F`$ by at least $`F(b)`$. Start from zero and telescope as in [T216](count_variance.md), with the endpoint nonnegative. This gives

```math
 F(b)J^*_T\le 1+L+M_T+C\sum_{n=1}^T(e_n+n^{-1/2})/n .
```

Here $`M_T`$ is the centered sum of pre-reset increments with each martingale difference bounded by $`C/\sqrt n`$. The variance discrepancy $`e_n`$ of [T215](count_precision.md) is bounded and $`E e_n\le C/\sqrt n`$. The last term has an exponential upper tail uniformly in $`T`$. For large $`x`$ split at $`\lfloor\exp(c x)\rfloor`$ for a small enough constant $`c`$. The initial sum costs at most $`x/2`$ deterministically. The expectation of the remainder is exponentially small, so use Markov's inequality. The bounded-difference exponential inequality for $`M_T`$ uses a sum of squared bounds at most $`C(1+L)`$. Consequently

```math
 j_0=\lceil \nu L+L^{3/4}\rceil,\qquad
 \Pr(J_T^*\ge j_0)\le C\exp(-c\sqrt L).
```

This bound already covers all earlier prefixes. It averages over the prior, as does the price.

## A deterministic contract

Announce $`J=j_0+\lceil 2L^{4/5}\rceil+4`$ reissues. The following schedule is for all sufficiently large horizons.

1. Before the final $`J`$ **jobs**, follow the ordinary fixed-boundary procedure up to and including reissue $`j_0`$, if reached.
2. Upon that reissue switch to a sparse emergency schedule. If the most recent reissue used the posterior mean at index $`k`$ (one plus labels so far), next reissue to the current mean at index $`\lceil k\exp(L^{1/5})\rceil`$. Repeat. There are at most $`1+L^{4/5}`$ such additional changes, since the index before the last job is at most $`T`$.
3. During the last $`J`$ jobs pay out all remaining reissues, one on each of the first available dates. There is at least one left. On the first use the current posterior mean and keep this same rule for the rest, including the redundant reissues.

All dates can be chosen before seeing that job's fee. The field receives an ordinary fixed threshold each time. Every reissue counts, whether or not it changes any decisions.

## Pricing the reserve

The operating excess before switching or reaching the last block is bounded in expectation by the entire operating excess of the original procedure. Couple to it up to this point and use nonnegative conditional expected excess given $`p`$ and the past. This part costs at most $`L[f(EH)-K\nu]+o(L)`$. In the final block the posterior mean at entry has mean squared error $`O(1/T)`$, since the estimator using just guaranteed checks below $`\eta`$ on the previous jobs has that risk. Hence the block adds only $`O(J/T)`$ in expected operating cost.

For the emergency part, write $`m_k`$ for the posterior at index $`k`$ and set $`W=\max_{k\le T} k(m_k-p)^2`$. Then $`E W^2=O((1+L)^2)`$. The posterior mean differs from the projected sample mean by at most $`1/\sqrt{k-1}`$ for $`k>1`$ by T215. Apply the Bernoulli exponential bound at each index and integrate the union bound $`\min(1,CTe^{-cx})`$ on the tail of $`W`$.

At index $`n`$ in an emergency period the issued rule uses an index $`k\ge n/(2\exp(L^{1/5}))`$. To bound operating excess, extend each such waiting period through the next check and sum up through index $`T`$ on the label clock, ignoring the calendar cutoff. Conditional on $`p`$ and the label prefix, the threshold $`q=m_k\ge\eta`$ stays fixed through that check. The expected excess over this period is $`w(q-p)^2/(2q)`$ by [the per-label calculation](count_construction.md). Dropping the calendar cutoff gives an upper bound by conditional nonnegativity before each fee. Membership in the extended emergency schedule is determined by the label prefix. Only **after** pricing the period enlarge that event to $`E=\{J_T^*\ge j_0\}`$ and use $`W`$. Thus the expected emergency operating cost is at most

```math
 C\exp(L^{1/5})\sum_{n=1}^T n^{-1} E[W\mathbf 1_E]=o(1)
```

by Cauchy–Schwarz and the tail bound. Finally the reissue price is exactly $`KJ=K\nu L+o(L)`$. Adding proves the upper bound. T245 at zero bits gives the matching lower bound even for random counts independent of $`p`$.

The announcement gives no privacy guarantee about dates or thresholds. The construction uses knowledge of the horizon, paid redundant issues and free internal monitoring. It shows why a fixed *total* has a different effect from restricting an office to a predetermined *calendar*.
