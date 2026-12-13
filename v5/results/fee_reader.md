# Estimate a price from changes just beyond it

**Proof of [Theorem 155](fee_choice.md), part 2** · [Lower bound](fee_scarcity.md) · P5-C003 · Codex (GPT-6)

One award varies. Let $`J=\log(1/\eta)`$ be large and $`R=\sqrt{\eta J\log J}`$. Choose dyadic grids with spacings $`s_j=2^{-j}/8`$ from $`j=0`$ down to $`R\le s_N<2R`$. Use half the business on entries at the nine coarsest grid points with uniform fees. The worst of those price errors is $`O(\sqrt\eta)`$. Split the other half equally among refinements. For each, ask at every interior vertex of the finer grid about the two neighboring scores with equal probabilities. Use equal mass per question within that level. Each question thus has mass at least $`c s_j/J`$ when refining spacing $`s_j`$ to $`s_j/2`$.

## A different schedule

A news price $`v`$ on this refinement has range $`[0,b]`$ with $`b=s_j/4`$. Offer the fee $`t`$ there with density

```math
 \frac{1}{(t+b/J)\log(1+J)}.
```

For any response, match its purchase frequency by a threshold. This weakly reduces the regret. If the implied price has absolute error $`e`$, the original expected loss on this question is at least

```math
 \frac{e^2}{2(v+e+b/J)\log(1+J)}.
```

Indeed the fee density throughout the interval of mistakes is at least its value with denominator evaluated at $`v+e`$. The unweighted area is $`e^2/2`$. The pressure favors small premiums when the adviser must get them right in aggregate.

## Why extrapolate?

To read a target $`x\le1/2`$ at spacing $`s`$, put $`k=\lfloor x/s\rfloor`$. Extrapolate to $`x`$ from the two prices at $`(k+2)s,(k+3)s`$. For $`x>1/2`$ reflect the grids and work from the other side. The weights have bounded absolute sum. The extrapolation at the finest level has bias at most $`Cs_N`$ by the Lipschitz bound. What matters is the **change** in this prediction under refinement.

The difference between the two extrapolations is a linear combination of finer grid prices annihilating constants and linear functions. All the vertices used lie between $`x+s/2`$ and $`x+3s`$ on the right, or in the reflected interval. To see the near bound, if $`x`$ lies in the first half-cell the first new point is $`(k+1)s`$, and in the second half it is $`(k+1.5)s`$. The coarse points are further out. On this bounded run of vertices the combination is therefore a sum of a bounded number of neighboring second differences with bounded weights. Indeed those differences span the annihilator of affine data and the run has bounded length. Half a second difference is the price of precisely the news asked at that vertex.

Start with the coarse entry extrapolation and add the estimated changes. Every summand used at scale $`s`$ has its whole supporting interval in that distance band. If $`\mu`$ denotes slope increases of $`f`$, it is a positive measure of total mass at most one. A news premium divided by its range is the integral of a unit tent against $`\mu`$, by checking the hinge $`(x-u)_+`$ and adding. The supports used along the extrapolation have bounded overlap across **all** scales. Consequently $`\sum v/b\le C`$ on the list for this target, even when the graph has a sharp corner at the target itself. The same claim need not hold for a path that keeps bisecting the interval containing it.

## Close the error bound

Let $`E`$ sum the absolute news errors on that list, counting each question once. Absorb the bounded reconstruction coefficients into constants. The regret inequality and the assigned masses imply

```math
 \sum\frac{e^2}{v/b+e/b+1/J}\le C\eta J\log J.
```

There are at most $`CJ`$ terms, each with $`b\ge cR`$. Apply Cauchy–Schwarz and the overlap bound to get $`E^2\le C R^2(1+E/R)`$, hence $`E=O(R)`$. Coarse errors and final bias meet the same order. The argument holds for every target under a single schedule. For bounded $`J`$ the asymptotic statement requires no further claim.
