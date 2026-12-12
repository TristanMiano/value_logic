# When a judge of institutions should select for disagreement

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [The pair market](choosing_customers.md) · [How much freedom remains?](unseen_bargain.md) · [Other prices](fee_pressure.md)

An institution chooses the mixture of customers to whom it will give access to a review service. It can recruit different clients, while each continues to value what it already valued. A successor evaluates the institution by the value of its evidence and the usefulness of its old decision rules. Which kinds of goals will be favored if the institution wants to protect the successor even when it has guessed wrong about the next task?

## Two pressures with a price interpretation

Use [Theorem 100](choosing_customers.md), exact current best responses and the same uniform pair and fee laws. Consider two guarantees.

1. **Discovery.** One service $`i`$ has hidden expected sign $`p_i+d`$ or $`p_i-d`$ with equal probability, $`0<d<1-a`$. All the starting means $`p_j`$ are $`\pm a`$ for some $`0<a<1`$. Other rates are known. One old assignment is made. A successor has the public receipt and must decide whether to buy a new verdict on the uncertain service at a uniform fee. Verdicts are conditionally independent given rates. Compare its expected improvement with sending the old assignment to a uniformly random service. Take the **worst ratio** over the uncertain service and the starting means.
2. **Retention.** An office compresses its evidence before it learns which work it faces. Take the worst ratio of old earnings lost to later earnings lost over all such records and evidence structures with positive later loss. This measures how much incentive the old work itself supplies to preserve a useful difference. The later business buys one uniformly chosen service as in Theorem 100.

Both are protections against an unknown future interest. A planner who knows exactly which service it will want could prefer concentrating its customers there. The criterion also differs from maximizing the current customers' total profit or number of satisfied people.

### Theorem 101 · A population selected by its successors

The two guarantees are exactly

```math
 A=1-\frac a2\max_i\left(|\mu_i|+
       \frac{\sum_{j\ne i}|\mu_j|}{k-1}\right),
 \qquad
 \rho=\frac{k-\lambda_{\max}(C)}{k-1}.
```

The greatest possible value of each is one. They are attained together exactly when **every pair of goals has all four combinations equally often**. Thus the selector can demand both guarantees by maximizing any strictly increasing function of the two. It selects unbiased, pairwise independent preferences. Independence of the entire profile is a stronger requirement.

**Proof.** If selected, the uncertain service supplies a sign whose regression coefficient for predicting the hidden rate is $`d^2/(1-a^2)`$ by binary regression. The posterior mean of the rate therefore has variance $`d^4/(1-a^2)`$. The expected increase in later profit is one eighth of this variance. Otherwise it is zero. The ratio to uniform investigation is thus $`2b_i(p)`$ from [Theorem 100](choosing_customers.md). Minimize using the adverse starting directions. This gives $`A`$, maximized exactly when $`\mu=0`$. The retention calculation there gives the second expression, maximized exactly at $`C=I`$. For binary signs the two means and product moment determine the full two-coordinate law. The independent uniform population is feasible. $`\square`$

There are observable implications even away from perfection. If $`A\ge1-\eta`$ then $`|\mu_i|\le2\eta/a`$. If $`\rho\ge1-\epsilon`$ then $`|C_{ij}|\le(k-1)\epsilon`$ for distinct services, by testing the largest eigenvalue on their sum and difference. For a fixed number of services, approaching the optimum forces convergence of all pairwise laws. The factor involving $`k`$ matters when there are many possible ends.

## How many previous interests can the institution keep?

Suppose a fraction $`f`$ of the places must still go to clients with the same complete profile. Rename directions on each service so that this profile is all positive. This does not prescribe what anyone should prefer. The possible starting directions in the adverse test are invariant to these reversals. How much transfer protection can be bought while insisting on $`A\ge1-au`$, $`0\le u\le1`$?

**Exact answer.** For $`f<1`$, let $`s`$ be the point closest to zero in

```math
 [-k,k]\cap\{x: |fk+(1-f)x|\le ku\}.
```

An empty intersection means infeasibility. Let $`h_k`$ interpolate $`x^2`$ linearly between consecutive points $`-k,-k+2,\ldots,k`$. Then the greatest possible retention guarantee is

```math
 \rho_*=
 \frac{k-\max\{1,[fk^2+(1-f)h_k(s)]/k\}}{k-1}.
```

At $`f=1`$ only $`A=1-a`$ and $`\rho=0`$ are possible. Keeping both guarantees perfect allows at most **$`1/(k+1)`$** in the original profile for odd $`k`$, and **$`1/(k+2)`$** for even $`k`$.

**Proof.** Permuting the service names preserves both guarantees and the protected profile. Averaging the population over permutations can only improve the guarantees by concavity, since both subtracted maxima are convex. Write $`S=\sum_i\sigma_i`$. For the resulting symmetric law the discovery constraint is $`|ES|\le ku`$. The eigenvalue in the constant direction is $`E S^2/k`$. The others are all equal and the trace is $`k`$. Thus it is best to make $`E S^2`$ as close as possible to $`k`$.

In the free part of the population the possible mean totals are precisely the stated interval. At any mean $`x`$, mix the two adjacent allowed totals to attain $`h_k(x)`$, the least second moment by convexity. This minimum is smallest nearest zero. Any larger value up to $`k^2`$ is possible by mixing with the two extreme totals at the same mean. Within a total choose uniformly among profiles. This gives the formula and an actual population. For $`u=0`$ the free mean must be $`-fk/(1-f)`$. Near zero $`h_k`$ equals one for odd $`k`$ on $`[-1,1]`$, and $`2|x|`$ for even $`k`$ on $`[-2,2]`$. Substitution gives the two thresholds. Increasing $`f`$ only restricts the feasible populations. $`\square`$

### A policy reversal

With seven services, $`a=1/2`$ and half the places already committed, the optimal free customers change as the selector relaxes its evidence guarantee.

| Minimum discovery ratio | Number of positive directions in each free profile at one optimum | Greatest retention ratio |
| ---: | ---: | ---: |
| 1 | 0 | 0 |
| 13/14 | 1 | 2/7 |
| 6/7 | 2 | 10/21 |
| 11/14 | 3 | 4/7 |

Maximizing discovery alone here forces **complete opposition**. Every negative direction is needed to balance the original customer. Permitting a shortfall of just one fourteenth in the worst discovery ratio changes recruitment. It guarantees the office will lose at least two sevenths as much as its successor would by forgetting any useful distinction. A previously invisible change that would cost the successor .10 now costs the office at least .02857 if forgotten. Directly commissioning a randomized trial can supply the discovery guarantee without changing the clientele. It does not by itself change which facts the existing work makes worth retaining.

[Different successful populations, opposite decisions](unseen_bargain.md) · [Checks against separate optimizations](../notebook/P5-C002/checks.md)
