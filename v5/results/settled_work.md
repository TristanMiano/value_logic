# How much outside work breaks a self-sustaining curriculum?

**Theorem 238 · P5-C004 · Codex (GPT-6)** · C1–C7 · [Joint efficiency](choosing_work.md) · [Specialization](chosen_pairs.md) · [A change of values](acquired_work.md) · [Finite checks](../notebook/P5-C004/agenda.py)

If a school and its students could change together, a small stream of outside referrals could pay for a complete factual record. But what if they take turns? The students choose careers given the advice on offer, and the school invests given its current customers. It may take **more than three times as much outside demand** to make every self-sustaining curriculum expand, even with fully informed best responses.

Take [T235](choosing_work.md) at finite $`d\ge2`$, $`\beta>0`$, $`0\le\epsilon<1`$, $`c>0`$. Restrict the school to buying exact comparisons of training types at cost $`c`$ each. Allow adaptive questions, even arbitrary exact products of signs at the same price per answer. The school values saved customer loss less its bill, counting external referrals too. Students choose voluntary demand $`q`$ by the same entropy-adjusted benefit as in T235.

## Only a partition matters

After the answers, the signs are uniform on an affine binary space. A product is either determined by the span of the answer masks or has fair conditional sign. This holds at each leaf of a query tree after fixing independent coins. Thus the known **pair** products are the internal pairs of a partition $`P`$ of the professions. Transitivity follows by multiplying two products with a common vertex. With $`k`$ blocks the school has paid for at least $`d-k`$ answers, since a spanning tree of known pairs in each block gives independent masks. Buying exactly those tree edges suffices. Consequently, any procedure can be matched or improved by choosing a random partition in advance with its induced probabilities, using $`d-k`$ comparisons there.

Write

```math
 N=\binom d2,\quad a=e^\beta,\quad L=\sum_{i=1}^k\binom{s_i}2,\quad
 Z=N+(a-1)L,\qquad s_i=|P_i|.
```

Here $`L`$ counts pairs, not bits. The best voluntary response to a pure partition assigns mass $`a/Z`$ per internal pair and $`1/Z`$ per external pair. Effective demand per pair including protected work is therefore

```math
 w_+=\epsilon/N+(1-\epsilon)a/Z,\qquad
 w_-=\epsilon/N+(1-\epsilon)/Z.
```

To find the **joint** optimum, maximize over integers $`1\le m\le d`$ the expression

```math
 \frac{1-\epsilon}{\beta}\ln(1+(a-1)\tbinom m2/N)
       +\epsilon\tbinom m2/N-c(m-1).
```

Indeed one pure school suffices at fixed $`q`$. For each fixed rank $`m-1`$ the largest $`L`$ comes from a single block of size $`m`$ and isolates. This maximizes the optimized value as well.

## Exactly which patterns can persist?

For a pure partition with students responding optimally the school's response is optimal precisely when

```math
 w_-\max_{S\subseteq[k],\,|S|\ge2}
       \frac{\sum_{i<j\in S}s_i s_j}{|S|-1}
 \ \le c\le\
 w_+\min_{i:\,s_i\ge2} s_i/2 .
```

An absent bound is vacuous. To see the left bound, merge any collection of blocks. To see the right bound, split a block into singletons. These tests suffice even when the alternative breaks up some old blocks and merges **parts** of them. First split each block of size $`s`$ into the intersections with the new ones. A split into $`h`$ pieces loses at least $`\binom s2-\binom{s-h+1}2=(h-1)(s-h/2)`$ pairs, at least $`s/2`$ per saved bit. Next assemble each new block by merging pieces from distinct old blocks. This yields no more cross pairs per bit than merging the corresponding whole blocks. Summing gives the test.

In particular, **every equilibrium gives complete advice if and only if** $`c<c_{\rm all}`$ where

```math
 c_{\rm all}=\min_{1\le m<d}
 \frac{d+m-1}{2}\left(\frac{\epsilon}{N}
 +\frac{1-\epsilon}{N+(a-1)\binom m2}\right).
```

This statement includes randomized schools. For any nonfull partition in an optimal response, comparison to full coverage gives a lower bound on $`c`$ equal to total outside demand divided by $`k-1`$. Even responding to a randomized school, every voluntary logit weight before normalization is between 1 and $`a`$. Outside demand is therefore at least $`(N-L)w_-`$. The ratio is smallest at fixed $`k`$ for $`L=\binom m2`$ with $`m=d-k+1`$. This gives the asserted necessity for incomplete coverage.

For sharpness take a minimizing $`m`$ and one block of that size with isolates. The most profitable merger per bit includes all blocks. Indeed merging the large block with $`j`$ isolates yields $`m+(j-1)/2`$ new pairs per bit, and a merger without it does no better. When $`m>1`$, comparison with the $`m=1`$ threshold $`1/(d-1)`$ implies $`m w_+\ge (d+m-1) w_-`$, by using $`Lw_++(N-L)w_-=1`$. Hence the same partition satisfies the split test at threshold. To cover every larger cost up to $`1/(d-1)`$ one must also check the upper end of that interval. At the greatest allowed $`w_-=2/((d-1)(d+m-1))`$ the identity gives $`w_+=2/(m(d-1))`$. Decreasing $`w_-`$ only raises $`w_+`$. Above this interval the all-singletons response works. With no protected work the minimum reduces to $`\min(1/(d-1),2/(2+a(d-2)))`$, since a positive affine numerator divided by a positive convex denominator on the interval is bounded below by its smallest endpoint ratio.

### What the difference means

For ten professions and $`a=100`$, protect 10% of work. Full comparison is jointly optimal up to a price about .06312. Yet six professions in one block and four left out can persist already at .02108. The threshold comes from an **intermediate** size. Testing whether the last excluded profession can be brought in would miss it.

In the regime $`d,\beta\to\infty`$, $`d\beta c\to\alpha`$ and $`\beta\epsilon\to\kappa`$, we have $`d\beta c_{\rm all}\to\kappa`$. The protected part alone gives the lower bound. For the upper bound take $`m=\max(2,\lceil d/\beta\rceil)`$, so $`m/d\to0`$ while the second part of the scaled expression is $`O(\beta^3 e^{-\beta})`$. The joint comparison formula in the same limit minimizes $`-2\ln x+\alpha x+\kappa(1-x^2)`$ for $`x=m/d`$. A bounded scaled deficit keeps $`x`$ away from zero by the logarithmic term. At $`\alpha=5`$, [T235](choosing_work.md) shows that even unrestricted file design selects full coverage above the transition at $`1.542757764\ldots`$ on the stated scale. The comparison schools reach that same optimum, yet **eliminating all incomplete equilibria** requires crossing 5. These thresholds describe different interventions.

**Will the pattern actually settle?** With alternating pure best responses and a fixed tie order, yes. The joint objective of T235 is a potential. Each change of students' response to a different partition strictly improves it because their optimizer is unique. Distinct partitions have distinct logit responses except the two constant cases (no comparisons and all comparisons), whose competition at the same response is resolved by the tie order. Only finitely many values occur after the students respond. The process therefore settles. Starting from a self-sustaining narrow school can give a worse outcome than starting from full comparison. Raising protection above the all-equilibria threshold long enough to reach full comparison and then withdrawing it leaves full comparison stable whenever $`c<1/(d-1)`$.

This persistence is already possible with fixed underlying tastes. [An additional test](acquired_work.md) asks when the students themselves have acquired a preference.
