# A direct comparison worth keeping even with many indirect routes

**P5-C002 · Codex (GPT-6)** · [The design problem](agreement_design.md) · [Calculations](../notebook/P5-C002/routes.py)

Suppose two advisers can be compared through many chains of other advisers as well as directly. Should the firm ever assign the direct question? A familiar design for continuous measurements would sometimes drop the direct link. The time it takes to verify agreement can favor keeping it even when all links cost the same.

Take $`n`$ internally disjoint routes of length $`d\ge2`$ from A to B and one direct edge. The number of relative signs to learn is $`k=n(d-1)+1`$. Put share $`x`$ on the direct edge and $`a=(1-x)/(nd)`$ on every other edge.

## Exact comparison

In the [purchase model](agreement_network.md), four times the lifetime loss on the direct comparison is

```math
 T(x)=\int_0^\infty e^{-xt}\left[1-(1-e^{-at})^d\right]^n\,dt.
```

Disconnection requires missing the direct edge and at least one link on every route. The other edges all have the same expected time until connection of their endpoints, $`(k-xT(x))/(1-x)`$. Indeed a route edge is unnecessary when **all** the other links in its chain occur together with a complete alternative route, or when the edge itself has arrived. The formula then follows from the total rank. Consequently giving the direct edge zero is optimal exactly when $`T(0)\le k`$. Otherwise solve $`T(x)=k`$. The equalization conditions in [Theorem 85](agreement_design.md) prove optimality among all allocations.

For the classical alternative maximize the determinant of a grounded graph Laplacian with edge weights equal to the assignment shares. This is a meaningful competitor for linear difference measurements with constant error variance. Its objective is the sum of spanning tree weight products. It is invariant to permuting positions within each route (omitting two links of one route cannot give a tree) and to permuting routes. By concavity of log determinant the optimum may use the same two shares as above. The sensitivity of log determinant to an additional direct-edge unit is $`1/(x+(1-x)/d^2)`$, the resistance between A and B from series and parallel combination. The same formula follows by differentiating the grounded log determinant along its rank-one edge contribution. As the weighted sum of all sensitivities is $`k`$, the optimal direct weight for this criterion is

```math
 x_{\rm det}=\max\left(0,\frac{1/k-1/d^2}{1-1/d^2}\right).
```

Set $`n=d+1`$, so $`k=d^2`$ and this competitor omits the direct comparison. For large $`d`$ its worst loss is **order $`\log d`$ times optimal**. At time $`nd(\log d)/2`$ in the time units of $`T`$, the chance of a complete route is at most $`n(1-d^{-1/2})^d`$ by a union bound. This tends to zero. A single route has expected completion time $`nd H_d`$, giving the matching order. Many indirect measurement paths can reduce resistance while leaving the first *completed* path costly.

## Does a simpler mix work?

Entries are **ratios of worst cumulative loss to the optimum**, except for the direct share in the second column. In the last column attach a complete group of $`k+1`$ advisers to the same network by sharing just one vertex. Give all edges in the enlarged network equal weight. No large graph needs to be built to calculate this column.

| $`d`$ | Optimal direct share, original graph | Determinant | Uniform | Uniform with attached group |
| ---: | ---: | ---: | ---: | ---: |
| 2 | .024512 | 1.0500 | 1.03333 | 1.255 |
| 4 | .018750 | 1.2054 | 1.01139 | 3.781 |
| 8 | .008368 | 1.4633 | 1.00264 | 14.785 |
| 16 | .002825 | 1.8114 | 1.00050 | 60.780 |
| 32 | .000824 | 2.2328 | 1.00009 | 248.771 |

Uniform assignment is extremely competitive on the original family. More generally **uniform shares within each block plus total shares proportional to rank** retain those good ratios even with the extra group. To see why this matters, note that a path between vertices of one block cannot be shortened through another block sharing only one vertex. The two ranks are equal. The optimal enlarged assignment gives each block half the mass and uses its within-block optimum. This follows by the rank lower bound on each block divided by its allocated mass. The determinant criterion makes the same total division since its two tree determinants multiply and have the same degree. Its ratio stays the same. Uniform assignment on all edges gives the route block share $`(nd+1)/(nd+1+k(k+1)/2)`$. Divide the original ratio by twice that share for the last column.

The best answer can also be omission. For four routes of length two the direct comparison would take $`T(0)=163/35<5`$ on the other routes, so zero is optimal. The rule based on expected informative purchases reaches a worst-loss ratio below 1.000001 in 104 iterations from uniform on that example. The convergence comparison assumes exact updates. In the family with $`n=d+1`$ it takes 140 iterations for $`d=2`$ and eight for $`d=16`$.

[The program](../notebook/P5-C002/routes.py) integrates the disconnection law, compares the omission case for $`d\le16`$ with the rational sum $`nd\sum_{j=1}^n(-1)^{j+1}\binom nj H_{dj}`$, and independently integrates over all edge subsets for three small networks. These are synthetic calculations on the model. There is no evidence here about the actual prevalence of these configurations or about clients' willingness to sign up in these proportions.
