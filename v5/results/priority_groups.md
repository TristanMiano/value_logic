# Is opposition necessary, or would different specialties do?

**Theorem 181 · P5-C003 · Codex (GPT-6)** · [Opposite returns](opposing_prices.md) · [Linear game](cell_priorities.md)

Two perfectly opposed interests stabilize a calculation that two copies of the same interest leave fragile. Here is a stronger alternative to deliberate opposition. Let all judges value **more** of the same resource, but each have a side business making certain items especially important to them. Ask each for prices on the **other** items.

Use the exact linear fixed-horizon model of T180, with unknown common rates $`0\le w_i\le1`$, $`n\ge3`$ items and a separate unknown common offset for each judge's report. Judge $`j`$ values item $`i`$ at $`w_i+d_{ij}`$. For a known set $`A_j`$ of size at most $`\lfloor n/2\rfloor+1`$, let the side benefit be zero within it and one outside. All items remain playable, but we only get that judge's optimized opening prices on $`A_j`$. The errors have oscillation at most $`\delta`$ per judge. An arbitrarily small extra bonus outside the set would make the separation strict. Ties at the boundary cause no problem.

### Two coordinated specialties

Partition all but one item as evenly as possible. Give each judge one part and the leftover item in common. Then **$`n+1`$ prices suffice** to recover the resource rates up to a common level with oscillation error at most $`2\delta`$. By comparison, two copies of the ordinary full report cost $`2n`$ prices and have worst local amplification $`(n-1)/2`$ at horizons of at least three turns.

The group occupies the bottom ranks. Sort its own reports, divide the successive gaps by $`\lambda_r`$ at those same ranks in the **full** game, and set the reconstructed common item's value to zero. The smallest multiplier used is at least one. Indeed $`r\le\lfloor n/2\rfloor`$ gives $`n-r\ge(n-1)/2`$, so the [lower-half lemma](opposing_prices.md) applies. The summation argument of T179 therefore bounds error on any within-group difference by $`\delta`$, even through rank changes. A cross-group difference uses two such calculations through the common item.

The count is minimal for two nonempty fixed lists of scalar opening prices with **separate arbitrary offsets**, even before requiring stability. At a generic interior vector where the two priority orders are strict, both lists are locally affine by the adjacent-gap formula. Removing offsets leaves at most the number of prices minus two scalar equations. Fewer than $`n-1`$ such equations admit a nonconstant null direction, along which small changes preserve both orders and all the observations after adjusting the offsets. This count assumes fixed, known additive interests and no information in the choice of which prices arrive.

**Cost of the intervention.** The interest differences matter. If both same-sign judges have side benefits of range strictly less than one, put the same two items sufficiently close to one, all others sufficiently close to zero. Take generic interior values so that all orders remain fixed under a small perturbation. The same two items occupy the top two positions for both judges. Change one a little without changing any order. If the changed item ranks highest for both, only the top gap changes. Even if their order differs across lists, changing the **difference** alone can affect the gap just below these two as well. Both multipliers are small for sufficiently long horizons. In detail, with at least five turns and $`m=n-1\ge4`$, the next-to-top multiplier is $`4/m`$ by the recurrence in T180. Varying one of the top two by $`s`$ thus changes each full price vector by at most $`(2+4)|s|/m`$ in oscillation. Two sufficiently close worlds can still be hard to distinguish, even with every price. This is a local conditioning statement. For a fixed finite fee range the cost of a large side bonus must also be counted in constructing the markets.

### Independently formed specialties

Suppose each set is independently uniform among subsets of size $`l=\lfloor n/2\rfloor`$. This is a model of pre-existing interests, independent of the resource amounts. Draw $`k`$ judges. Write $`q=1-l/n`$ and $`\mu=nq^k`$. Then

* with probability at least $`1-\mu-\binom{k}{2}\binom{n-l}{l}/\binom{n}{l}`$ the judgments admit a decoder with error at most $`4\delta`$ for **every** rate vector,
* with probability at least $`\mu/(1+\mu)`$ even exact judgments fail to identify all rate differences.

For the first statement, a union bound pays for a missed item and for any two sets being disjoint. On the remaining event each item can be compared to a reference by at most two within-list differences. Each estimate therefore has absolute error at most $`2\delta`$ relative to the reference, giving the claimed oscillation bound.

For the second, let $`Z`$ count missed items. The chance of skipping two specified items in a single draw is $`(n-l)(n-l-1)/(n(n-1))\le q^2`$. Thus $`E Z^2\le\mu+\mu^2`$, and Cauchy–Schwarz gives the probability bound. A missed item's rate never enters any observed within-list price difference by the rank formula. Each list's level is free to shift.

Consequently at $`k`$ equal to $`(1+\epsilon)\log_2 n`$ rounded up, stable recovery holds with probability tending to one for any fixed $`\epsilon>0`$. At $`(1-\epsilon)\log_2 n`$ rounded down for $`0<\epsilon<1`$, identification fails with probability tending to one. The intersection term decays exponentially in $`n`$ apart from polynomial factors. Additional judges can always be ignored.

This uses familiar coverage and rank arguments. What makes coverage sufficient is that the marks on a local list are **values of optimized actions in a game involving every other item**. Their differences nevertheless price just the local distinctions, and at a scale that survives growing games. The diversity can come from two deliberately chosen specialties or from many independently drawn ones. The assumption that a judge supplies accurate prices on unattractive moves still needs a reason, such as the conditional markets of T180.

### Exactly which records suffice?

Join two items by an edge if some judge reports on both. For the given institutions **connectivity is necessary and sufficient** for exact identification up to a common additive constant over the whole rate cube. Within-group inversion supplies every edge difference. Sum along a path. Conversely, at any interior vector one may add different sufficiently small constants to different connected components. The within-list order and all local price differences are unchanged, and each list's separate offset absorbs its change of level. This also covers completely unobserved items.

For a connected graph with shortest-path distances, choosing a reference with smallest maximum distance $`r`$ gives oscillation error at most $`2r\delta`$ by the same path calculation. A buyer can inspect the graph **before** paying to elicit the prices. This general test can succeed even if some pairs of judges have disjoint specialties.

**The distance cost is real.** Let $`D`$ be the graph diameter. At tolerance $`\delta`$ the optimal worst-case oscillation error lies between

```math
 \tfrac12\min(1,D\delta)
 \quad\text{and}\quad \min(1,2r\delta).
```

The additional upper bound comes from always returning a constant. For the lower, start at an endpoint of a longest shortest path and compare two possible resource maps. One is identically zero. The other is distance from that endpoint times $`s=\min(\delta,1/D)`$. Each group is a clique, so its rates differ by at most $`s`$ on the second map. Adjacent price gaps are these gaps times numbers at most two. Thus the list has price spread at most $`2s`$ on the second map and zero on the first, even with ties at the boundary. Midpoint reports work in both worlds within tolerance. Their rate maps differ by $`Ds`$ in oscillation, proving the claim by the triangle inequality. Since $`r\le D`$, the order is sharp for every connected incidence pattern, including long chains of overlapping interests.
