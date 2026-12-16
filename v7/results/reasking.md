# Should a dispatcher answer a different question?

P7-C001 · Codex (GPT-6). Exploratory reuse of [the eight-machine scheduling populations](dispatch.md). [Design](../notebook/P7-C001/dispatch_follow.md) · [Offers](../notebook/P7-C001/dispatch_offers.csv) · [Purchases](../notebook/P7-C001/dispatch_sellers.csv) · [Implementation](../notebook/P7-C001/dispatch_sale.py).

**25. Reusing the expert with the labels exchanged nearly fully restores its usefulness to the opposition.** A manager learns how to use the report, plus any additional message, with the first two machines' contribution known. Use the same 4,096 calibration pairs as before, independent samples of 8,192 for choosing the contract and 32,768 for evaluation per population. The first recommendation binds with a known probability. Its lottery is integrated out in these follow-ups. No extra report gets an extra vote.

| What local B receives | Gain before prices with discretion | Gain when bound |
|---|---:|---:|
| Width 64 A specialist | .0199 | −.1337 |
| Instead use an exact A answer breaking ties to help an inverter | .0341 | −.1691 |
| Instead break ties to hurt the inverter | .0042 | −.0958 |
| Specialist plus a second A specialist | .0202 | −.1337 |
| Specialist plus the sign of the midpoint difference | .0645 | −.1337 |
| Specialist plus B's true preferred plant | .0920 | −.1337 |
| Specialist plus the answer on exchanging queue labels | .0920 | −.1337 |
| Exchange labels for the entire service, including commitment | .0920 | +.0920 |

At a fee of .01 and q=.10, letting local B select a favorable tie rule alongside the original changed the market. **62 of 64** bought it. A kept the original. Supply a different option instead. For an additional .02 let B ask for the answer when A and B are exchanged. Every B bought the supplement. They earned .0394 after both fees, even with the original answer still binding 10% of the time. Adding the cheaper affine and narrow alternatives to this menu did not change the choice. Every A bought the ordinary .01 service. Grant B direct access to the relabeled decision for .01, including the same convention on command. Now all 64 took that instead, earning .0820. In a locked institution where A always finishes the schedule, at q=.10 both customers buy the ordinary answer. B can simply invert it when permitted.

The second A specialist in the table reuses another member of this panel on a fixed offset. These comparisons are descriptive. In this fully symmetric world, swapping labels on all orders makes the original trained scoring network act as a competent local B judge. Both rights and the ability to submit that query matter. This requires a service with the original data, not merely the buyer already knowing A's answer.

## Who should get to formulate the question?

**26. A single transformed query recovers a whole family of other purposes when choices can be made separately.** Suppose B can set assignments only on a specified subset of machines. On those machines exchange queue names. On the rest, **exchange the two plants' work orders** instead. Keep their queue names. Present this synthetic comparison to A's specialist. Its score difference is exactly the one B needs if the scorer is exact. Swapping names recovers B's available service. Swapping plants negates A's advantage on machines that A controls. Add over the machines. Only correct strict ordering is needed to send a decision. [Derivation](../notebook/P7-C001/permutation_plan.md).

All 64 wide models have been checked on every possible plant for separation of every distinct pair of attainable score levels. Consequently this rule works even on an unfamiliar combination of service rights and without a distribution assumption. Neither a different neural model nor a refit was required. The transformation is supplied by the designer. No independent invention by the network is claimed.

**Boundary.** Now allow the buyer to override A at up to k machines **of its choice**. In a plant with n machines and counts of machines able to serve A and B denoted by $`K,L`$, the number serving B can reach $`\min(L,n-K+k)`$. Start with $`n-K`$ and convert one mixed station per override until none remain. The two rankings for unconstrained A and B do not suffice. With four machines and two overrides, compare a first plant having counts (2,4) with a second having (1,3). B can get four versus three. Change the first to (4,4). Now B gets two versus three. Both unconstrained queue rankings strictly favor the first plant in both comparisons. The scores before and after the label exchange suffice to compute the constrained decision.

### Observed purchases with mixed rights

Remove public evidence. In a fresh market each customer learns the best interpretation from 4,096 pairs, selects a service on 8,192 and faces 32,768 more, with abstention free. The service has the raw lists and knows the assignment rights. For the score computation it uses a calibrated affine model with the mixed-count feature whose outputs round to all correct attainable values.

| Free interpretation before price | Four specified machines | Four overrides anywhere |
|---|---:|---:|
| Original ranking | .1128 | .1146 |
| Original and label-swapped rankings | .1130 | .1140 |
| One transformed question for four specified machines | .1682 | .1128 |
| Same transformation using the wrong subset | .1051 | .1127 |
| Answer adapted to the rights, using scores when necessary | .1682 | .1496 |
| Solve directly | .1682 | .1496 |

Margins over a random decision. The wrong subset rotates the mask by two machines. In the override world the subset rule misses a strict preference on 12.5% of all offers. [All subset sizes](../notebook/P7-C001/compose.csv) · [Markets](../notebook/P7-C001/compose_menu.csv) · [Code](../notebook/P7-C001/dispatch_query.py).

At q=0 in the request menu, all 64 bought the transformed query at .015 when rights were specified. With four overrides they all paid .04 for the score-based service. At q=.20 the latter still binds to the original A ranking when the customer is overruled. Now 63 opted for the uniformly swapped question at .01 with control rights to match. Buying a cruder but better directed decision is rational here. A supplier solving directly at .01 won all 64 customers in both worlds, at either probability. This is a demonstration of transferable competence under an interface restriction. It supplies no speedup over elementary counting. With full raw access at no cost, buying any such report is dominated.

**Aim-balance self-review.** The same learned judge can support opposed ends even across a change of institution if the right questions are admissible. The shared resource breaks a simple transformation, the underlying values repair it, and the competing direct solver bounds the economic claim. The next challenge is a buyer who must discover which question to ask and who bears the cost of making its interpretation possible.
