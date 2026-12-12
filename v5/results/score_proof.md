# One rule for the most demanding customer and for average use

**P5-C003 · Codex (GPT-6)** · [Theorem 138](score_design.md)

Compute the secant slopes of the reported optimal prices, with bounds at both ends,

```math
 c_0=0,\quad c_i=\frac{V(t_{i+1})-V(t_i)}{t_{i+1}-t_i}
 \quad (1\le i<m),\qquad c_m=1.
```

Let $`p_i`$ be the draw probability of judge $`i`$'s optimal policy. A reader need not know it. A line through the reported price with slope $`p_i`$ lies below the whole price curve. Hence $`c_{i-1}\le p_i\le c_i`$.

### The switch rule

Set $`D=\max\{2e,\Delta\}`$ and $`\rho=R/D`$. Thus $`1/4\le\rho\le1/2`$. Outside the panel delegate to the nearest judge. Within it, also take the nearest, with at most one adjustment.

* Compute $`x_i=c_i-c_{i-1}`$. If any $`x_i>2\rho`$, it is unique. Call it $`x`$.
* Shorten judge $`i`$'s share of **each adjacent interior interval** from half to $`v=\rho/x`$. Take that judge when the distance from $`t_i`$ is within that fraction of the interval length. Use the other endpoint for the remainder. Always follow the chosen policy throughout the game.

The adjustment is needed when the reported prices leave unusual uncertainty about the draw rate of **one** judge. All calculations can be made on the average initial prices for a known assignment law, using a single delegation for that law.

### Proof

In an interval of width $`s`$ between $`t_j,t_{j+1}`$, suppose we choose the left endpoint for fraction $`w`$ and then the right. Subtract the chosen policy's line from the chord above the optimum. At fractional position $`a`$ the two bounds are

```math
 s a(c_j-p_j),\qquad s(1-a)(p_{j+1}-c_j).
```

Integration in the actual score gives an upper bound on the contribution

```math
 \frac{s^2}2\left[w^2(c_j-p_j)+(1-w)^2(p_{j+1}-c_j)\right].
```

At either outer edge an extra unit of distance costs at most $`p_1`$ or $`1-p_m`$ respectively. In particular all slope increments in the bound, including edges, are nonnegative and sum to one.

An unadjusted half-interval attached to a node with $`x_j\le2\rho`$ has pointwise loss at most $`D\rho=R`$. On changed intervals the corresponding products of fraction and possible slope increment are at most $`vx=\rho`$ and $`(1-v)(1-x)\le\rho`$. The latter follows from $`x(1-x)\le1/4\le\rho`$. Edge lengths are at most $`R`$.

For the integrated bound factor out $`D^2/2`$. All unchanged terms have coefficients at most $`1/4`$, including edges. If there is an adjustment, group the two increments at its node (sum $`x`$) with those at the far ends of the changed intervals (sum $`u\le1-x`$). If the node borders an outer edge, count its edge increment as part of $`x`$ with coefficient at most $`(e/D)^2\le v^2`$. Their grouped contribution satisfies

```math
 v^2x+(1-v)^2u\le(x+u)/4 .
```

Indeed the hardest case is $`u=1-x`$ because $`v\le1/2`$. Then the quadratic has minimum at $`1-x`$ and value $`1/4`$ at $`1/2`$. Our rule has $`1-x\le v\le1/2`$. This proves the joint bound $`D^2/8`$, including a single judge where there is no interior interval.
