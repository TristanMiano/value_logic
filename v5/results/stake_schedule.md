# A rule for allocating each financial stake

**Proof of [Theorem 173](stake_finite.md), choice of weights** · P5-C003 · Codex (GPT-6)

### What an owner would have to pay for narrowing the report

For a service in the ordered optimum write $`p`$ for the gap just before its reported interval and $`q`$ for the one just after, using zero on overlaps. The derivatives of scaled customer loss with respect to removal from the left and from the right are respectively

```math
 A=3Mp^2,\qquad B=3Mq^2.
```

These two prices apply to **every** group in that service. To minimize the convex objective it is necessary and sufficient that every service minimize its own operating cost plus $`A\sum u+B\sum v`$ at these prices. This is just equality of the first-order conditions in the removal variables of [the finite proof](stake_finite.md). Tangent prices in this calculation are distinct from the actual price of a license.

The optimum remaining cost is proportional to entering width. Use backward induction with $`K_{k+1}=0`$ and

```math
 K_j=\min_{a,b\ge0,\ a+b\le R}
 \big\{P(a,b)+Aa+Bb+(1-a-b)K_{j+1}\big\}.
```

Each minimum is a two-variable strictly convex problem. Its full-strength choice of **division** is independent of the suffix cost, since then the coefficient of $`K_{j+1}`$ is fixed. The minimum value is an increasing function of suffix cost. Thus $`K_j`$ increases going backward, by induction from the positive cost of the last job group.

### Why fractional strength occurs at most once

Suppose some group uses $`0<a+b<R`$. On every positive coordinate the partial derivative of $`P`$ plus its price equals $`K_{j+1}`$. Substitution gives

```math
 K_j-K_{j+1}=P-aP_a-bP_b
     =2-a^2-ab-b^2+2a^2b\ge31/16.
```

Over the entire feasible triangle the variation of either partial derivative of $`P`$ is at most $`1/2`$. Indeed $`P_a=-3+2a+b-2ab`$ and $`P_b=-1+a+2b-a^2`$. In every earlier group the derivative on a previously positive coordinate is therefore strictly negative wherever strength remains available. Those groups must be full. Once a group chooses zero, the same zero satisfies the first-order conditions at every smaller suffix cost, hence at each later group. This proves the asserted order.

### First departure from the cheapest schedule

Set all services at $`a=R,b=0`$. Only the first service in sorted order has a positive preceding gap, $`h=1-(1-R)^k`$. All following gaps are zero. For that first service the tangent prices are $`A=3Mh^2,B=0`$. In the backward recursion at $`(R,0)`$, moving weight to the second link has derivative $`27/16-A`$ per unit moved. Simply decreasing the total weight on the first link has derivative $`5/2-A+K_{j+1}`$. These directions generate the feasible cone. The other services have both prices zero. Hence the cheapest schedule minimizes the convex bound exactly when $`A\le27/16`$. Above this threshold even a small shift by the first owner improves the true objective because the bound was exact at the original schedule.

For comparison, when there is only one service with **fixed** full strength, its total scaled cost is

```math
 h C(c)+M h^3[c^3+(1-c)^3]
```

after optimizing all divisions at a common average $`c`$ by the [operating calculation](stake_market_cost.md). Its threshold agrees with that above. Fixing strength is unnecessary for the threshold, but can be very costly for high demand. With $`k,m`$ fixed and $`M`$ increasing, one fully unshared service can pass the entire number perfectly at bounded operating cost. Therefore optimal **total uncovered gap length** tends to zero, by the bounded sum of $`M`$ times cubed gaps with only $`m+1`$ gaps. At fixed finite length the market can buy graded information back. Sending length to infinity first gives the [different limiting tradeoff](stake_market.md).
