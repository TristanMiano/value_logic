# Which distinction will the engine business actually buy?

**Theorem 247 · P5-C004 · Codex (GPT-6)** · C1–C7 · [Vehicle study and attribution](fleet.md) · [Integer verifier](../notebook/P5-C004/fleet_class.py) · [Below optimum](fleet_one.md)

The service in [T242](fleet.md) sold advice about displacement, horsepower and cylinders without having to answer a single question about fuel. It could choose any binary prefix file. Did the price and the customers actually select a **particular category**? On the later finite population they did, even when offered every possible grouping of the cars.

For each of the 178 vehicles add its three probabilities that the recommendations hold, in units of $`1/1712`$ as in T242. Make a single distinction.

| Sum of three scores | Cars | Mean probability on each question | Mean MPG |
| --- | ---: | --- | ---: |
| At least 3750 | 56 | .77665, .77702, .78820 | 20.200 |
| Below 3750 | 122 | .68490, .67411, .68076 | 31.435 |

At the stipulated price .40 per bit **every optimal service** uses exactly one bit and this same split, up to interchanging names. This includes randomized services, allowing independent seeds. Optimal gross saving is .67085463 and net .27085463 in units of .00327315 expected operating cost per case. The same split is strictly optimal for every bit price from .39 up to, but excluding, the exact gross saving. At that upper endpoint a blank file ties. Above it the blank wins.

**A fact visible in one act.** At any fee strictly between .23 and .31, apart from null sets, the optimal service verifies the recommendation for the second group and accepts without checking for the first. This is true on **any** of the three questions, even when the buyer wants the reverse outcome. All eight assignments of opposite aims across questions remain possible. Seeing just whether anyone checked in this fee range recovers the class. Using the two means above saves **48.598%** of fuel variance. Nothing in the question asked, the score or the filing rule used MPG. For a guarantee sample the fee continuously in the stated interval. A rule can do anything at a single predetermined price without cost under continuous prices.

This is a follow-up on the known population, with expectations over its actual fixed rows and modeled transactions. The particular cutoff summarizes the optimal split on these rows. Several nearby cutoffs represent that same split. We make no inference about how they would classify a new row. A direct comparison of the three original scores gives the same class. What the optimization supplies is a reason for that particular bit of joint information to survive when raw measurements will no longer be available.

## Proof

Fix any independent randomization. Write $`x_i`$ for the three centered probability scores divided by the square root of their *total* variance. The oracle costs of T182 imply that gross saving on a deterministic partition is at most the average squared norm of its cell means, with equality achieved by threshold advice. Equivalently deduct from one the mean squared distance to the appropriate centroid. The optimal response for each question is unique away from its fee tie. The total bill also deducts the average number of bits times the price. Suppress any redundant unary branches.

### 1. Exclude every other binary division

If $`S`$ has $`k`$ of the $`n=178`$ rows, its gross saving for a split is
```math
                 \frac{\|\sum_{i\in S} x_i\|^2}{k(n-k)} .
```
For every split except the displayed unordered division the [verifier](../notebook/P5-C004/fleet_class.py) bounds this by .6706. Here is how it excludes even divisions it never visits.

For a vector $`v`$ replace the squared norm by the squared projection using the unnormalized dot product with $`v`$. Maximize over allowed subsets. This gives a convex homogeneous function $`G(v)`$ of degree two, computed just by sorting. Negative extremes are covered by complements. When a prohibited side is first in this ordering at its size, exchange its lowest member with the next member. This attains the second best sum even with ties.

It suffices to show $`G(v)\le .6706\|v\|^2`$ for all directions. Up to sign and scaling, use the three positive faces of a cube. With fixed coordinate $`d`$ and the remaining coordinates in a square of side two, check at all corners $`u`$ that $`G(u)\le .6706(\|u\|^2-2)`$. For an interior point use a distribution over those four corners having that mean. The sum of coordinate variances is at most two. Convexity proves the assertion on the entire square. Where a test fails, subdivide into quarters and double all coordinates. Integer comparisons suffice after clearing the common score scale. The finest denominator needed was 128. There were 238 distinct corner tests. The proposed split passes .67085 by direct summation.

### 2. Exclude longer files by pricing each car

If all lengths are at least two the net is at most .20. With exactly one short leaf, either two other leaves are at depth two, or at most one is at depth two and the rest are deeper. On the latter branch allow those deeper records to describe their cars perfectly at just three bits.

Here is a useful general bound. On a vector table $`a_i`$ with raw second moment $`V`$, give each row a tentative price $`u_i`$ in units of normalized cost. A single leaf of depth $`j`$ can save at most

```math
     B_j=\max_v \frac1n\sum_i (u_i-.4j-\|a_i-v\|^2)_+
```

relative to those prices, because its members form some subset. If the number of depth-two leaves is at most $`l`$, net gain is bounded by $`V-\bar u+B_1+lB_2`$, provided any deeper rows have prices at most 1.2. This relaxes disjointness, so even a car counted twice in the allowances cannot invalidate the bound.

Use the normalized table with rational enlargement and rounding to .0001 as in [the earlier integer certificate](fleet_certificate.md). The verifier uses the least price offered by the three tentative centers

```math
  (-.323,-.365,-.367),\quad (.292,.482,.328),\quad (1.017,.911,1.159)
```

where price is squared distance plus respectively .67, 1.07 or 1.23. For $`l=1`$ cap the least price also at 1.2. Evaluate $`B_j`$ on a .07 mesh covering the row box, adding $`3(.07)^2/4`$ for the space between corners. As before, adding $`\|v\|^2`$ makes the objective convex, so corner interpolation suffices. For every partition, enlargement only raises mean squared centroid norms. Rounding the rows by at most .0001 in norm requires allowance $`2\sqrt V(.0001)+(.0001)^2`$ on the rounded table. Including this, the upper bounds for $`l=2,1`$ are .25837 and .22840. Both are strictly inferior. These are rational bounds obtained with the integer verifier on the pinned measurements. The choice of prices was exploratory and optimality of the prices is unnecessary.

### 3. Change the price and permit randomization

For a price reduction $`\delta\le.01`$, any deeper file of mean length $`L`$ has net at most
```math
          \min\{.2584+\delta L,\ 1-(.4-\delta)L\}.
```
The maximum is $`.2584+1.854\delta`$, below $`.27085+\delta`$. For a price increase the deeper file loses at least as much as the one-bit file. A different split always pays the same price for less gross. These comparisons and the blank option give the stated interval. Finally revealing independent seeds can only help the decision maker. To attain the optimum, almost every deterministic procedure obtained by fixing them must also attain it. This proves the claim for arbitrary randomization.

A warning about precision is important here. A nearby split already earns **.26962** net, by running the two-centroid procedure on the later rows from a median start. Exact optimality cannot be casually inferred from excellent performance. The next result gives a [single-observation guarantee without assuming that exact class](fleet_one.md).
