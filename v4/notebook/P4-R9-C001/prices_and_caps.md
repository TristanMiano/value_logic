# When all resource prices agree but a common budget selects one end

A red holder and a blue holder can each choose among technologies for making a distinct final experience. For each color take a nonempty finite set $F$ of nonnegative input vectors. A common market posting nonnegative prices $p$ charges the minimum unit cost $C_F(p)=\min_{a\in F}p\cdot a$. Agents can substitute means in response to changing prices. Which physical opportunities have to match for their two ends to remain equally affordable?

Normalize prices to sum to one. The greatest signed advantage of red over blue in procurement cost is

```math
\max_p (C_B(p)-C_R(p))
=\max_{a\in F_R}\min_{x\in\mathrm{conv} F_B}\max_i (x_i-a_i).
```

For each red route $a$, the blue opponent may mix routes in calculating its linear price. Apply the finite minimax theorem between the analyst choosing one of the input prices and the blue opponent choosing a route. Maximizing over red's route gives the expression. Thus equality for **every** price is equivalent to equality of the convex hulls enlarged by freely disposable inputs: every red route is weakly dominated in all inputs by a blue mixture and conversely. This is the finite case of established production duality. W9 uses it to ask whether a difference of final ends leaves active instrumental incentives for cost minimization intact. The formula also prices approximate equality on a bounded price budget. [McFadden on cost and production duality](https://eml.berkeley.edu/~webfac/card/e250a_f15/mcfadden-duality.pdf)

A workshop can make red using either $(1,3)$ or $(3,1)$ units of two inputs. Blue has these two routes and $(2,2)$. For every linear price one of the two extreme routes is at least as cheap as their midpoint. With hard capacities $(2,2)$ and a **single indivisible** product, only blue is available. With $n$ products and capacity $(2n,2n)$, red is feasible exactly for even $n$: equal numbers of each route exhaust both resources; for odd $n$ either the first or second input exceeds capacity. Blue is feasible for every $n$. If arbitrary single-project capacity tests are allowed, equality of attainable opportunities requires equality of the *unconvexified*, upward-closed route sets. Pooling or divisibility changes which sense of arbitrariness is relevant. [Exact capacity checks](patterns.py)

Even zero price gaps at all the single-resource tests can conceal material exposure. Let both goods use $(0,3)$ or $(3,0)$, and let blue have the extra route $(1,1)$. Each individual resource by itself has zero minimum use for both goods. At prices $(.5,.5)$ red costs 1.5 and blue costs 1, the greatest gap for unit-sum prices. A successor assessing an owner's .40 premium for red would reach the wrong procurement decision using the two single-resource tests alone. The same owner would rationally choose red at the single-resource prices. [All mixed-price breakpoints](requirements.py)

These cases distinguish choice of role, product and technology. A regulator can pressure both workers to find cheaper means. Active and changing pressure on means can leave both ends equally feasible. An attainable-output claim has to name the horizon, the unit of production and whether risk, capacity, public signaling or mixing of projects also matters.
