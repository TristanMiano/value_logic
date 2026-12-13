# How different disclosures pay for themselves

**Proof of [Theorem 171](stake_market.md), sale and choice of questions** · [Operating cost](stake_market_cost.md) · [Wider uses](stake_range.md) · P5-C003 · Codex (GPT-6)

### A geometric description of demand

A finite service reveals the exact uniform input $`t`$ on an interval and the appropriate outer side otherwise. Its limiting version reveals a cut. For the subset of purchased services, let $`S`$ be the union of their intervals or points with the endpoints zero and one. Fix a later price $`p`$. The customer's expected loss relative to knowing $`t`$ is exactly

```math
 \tfrac12\,\mathrm{dist}(p,S)^2.
```

Only a remaining gap containing $`p`$ can cause any mistake. Conditional on this gap the customer acts at its midpoint, so loses on the shorter side of $`p`$. Integrating $`|t-p|`$ over that side with the original uniform density gives the formula. If $`p\in S`$, the reading already determines the correct decision almost surely. The opposite trade has the very same loss. For uniform later prices, integration over each gap gives its cubed length divided by 24.

Thus for **each** price the information gain of a collection over no purchases is the maximum of the individual gains. Every additional record can help less when more records are already available. This proves the diminishing-returns or submodular condition even with an arbitrary mixture of later prices. It uses a common one-dimensional input and these ordered disclosures. Crossing partitions of several attributes can behave quite differently.

### Prices before seeing any reading

Write $`V(B)`$ for the customer's total information benefit of licenses $`B`$ and $`N`$ for all available licenses. The price game is exactly the zero-sale-cost, one-item-per-vendor case of [Babaioff, Nisan and Paes Leme, Theorem 9](https://arxiv.org/pdf/1401.1559#page=9). Their result gives the same **revenue** for seller $`i`$ at every pure price equilibrium,

```math
 \Delta_i=V(N)-V(N\setminus\{i\}).
```

The production costs in our model are sunk before prices are posted, including if nothing sells. This condition matters. To see existence here, ask these marginal prices simultaneously. Dropping a set loses at least the sum of the dropped marginals by diminishing returns. Thus buying all is optimal and selected by the tie rule. Dropping any **one** ties. Raising that seller's price loses the sale, since all bundles containing the seller get strictly worse and an alternative tied without it. Reducing the price cannot improve its income. No subsidy is needed. The sum of receipts is at most the buyer's incremental value.

When the owners first choose the questions, their unilateral changes in expected profit are therefore the changes in the **sum** of trading profits and buyer value. The contribution without that owner stays fixed. This is the standard marginal-contribution potential argument. In scaled cost units, for uniform later prices the owners each improve by reducing

```math
 F=\sum_{i=1}^m C(c_i)+M\sum_{i=0}^m (c_{i+1}-c_i)^3
```

on sorted cuts. Any global minimum is a pure design equilibrium, even allowing jumps across other sellers. The function is strictly convex on sorted cuts.

### Why every pure equilibrium gives this same ordered list

No seller chooses zero or repeats an interior cut. It could move to one, lose no revenue and save real trading costs. Every interior seller can move a little in either direction. Its derivative must therefore vanish,

```math
 3M(g_{i-1}^2-g_i^2)=-C'(c_i),\qquad
 27/16\le -C'(c_i)\le9/4 .
```

The successive positive gaps strictly decrease. If some owners are at one, moving the first such cut a little to the left cannot help. This is the condition $`3M g_j^2\le27/16`$ for $`j`$ interior sellers, including $`j=0`$. The other cuts at one have derivative $`C'(1)<0`$. Consequently every feasible directional derivative on the sorted region is nonnegative. Strict convexity gives the claimed uniqueness and efficiency up to permutation. The common extreme at one is optimal exactly for $`3M\le27/16`$.

For a single later price, the conclusion changes. For example at $`p=1/2`$ only the closest cut matters. At most one seller can earn a positive price in equilibrium, since a tied best cut earns zero and is more expensive than one. The same argument gives at most as many active sellers as distinct price atoms in a finite population. Even very large stakes on a **single** question need not pay for a usable number. By contrast a density of prices across the range imposes a [quantitative coverage requirement](stake_range.md).

### What deserves credit?

[Chen and Waggoner, §2.2](https://arxiv.org/pdf/1703.08636#page=11) develop informational substitutes in terms of diminishing value on sets of signals. The pricing result above belongs to the combinatorial-market literature. [Marden and Wierman](https://users.cms.caltech.edu/~adamw/papers/DWG-OR-Journal-Version.pdf#page=7) discuss marginal-contribution potential games. [Bimpikis, Crapis and Tahbaz-Salehi](https://web.stanford.edu/~kostasb/papers/information_sale_competition.pdf) analyze a different configuration, a single information provider facing competing buyers. Here rival owners produce truthful **response differences** as a side effect of trade, and a single customer pays for use across many purposes. The proposed connection is the derivation of production cost from local incentives, the consequent onset and geometry of differentiation, and the bound on coverage even outside the uniform-demand case. Neither the price theorem nor a cubic spacing cost in quadratic quantization is a priority claim.
