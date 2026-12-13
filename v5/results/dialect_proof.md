# Why learning a fraction of each vocabulary can be so expensive

**P5-C003 · Codex (GPT-6)** · [The calibration theorem](dialect.md)

Use natural logs. A route $`X`$ is an $`s`$-bit string. TV between routes is Hamming distance divided by $`s`$. For the lower bound draw a uniform route. Even a distribution estimate outside the route class gives a guess of each bit by ordering the two estimated masses. Each error costs at least $`1/(2s)`$ of TV. Thus the error fraction in expectation must be at most $`1/8`$. By subadditivity and concavity of binary entropy $`H`$, the transcript must carry at least $`c s`$ nats about the route where $`c=\log 2-H(1/8)>0`$.

## 1. What a buyer can reveal under adaptive calibration

Fix all random tapes independent of the route and tastes. Let $`Y_i`$ be the public message, a function of a count $`T_i`$ of likes among the $`s`$ selected ports. Its support size is at most $`D=\min(2^b,s+1)`$. Conditional on any fixed route the counts are independent $`\mathrm{Bin}(s,1/2)`$. Compare the real transcript to a simulator that supplies this same initial message distribution but answers calibration queries with independent fair coins, remembering repeats. It knows nothing about the route. Mean relative entropy to this simulator conditional on the route upper bounds mutual information by the chain rule.

Ignore repeats. At a fixed route, one row's likelihood ratio for the transcript is

```math
 L_i=\frac{\Pr(Y_i\mid \text{the revealed entries in row }i,\ X)}
                 {\Pr(Y_i\mid X)} .
```

Here the numerator is computed by filling the other entries with fresh fair coins at the displayed locations of the known ones. Choices need no additional likelihood factors. Given the tape and replies they are fixed. The full ratio is the product over rows. Only queries among the selected ports affect this expression. In their order of revelation the selected entries can be drawn from a queue of $`s`$ fair bits conditioned on the message. This uses exchangeability even when locations depend on all previous answers. Unselected entries have independent queues.

### Light calibration

Grant a queue of $`q=\lfloor\alpha s\rfloor`$ selected bits to analyze this row, with $`0<\alpha<1/2`$. Under the simulator the likelihood ratios $`L_{i,j}`$ up through $`j`$ selected bits are a martingale, since integrating out the next independent bit gives the previous likelihood. Stop at the smaller of $`q`$ and the actual number read. This is a stopping time for the queue with the initial messages and all other queues given in advance. Those other queues are independent of this row given the fixed route and under the simulator. The expected **positive part** of the log ratio at that stop, under the real law, is at most

```math
 E_{\rm sim}\!\left[L_{i,q}(\log L_{i,q})_+\right]
 \le A+\sqrt{A/2},\qquad
 A=\sum_{j=0}^{q-1}\frac1{s-j}\le\frac{\alpha}{1-\alpha}.
```

For the first step change measure on the stopped prefix only, then use convexity of $`u(\log u)_+`$ and conditional Jensen. For the second, the expected full log ratio under the real law is at most $`A`$. It is the mutual information between $`Y_i`$ and the first $`q`$ bits. Revealing $`T_i`$ instead only increases it. Given that count and $`j`$ bits, the next bit has probability equal to the remaining fraction of ones. Before conditioning, that fraction has mean half and variance $`1/(4(s-j))`$. Relative entropy to a fair coin is bounded by four times squared displacement from half, giving $`A`$ by the chain rule. The missing negative part is at most TV by $`-u\log u\le1-u`$ on $`[0,1]`$, hence at most $`\sqrt{A/2}`$ by Pinsker.

### Intensive calibration

At most $`B/q`$ rows can exceed $`q`$ selected entries using $`B`$ queries. On those rows even the final log ratio is at most the initial surprise $`S_i=-\log\Pr(Y_i\mid X)`$. Whatever the selection rule, the sum of these surprises is at most

```math
 (B/q)(\log D+t)+\sum_i (S_i-\log D-t)_+ .
```

There are at most $`D`$ possible messages per buyer, so $`\Pr(S_i>\log D+u)\le e^{-u}`$. The second sum has expectation at most $`m e^{-t}`$. Counting light contributions for all rows and adding this intensive bound gives

```math
 c s\le Ks(A+\sqrt{A/2})+(B/q)(\log D+t)+Ks e^{-t}.
```

Choose $`\alpha`$ small, then $`t`$ large, depending only on $`K`$, so the first and last terms together are below $`cs/2`$. This proves the lower bound as $`s`$ grows. Neither the intensive sample nor the light stopping times have to be chosen in advance.

## 2. A concentrated strategy

Fix any true route. Read both ports in every pair for each of the first $`r`$ buyers. Output any route consistent with their messages. It is enough to exclude all routes at distance $`k\ge s/32`$ with probability tending to one exponentially in $`s`$. A fixed rival has $`s-k`$ ports in common. Given all true entries, its other $`k`$ likes per row are fresh independent coins.

For one bit use the decision at price one half. A distant rival has disagreement probability at least a positive constant, uniformly for large $`s`$. Indeed the common count lies within $`\sqrt{s}`$ of its mean with probability at least $`3/4`$ by Chebyshev. Each of the two independent remaining counts of $`k`$ coins has probability bounded away from zero to be above its mean by more than $`\sqrt s`$, and likewise below, by the binomial central limit theorem since $`\sqrt{s/k}\le\sqrt{32}`$. On opposite extremes the decisions differ. A union bound over at most $`2^s`$ rivals now gives the claim for $`r=C s`$ with a sufficient constant. This works for all bounded $`b`$ by using just one bit.

For larger $`b`$ divide the count interval within $`\sqrt s`$ of $`s/2`$ into $`2^b-2`$ equal cells, leaving two tail cells. This is achievable by $`b`$ successive binary comparisons at ordered boundaries divided by $`s`$, with a fixed endpoint convention. A true count is central with probability at least $`3/4`$ up to endpoint conventions (use the bound on displacement **at least** $`\sqrt s`$). With probability at least $`1-e^{-c' r}`$ at least half the rows are central. For an exponential bound in $`s`$ when $`r`$ is sublinear we need a little more care, as below. In a central row, conditional on all the true entries, a given distant candidate matches with probability at most

```math
 \frac{C_1}{\sqrt k}\left(1+\frac{2\sqrt s}{2^b-2}\right)
 \le C_2(1/\sqrt s+2^{-b})
```

by the maximum binomial atom bound from Stirling's formula. For $`b`$ and $`s`$ above fixed constants this is at most $`e^{-c''\log D}`$. Independence of the fresh entries and a union bound suffice with $`r=\lceil C s/\log D\rceil`$ on the central-count event.

The central-count event alone gives total failure probability $`e^{-\Omega(s/\log D)}`$, enough for the risk claim and polynomially many routes. To obtain the stronger exponential-in-$`s`$ claim as well, use the following simple variant. Offer the same grid to **all** $`Ks`$ buyers before calibrating anyone. The public message labels central rows. With probability $`1-e^{-\Omega(s)}`$ at least $`r`$ are central if $`K`$ is sufficiently large. Read the first $`r`$ of those, declaring failure if too few are available. The selection depends only on the true entries. The independent fresh-coin argument is unchanged, now on all $`r`$ rows. Either implementation costs at most $`2sr`$ calibrations. Choose $`K`$ large enough to cover the bounded-bit case too. $`\square`$
