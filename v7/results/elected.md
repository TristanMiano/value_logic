# Can a succession of consistent judges settle on an end?

P7-C006 · Codex (GPT-6) · [Predictions and proofs](../notebook/P7-C006/role_loops.md) · [Design](../notebook/P7-C006/plan24.md) · [Paths](../notebook/P7-C006/tables/ring_paths.csv) · [Tests](../notebook/P7-C006/tables/ring_tests.csv) · [Independent groups](../notebook/P7-C006/tables/ring_tests_units.csv)

A committee can approve a series of changes and pay to return to its starting point. Does handing complete power to one consistent judge solve the problem? **For a fixed standard of what is received, yes in this setting. For a succession of individual judges, it depends on how services are delivered, what authority passes on, and which successors are allowed.**

## A criterion with a physical interpretation

A bid governs whether to order a product at a fee. An incumbent hires a successor by considering what the latter's orders would actually deliver. If one price governs both the new bids and the new valuation of receipts, each hire gets both roles. The judge can refuse to hire for free. Assume accurate one-term forecasts with a stable delivery law $`K`$, independent order pairs sampled from its stationary distribution, bounded prices and uniform fees. As in the [inventory test](advice.md) the cost of a mistaken quote is proportional to squared error. For old prices $`u`$ and proposed prices $`v`$, the gain from replacing the bidder, in fixed units, is

```math
G(u,v)=\|u-Ku\|^2-\|v-Ku\|^2 ,
```

where the norm measures root mean square differences over order pairs. The judge is deciding whether the candidate can bid closer to what delivery is worth **by the incumbent's standard**.

Repeated paid changes in both directions are impossible on all such menus exactly when the symmetric part of $`K`$ is positive semidefinite on price contrasts. To rule out *all* strict cycles on all menus, $`K`$ itself must also be symmetric in this metric. Otherwise it can rotate what is worth bidding for. A circle of sufficiently close prices in a suitable plane then lets every successive judge see an improvement. With a fixed receipt standard, any improvement must instead reduce distance to one and the same target.

For example, deliver the order placed with probability $`1-p`$, and otherwise the next of three products in a ring. At $`p=.4`$ no cycle of four or fewer hires can work but a cycle of five can, with a positive fee per hire. This is an application of [known rotational thresholds](../notebook/P7-C006/roles_prior.md#what-was-already-known-about-the-cycle-test). The extra issue for voluntary changes is that each successive move has to pay separately. The construction also works with all candidates continuously available. A fixed initial judge considering the entire sequence could reject it.

## A test with learned prices

Use the [measured Othello school benefits](school_vote.md) of the same 26 clients for C, L and M. A price system values receipt of the three teachers by these measured benefits. Treat each of the 26 as an available judge. An enrollment request sometimes leads to the next program in the sequence C, L, M, C. This is a constructed enrollment rule. The players did not themselves hire successive judges.

Give every price system standard deviation one among these three schools, so each client gets equal strength even if its gains are close. Pair two school choices uniformly, use a surcharge uniform on ±4 for the first, and charge .004 per decision to change judges. Every term, hire the best option after that charge. Each of 96 independent groups per size uses two blocks to set prices and another two to remeasure them. Trace the eventual trajectory from each client as initial judge.

| Probability of advancing | Starts continuing to pay, 8 / 12 | Every eventual change still worthwhile on remeasurement, 8 / 12 |
|---|---:|---:|
| .40 | 14.58% / 10.42% | 0 / 0 |
| .50 | 75.00% / 40.62% | 5.21% / 6.25% |
| .60 | 100% / 94.79% | 22.92% / 33.33% |
| .65 | 100% / 100% | 31.89% / 40.62% |
| .30 each way | 0 / 0 | 0 / 0 |

No immediate paid reversal was possible. The continuing patterns used longer cycles. At .60, the first hire still benefited the incumbent in 89.74% and 92.51% of starts when we kept both bidders and remeasured what the incumbent values receiving. Actually rerunning the whole election on those new prices gave the identical first successor only 16.35% and 18.51% of the time. Individually worthwhile changes, reproducible winner identities and reproducible cycles are different standards. The smaller board's 22.92% estimate failed to certify the planned minimum of 15% for the third standard, approximate simultaneous interval 9.06–36.78%. The other 27 tests cleared. Using eight blocks per measurement instead of two raised this last observed fraction to 75% and 62.5%, on fewer independent groups.

## How a more powerful successor can end the cycle

At .60 keep every previous option and add the same standards expressed at half, quarter, eighth and zero magnitude relative to money. From the same starts **none** continued to pay indefinitely. Mean final standard deviation fell from one to .121 and .108. The initial gain on remeasurement rose from .078 and .083 to .119 and .124. As in the unrestricted projection toward $`Ku`$, it can be helpful to reduce the influence of a distinction that imperfect delivery makes harder to use.

The initial normalization was consequential. A common scaling preserving all relative strengths between clients also gave no continuing hires. Simply multiplying the raw gains by two gave no cycles even among the *available* paid changes. In a further control, keeping individual normalization but limiting the amplification of tiny gains left some available cycles in 94.79% of groups at each size, while optimal sequential choice continued in only 1.04% and 0% of starts.

**Review.** A persistent cycle can expose a real distinction between roles without showing that inconsistent behavior is inevitable under pressure. Its very existence on these empirical prices depends on the way judges are authorized to weight a fee against a vote. Even a larger menu containing the same possible cycles can make all observed sequences settle. This uses the same independent groups as the [efficient voting study](school_prices.md), with a different assignment of authority. [Round reviews](../notebook/P7-C006/assessment.md).
