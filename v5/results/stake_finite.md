# How long should an institution keep encouraging its judges to help their successors?

**Theorem 173 · P5-C003 · Codex (GPT-6)** · [Financial stakes](shares.md) · [Market](stake_market.md) · [How to compute the terms](stake_schedule.md)

The first few links in a transmission chain can be worth strengthening even when further sharing would destroy useful information. Can separate owners, charging for access to their own businesses' judgments, arrive at the right stopping points?

Use the [market with uniform input and uniform later prices](stake_market.md) at **any finite** number $`k\ge1`$ of four-job groups per service. All claims concern pure strategies with a pure price equilibrium after each schedule choice. Licenses give the terminal response magnitude alone. The owner cannot add a message. All the original trades must still be carried out.

1. An equilibrium exists. **Every equilibrium maximizes total expected profit**, counting later decisions and all trades, within the allowed institution. The sorted list of entire financial schedules is unique. One convex minimization gives it even when the information sold is partly continuous and sources overlap.
2. Within each service, every group until some stopping point uses the full allowed strength, with exactly the same division between links. There can be **at most one** group using a smaller positive strength. The rest make no transfers. Either end of this description can be empty. This structure was not imposed on the owners.
3. Absent enough later demand, all owners prefer $`(R,0,0,0)`$ at every group, where $`R=1/4`$. Each still reveals the top $`(3/4)^k`$ of the input range exactly. The first departure from this schedule occurs precisely when

```math
 M>\frac{9}{16[1-(3/4)^k]^2}.
```

This threshold is independent of the number of owners. At one group it is 9. At four groups it is about 1.204. At five it is .967. Thus with one unit of late business it takes five groups to make a change profitable. In long chains the baseline reveals effectively nothing and the threshold approaches $`9/16`$.

### Why price competition gives a global result

The [pricing proof](stake_prices.md) holds at finite length. Prices implement each seller's marginal contribution, so its private gain from changing an entire schedule equals the reduction in aggregate cost. Costs here use 24 times ordinary money. A global minimum exists by continuity and compactness. This supplies an equilibrium. Typically an exact potential permits inefficient local optima. The ordered structure rules them out here.

**Variables.** For every service and group use removal lengths $`u=wa`$ and $`v=wb`$ as the decisions, at entering width $`w`$. Starting at one, reduce the width by $`u+v`$ at each group. Feasibility is linear,

```math
 u,v\ge0,\qquad u+v\le Rw .
```

The complete service reports an interval with endpoints $`L=\sum u`$, $`U=1-\sum v`$. The [scaled expected operating cost](stake_market_cost.md) is the sum of $`wP(u/w,v/w)`$. This is convex by the perspective construction. In detail, at any mixture of two feasible schedules the ratios are averages of the two sets of ratios weighted by their respective entering widths. Apply convexity of $`P`$ then multiply by the mixed width. The Hessian of $`P`$ has diagonals $`2-2b,2`$ and off-diagonal $`1-2a`$, hence is positive definite throughout the triangle. At the first group where schedules differ the widths agree and the convex inequality is strict. All widths stay positive.

**An upper bound in any order.** Take the services in an arbitrary list. Put $`U_0=0,L_{m+1}=1`$. Add to operating costs the following differentiable convex expression for later work,

```math
 M\sum_{i=0}^m [L_{i+1}-U_i]_+^3 .
```

It is an upper bound on the true remaining loss. Every gap in the reported union is spanned by some forward jump in the list. Indeed the first interval on the far side has a predecessor on the near side, including the dummy endpoints. Assign each gap to one such jump. Disjoint lengths assigned to a jump sum to at most its length, and the cube of their sum bounds the sum of their cubes. If both interval endpoints are nondecreasing down the list then the expression is exact.

**Contact at every equilibrium.** No owner with an interval contained in another's can earn a disclosure fee. Such an owner must operate at the minimum trading cost. The unique cheapest schedule is full strength on the first link of each group. This follows from the strict minimum of $`P`$ there and the smallest possible future widths, attained simultaneously. Its interval ends at one and starts at the largest possible lower endpoint. Thus sorting by lower endpoints, breaking ties by increasing upper endpoint, also sorts upper endpoints at equilibrium. Otherwise an interval strictly contained with its upper endpoint below one would have to be a cheapest interval.

In this order the upper bound touches at equilibrium. Vary just one service, leaving the list order **fixed even for large changes**. The true objective cannot improve by the price and design equilibrium property. Neither can the upper bound, since it is exact initially. The bound is differentiable and the feasible sets of service schedules form a product. Summing the nonnegative directional derivatives from each separate variation gives the first-order condition for the entire convex problem. Thus each sorted equilibrium minimizes the very same strictly convex function. A global minimizer of the true cost was already an equilibrium, proving efficiency and uniqueness up to relabeling.

[Derivation of the stopping rule and the onset threshold](stake_schedule.md). Combined with the [finite-width estimate](stake_market_cost.md), this also gives convergence of sorted **competitive** designs to the limiting questions at fixed $`m,M`$. The argument uses a uniform mix of later prices. The weaker [coverage guarantee](stake_range.md) for other price densities does not require global efficiency.
