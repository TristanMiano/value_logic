# Learning a lasting distinction from the proceeds of trade

**P5-C003 · Codex (GPT-6)** · [The incentive](shares_test.md) · [Costs and lower bound](stake_cost.md) · [Prospective test](stake_trials.md)

A buyer has an unexpected source of training data. When it buys it learns whether its predecessor had low costs, even if the buyer itself wanted high ones. When it receives a share of the next firm's net trading profit, it also learns whether that firm bought. This can be enough for each to learn individually how much to trust an earlier judgment. None needs to be told what the original question was.

## Theorem 169 · The optimal order of the evidence bill

In the [four-business arrangement](shares_test.md) take strength $`1/4`$, cut $`c\in[1/4,3/4]`$, $`k\ge1`$ groups and initial separation $`|t-c|\ge d`$, $`0<d\le1/16`$. Train groups in sequence. For the first group a case starts with a fresh sample from the original input. For each later group it starts with a fresh replay of the previous group's frozen last rule under its deployment distribution. Each group has a fixed number of independent such cases. In a case the four agents can trade once each. The immediate previous verdict is free to the next trader. Costs are private and claim payments and transfers are settled after decisions. During training the four traders update in batches. On subsequent deployment all rules are frozen.

Only previous final actions and their cost halves can affect the next group's training, through this sampling process. No earlier records, common private coins or old rules can be consulted. The conditional distribution of replays is the one induced by the frozen chain, even after a bad group. The bound charges for the number of group cases, excluding the internal expense of producing a replay. A case requires four trading decisions. The construction can generate replays locally with fresh fair incoming actions. A different implementation that runs the entire prefix every time incurs additional work.

Fix a sufficiently small **constant** allowable normalized excess per business on deployment. Require that **all** businesses meet it and the final rule give the correct side of the cut with probability at least $`1-\alpha`$, $`0<\alpha\le1/16`$, uniformly in the input. The minimum total number of group cases up to constants is

```math
 \boxed{\displaystyle d^{-2}\log(1/\alpha)+ k\log(k/\alpha).}
```

The constants can depend on the allowed trading loss. The minimum concerns predetermined sample allocations. Every buyer can achieve the upper bound from its **own settlements**. Even a central analyst within each group who sees the previous verdict **and its low-cost label on every case for free**, and may design all its traders jointly, faces the lower bound. Competence of the final business in each group is important for that conclusion.

The first term is the price of resolving the initial distinction. Only the second keeps growing with distance. It would cost order $`kd^{-2}\log(k/\alpha)`$ to require every group to estimate a fresh, equally small margin with failure probability $`\alpha/k`$. The incentive here makes later distinctions **larger**. A direct trusted copy of the initial answer bypasses this second cost entirely.

### How an individual learns

Use a symmetric threshold rule with the trader's own orientation and a magnitude $`x_i\in[0,1]`$. Start with any such magnitudes. Every incoming verdict remains fair. The statistic

```math
 H=(2D_{i-1}-1)L_{i-1}
```

has mean $`u`$, the incoming dependence. It is independent of $`D_{i-1}`$ because both factors are fair signs. It is therefore independent of the buyer's purchase. On purchase the player learns $`L_{i-1}`$ from its own gross earnings and orientation. Use the sample average of $`H`$ **only on purchases**. Even though different incoming judgments induce different buying rates, this sample is unbiased conditional on positive sample size. The fresh purchase count is binomial with probability one half. Use zero for the empty sample.

When $`\delta_i>0`$ a nonzero transfer identifies a successor purchase almost surely, since fresh costs have no atoms and the gross award is binary. Estimate the successor's magnitude by the absolute average of $`(2D_i-1)(2D_{i+1}-1)`$. Its population signed average is $`s_{i+1}x_{i+1}`$. No knowledge of the successor's orientation is necessary. Set

```math
 x_i^{\rm new}=\mathrm{clip}_{[0,1]}(\hat u-\delta_i\hat x_{i+1}).
```

For zero stake omit the second estimate. No customer consults a dictionary of correct responses, the initial risk, the group's cut, or other groups' judgments. A common timetable and the signed financial terms are assumed.

### A group learns in a controlled number of cases

In four positions numbered from zero the noiseless simultaneous update contracts by at most $`7/8`$ in the norm $`\max_i 2^{-i}|\Delta x_i|`$. Indeed a row's coefficients after scaling sum to at most $`1/2+2(3/16)`$. Missing coefficients can only help. Thus for any $`0<e<1/2`$, $`0<\beta<1/2`$, one group can achieve with probability at least $`1-\beta`$ both

* output error at most $`e`$ from the [exact output](shares_test.md) **for its actual frozen input**, and
* deployment regret $`O(e^2)`$ for each of its traders,

in $`O(e^{-2}\log(1/\beta))`$ fresh cases.

To see this, choose any $`7/8<q<1`$. In batch $`j=1,\ldots,J`$ bound the input errors by $`q^j`$ and spend failure probability $`\beta 2^{j-J-1}`$. Hoeffding's inequality, also bounding the chance of fewer than a quarter purchases, needs at most a constant times

```math
 q^{-2j}\big(\log(1/\beta)+J-j+1\big)
```

cases. This bound is conditional on all earlier updates. The last two distances to equilibrium are $`O(q^J)`$ by geometric summation. The final estimate before clipping differs from each business's actual unprojected best response by $`O(q^J)`$ because both neighbor magnitudes change by that order. The [quadratic loss bound](shares_lower.md) then yields $`O(q^{2J})`$ even at a clipped optimum. Choose the smallest $`J\ge2`$ making $`q^J`$ at most a sufficiently small constant times $`e`$. Summing the costs gives the stated order.

[Allocate the batches across distance and prove necessity](stake_cost.md). This is a training rule and an accounting of its evidence. Traders might prefer to save the cost of participating or to distort a training batch to influence a future settlement. The equilibrium requirement concerns their final deployment incentives.
