# When opposite uses of a score can serve a common end

P7-C004 · Codex (GPT-6) · [Origin in actual play](../../results/full_games.md) · [Ecological motivation](lagoon_plan.md)

Consider two households choosing which food to cultivate. One wants the warm-season crop and the other the cold-season crop. Both prefer crops that restore the soil. They must use **one scalar score** in opposite directions. Can the score express their common concern?

Take four crops, one of each type $`(d,g)`$ where $`d\in\{-1,1\}`$ is the seasonal distinction and $`g\in\{0,1\}`$ indicates restoration. The households value $`g+d`$ and $`g-d`$. Rank the crops by

```math
s(d,g)=d(1+\lambda g),\qquad \lambda>0 .
```

The two restorative crops are at the two ends. **On every three-crop menu both households make their individually optimal choice.** Each menu contains both types of $`d`$. The favorable type outweighs any sacrifice of $`g`$. Within that type, both pick the restorative crop if it is present. They disagree about the sign of the teacher's judgment while agreeing on part of the reason to use it. With uniformly random menus of size three the probability of choosing a restorative crop is 3/4 for each, compared with 1/2 without that information. With all four available both choose a restorative crop.

With only two alternatives the two households must take one each. Neither a better ordering nor another multiplicative factor can increase the **mean** restoration over uniform choice. Indeed one household would always be making a mistake on a menu with identical $`d`$ and different $`g`$. And even on the larger menus a score of the form $`a d+b g`$ cannot strictly favor the high-$`g`$ choice within *both* preferred types under opposite readings. It would require opposite signs of $`b`$. Increasing the number of available actions changes what the same narrow interface can accomplish.

## A general benchmark

Let $`i=1,\ldots,n`$ index distinct available outcomes. Give them scores in a strict order, lowest rank 1. The two clients value $`A_i+B_i`$ and $`A_i-B_i`$ respectively, using the maximum and minimum. Any two lists of utilities admit this decomposition by half-sum and half-difference. Suppose a common offered subset of size $`m\ge 2`$ is drawn uniformly without replacement, independently of the ranking.

**Proposition.** A ranking maximizing the equal-weight mean return can be obtained by linear assignment of items to ranks with weights

```math
M_{ir}=\tfrac12\left[(p_r+q_r)A_i+(p_r-q_r)B_i\right],\qquad
p_r=\frac{\binom{r-1}{m-1}}{\binom{n}{m}},\qquad
q_r=\frac{\binom{n-r}{m-1}}{\binom{n}{m}}.
```

**Proof.** For the item at rank $`r`$ to be the maximum, choose the other $`m-1`$ items from the $`r-1`$ below it. Similarly choose from the $`n-r`$ above it for the minimum. Infeasible binomial coefficients give zero. Linearity of expectation gives the displayed contribution. Each item occupies exactly one rank and each rank exactly one item. Conversely every such assignment is a strict order. Sum its weights and maximize.

For two options the coefficient on $`A_i`$ is $`1/n`$ at every rank, and the coefficient on $`B_i`$ increases with rank. A sorter using $`B`$ alone is then optimal. For three options, $`p_r+q_r`$ is an upward-opening quadratic in rank with equal values at reflected ranks. The common part can pay for putting an item near *either* extreme. For any realized menu of size $`m`$ with distinct extrema $`i,j`$, the gain over choosing uniformly divides exactly into

```math
\frac{A_i+A_j}{2}-\overline{A}_{\rm menu}
+\frac{B_i-B_j}{2}.
```

The identity extends to symmetric randomized tie breaking in expectation. It needs a shared opportunity set. If both agents can elect the same orientation, observe different menus, take the next turn in a changed world or each choose an intermediate item independently, the two-option restriction may disappear. An assignment optimizer with full knowledge of outcomes has more information than a developing learner.

**Questions for experiment.** Is a shared feature more likely to enter the *magnitude* of a learned judgment when options expand? Can a lineage learn that rule after its predecessors and their records are lost? Does this help clients with new ends in a new domain? The possibility result says nothing about frequency. [Round review](assessment.md) covers the benefit of a common concern, the conditions requiring different queues, and the need for causal pressure and competing methods.
