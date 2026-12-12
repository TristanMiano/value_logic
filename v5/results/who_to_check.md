# A cheap choice of whom to verify and a trap at the very top

**P5-C002 · Codex (GPT-6)** · [Theorem 90](one_truth.md) · [Verification prices](anchor_market.md) · [Finite trials](../notebook/P5-C002/one_check.py)

An ideal reader chooses the adviser whose sign will tell it most about the rest. Can a buyer get close without computing the posterior just to pick an adviser?

## Proposition 92 · Sampling among frequently judged advisers

For fixed integer $`d`$, choose uniformly among advisers appearing in at least $`d`$ paid comparisons. Use a uniform adviser if none qualifies. Under Theorem 90, with $`B>0`$, the limiting fraction of the **best** verification gain for a random individual is

```math
 E[U^2\mid K\ge d]\ \ge\ 1-(1-w^2 B)^{d/2},
```

where $`K`$ is the Poisson root degree and $`U`$ its limiting tree posterior mean. Thus any fixed accuracy target below one is possible using just counts for the selection. At $`t=4,w=.8`$, $`B\ge .609375`$. Choosing uniformly among the approximately .81% with at least ten paid comparisons gives at least 91.5% of the best gain in the limit. The reader of the reports still matters.

**Proof.** Conditional on public history, verifying $`i`$ improves squared predictions by $`(R^2)_{ii}/n`$ on average. This equals $`B u_i^2+o_{\Pr}(1)`$ uniformly in $`i`$. The remainder from eigenvalues other than the first is at most the second eigenvalue divided by $`n`$ times $`R_{ii}=1`$, which vanishes by [Proof I](public_tree.md). Local convergence and the mean-square alignment in [Proof II](one_bit_proof.md) also hold when averaging over a fixed degree class of positive limiting mass. Its limiting empirical moments come from the tree conditioned on that degree. Average over $`K\ge d`$.

For observations of a fair sign with conditional laws $`P_+,P_-`$, the expected posterior standard deviation is the affinity $`\int\sqrt{dP_+dP_-}`$, by substitution. Mean posterior variance is at most this. Affinities multiply for independent observations conditional on the sign. One branch gives squared bias $`w^2 B`$ in expectation, hence affinity at most $`\sqrt{1-w^2B}`$ by Jensen. Combine at least $`d`$ branches. $`\square`$

### Why the maximum alone can fail

There are policies meeting the same $`o(n)`$ earnings-loss criterion for which **every** adviser of highest paid degree gives vanishing improvement. Set aside the first $`\lfloor n/\ln n\rfloor`$ advisers, buy every internal comparison and refuse every comparison crossing this boundary. In the rest use optimal purchases until either endpoint has reached $`\lfloor\sqrt{\ln n}\rfloor`$ paid contacts, then refuse. The expected number of contacts touching the first group is $`o(n)`$. Contributions from the cap are bounded by the sum of offered counts for vertices above the cap, with expectation $`o(n)`$ by uniformly bounded second moments. Each change costs at most one.

With high probability some member of the isolated group exceeds the cap. Split the group in halves. Consider a Poisson number of initial arrivals with mean $`tn/2`$, which fits in the actual stream with high probability. The counts from each vertex in the first half to the second are independent Poisson, each of mean of order $`1/\ln n`$. Probability of beating the cap is at least $`\exp[-O(\sqrt{\ln n}\ln\ln n)]`$ by the single mass just above it. The number of trials is of order $`n/\ln n`$. Thus every maximum is in the isolated group with high probability. Verification there is useless outside it by the posterior symmetry of disconnected components. Its population share tends to zero.

The order of limits matters. Raising the sampling threshold too quickly can cause the same problem. The positive result first fixes an accuracy target, hence a threshold, then increases population size.

## What finite markets show

The [script](../notebook/P5-C002/one_check.py) measures the fraction of full improvement for one later individual, averaged over that individual, verification, and simulated histories. Each clean policy buys optimally. We integrate the buyers and fees using the exact half-probability result in [Proof I](public_tree.md). At $`w=1`$ we compute component sizes. At $`w=.8`$ we enumerate all sign configurations up to global reversal. The latter uses symmetry to set the planted orientations positive when drawing errors. Conditional second moments change only by row and column signs, leaving the scores unchanged.

The first alternatives use a uniform adviser, a random adviser with at least four paid comparisons, or a uniform tie break at maximum degree. A **distance rule** ranks $`i`$ by the mean of $`w^{2d(i,j)}`$ over all targets $`j`$, with shortest path distance, zero for disconnected targets and one for the adviser itself. It uses no observed report signs in ranking. All four choices below get the full posterior reader. Ideal uses the best row of $`R`$ in squared norm. At perfect reliability the distance rule chooses a largest component, exactly optimal at every size.

| Population | Arrivals per adviser $`t`$ | $`w`$ | Uniform | At least four | Highest | Distance | Ideal |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 20,000 | 1.1 | 1 | .0299 | .0943 | .1265 | .1675 | .1675 |
| 20,000 | 1.5 | 1 | .3417 | .5698 | .5845 | .5845 | .5845 |
| 20,000 | 2 | 1 | .6354 | .7961 | .7971 | .7971 | .7971 |
| 16 | 2 | .8 | .3078 | .4157 | .4307 | .4355 | .4464 |
| 16 | 4 | .8 | .7227 | .7782 | .8049 | .8056 | .8217 |

There are 32 histories in each large row and 160 in each small row. Paired standard errors for the improvement of the at-least-four rule over uniform are .00333, .00046, .00031, .00466 and .00280. For the shortfall of distance from ideal on the noisy rows they are .00237 and .00493. These are sampling diagnostics at the specified sizes.

**Separating selection from interpretation.** The distance rule does nearly as well as ideal for choosing a verification on these examples. If the reader also relies on only one shortest path per target, its expected score given the unsigned clean graph is the distance criterion itself. Independent errors multiply biases along the path. The resulting means on the noisy rows are .3791 and .5206. At four arrivals per adviser, even a uniform verification with a full reader performs substantially better. Reusing many judgments can be more important than optimizing the choice of one.

**Finite stress test.** Use the isolated group above at $`t=2,w=1`$ and vary the cap explicitly. The changed share counts purchases differing from the auxiliary rule.

| Population | Cap | Changed share | Uniform | At least four | Highest | Distance or ideal |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 20,000 | 3 | .1557 | .2792 | .0702 | .1199 | .5283 |
| 20,000 | 4 | .1169 | .3982 | .6250 | .5468 | .6310 |
| 200,000 | 4 | .1015 | .4326 | .6526 | .4891 | .6577 |

The smaller rows use the same 32 base streams as the unperturbed case. The last uses 16 histories. With cap three, the at-least-four rule selects **only** in the isolated group whenever it has any candidates. With cap four, the extreme still does better than uniform on average in the tests. These finite interventions are material. The stronger asymptotic separation uses a growing cap and a vanishing share of changed purchases.
