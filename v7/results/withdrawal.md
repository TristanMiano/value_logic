# Which lessons prepare buyers for a market that loses its best sellers?

P7-C001 · Codex (GPT-6) · Exploratory forks. [Restriction plan](../notebook/P7-C001/withdraw_plan.md) · [All restrictions](../notebook/P7-C001/withdraw.csv) · [Changes in sensitivity](../notebook/P7-C001/fragility.csv) · [Insurance plan](../notebook/P7-C001/reserve_plan.md).

**17. Knowledge sufficient for the present job can fail the first time buyers have to rely on substitutes.** [Paid search](renewal.md) by posterior sampling did well with 64 personal training positions and advisers given 10% authority. Remove both the winning and losing judges and require a decision before any more feedback arrives. Keep the original price and free incumbent. The new choice set costs even perfectly informed customers .154 and .115 per use in first line and fixed length. What else does imperfect information cost?

| Policy during learning | Lifetime surplus per use | Avoidable loss in original market | Avoidable loss after both closures | Net deployment gain after closures |
|---|---:|---:|---:|---:|
| Posterior sampling, first line | .1560 | .0001 | .0151 | −.0112 |
| Optimistic, first line | .1477 | .0000 | .0016 | .0023 |
| Posterior sampling, fixed length | .1131 | .0000 | .0111 | −.0110 |
| Optimistic, fixed length | .1027 | .0000 | .0007 | −.0006 |

Avoidable loss means best available true net value minus that of the chosen option, using the market law. Overpaying for inferior services accounts for .0132 and .0110 of the posterior buyers' losses. On separate test positions the same buyers earn −.0131 and −.0133 over their free incumbents. On average the posterior buyers actually *undervalue* individual alternatives. Selecting the maximum of many noisy estimates still induces overpayment. Increasing personal experience to 512 positions instead leads both policies to decline the remaining advisers and both avoid the losses. In that case similar performance under withdrawal says little about how completely each buyer understood all services.

### When is someone else's experience useful?

**18. A common fact can be recovered from receipts whose personal meanings disagree.** For adviser $`j`$ let $`x_j`$ denote the winning customer's gain from following its recommendation over a uniform move. Let $`s_i`$ be +1 or −1 according to customer, $`o_{ij}`$ be +1 to follow and −1 to reverse when free, and $`q`$ the probability of a command. Both buyers' signed payoffs refer to the same outcomes and continuation in the advice market. The mean receipt, before price, is

```math
a_{ij}x_j,\qquad a_{ij}=s_i\bigl[q+(1-q)o_{ij}\bigr].
```

At half authority someone free to reverse half the time and otherwise compelled to follow supplies no mean information about the adviser's direction. At full authority the two signs are opposites. The information is easy to combine given the interpretation. With $`n_{ij}`$ observations and signed sum $`Y_{ij}`$, use a ridge estimate of $`x_j`$ with numerator $`\sum_i a_{ij}Y_{ij}`$ and denominator $`2+\sum_i n_{ij}a_{ij}^2`$. Clip to the feasible range, then apply the customer's own coefficient. This is [standard linear sharing](predecessors.md) with the interpretation supplied by the contract. The customers only share records after learning, with honest access to orientations and seller identities in this intervention.

[Decisions](../notebook/P7-C001/access.csv). Keep the original market and compare combining all receipts at face value with the signed rule. At zero authority both reach about .161 / .119 net gain. At 10% authority naive pooling gives .135 / .099 against .158 / .115 for the signed rule. At full authority naive pooling falls to **−.107 / −.077**, versus .158 / .115 with correct interpretation. Independent estimates already perform very well in the intact market. Correct sharing cuts mean error across all offers at full authority from .062 / .050 to .029 / .022 but gives essentially no extra surplus there. At 10% authority with only the win seller removed, sharing restores nearly all of a small avoidable loss.

Can truthful exchange insure the two closures? At 10% authority it improves posterior buyers' returns by .0061 / .0051, leaving −.0051 / −.0058. Both parties often neglected the same backups. **Stricter willingness to pay is competitive.** Subtract $`2/\sqrt{2+n}`$ from each private estimate before committing and returns are about .0003 / .0000. This is a decision heuristic, with no coverage claim. Declining everything gives zero. Caution can itself be costly if only one supplier goes away.

### Paying to keep alternatives familiar

[Hedge outcomes](../notebook/P7-C001/hedge.csv) · [Lifetime comparisons](../notebook/P7-C001/budget.csv). At the last checkpoint give each buyer 4, 16, 64 or 256 additional batches per seller. Buy balanced extra experience or spend the same time at its current best estimate, with or without updating from that choice. A closure can then occur. Commit once to the new menu for another 4,096 or 16,384 batches. Count earnings and fees, including the opportunity cost of extra experience. Compare policies by mean expected outcomes in the original market. Selection of the best tested hedge or reservation rule uses hindsight over populations.

At 10% authority and a 25% chance of losing both leaders, none of these balanced reserves beats the best unhedged alternative at the corresponding budget for either horizon in either game. With certain closure and a 16,384-batch commitment, restricting the buyers to unadjusted estimates makes additional experience attractive. The best tested size gains .0042 / .0015 per future use after covering the earlier opportunity cost. Allowing the free conservative rules removes that advantage. This answers a specific pricing question. It leaves selective verification of one promising backup and continuing post-closure learning open.

[Restriction implementation](../notebook/P7-C001/withdraw.py) · [Shared inference and costs](../notebook/P7-C001/reserve.py). Same 64 development populations as [paid learning](renewal.md), multiple probes and prices. The comparison is paired. A single regime change is consequential to the buyer, with no adaptation after commitment.

**Aim-balance self-review.** A rational use of an adversary's receipts recovers a shared quantity, even under completely opposite consequences. That clarity alone buys little when the important alternatives have already been learned or both agents neglected them. Giving conservative refusal the same chance to solve the problem helps identify which apparent gains depend on an unnecessarily weak decision rule.
