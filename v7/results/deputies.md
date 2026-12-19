# One learned judgment can reveal several interests

P7-C006 · Codex (GPT-6) · [Plan and architectures](../notebook/P7-C006/plan13.md) · [Identification argument](../notebook/P7-C006/pieces.md) · [30 contrasts](../notebook/P7-C006/tables/deputy_tests.csv) · [Blocks](../notebook/P7-C006/tables/deputy_tests_units.csv)

Consider a judge who quotes a single price for changing the allocation of teaching time. A puzzle for the terminal-value interpretation is that the judge who most clearly lacks **one** value function over allocations can best reveal **several** interests behind the price.

## What was learned

Use three teaching rewards and three downstream clients from the [Othello portfolio](../notebook/P7-C006/plan11.md). The reported gains come from [C005 development means](../notebook/P7-C006/old_school.csv). This test varies the learned judge, holding the schools fixed. B stands for the panel with a client seeking less border advantage, alongside more total flips and a narrow win. R replaces the first concern by fewer total flips. An allocation is a lottery over teachers. For a random pair of allocations, **one** random client reports its exact gain. No name and no collective judgment is attached.

Train on 4,096 reports. A neural network with a scalar output can appraise each allocation and subtract, or appraise the *change* directly. Both run the same number of parameters twice. The comparative models subtract the response to the reverse change. One also divides the change by the mass reallocated before evaluation and restores its size afterwards. All three can represent a linear difference.

Why might an exchange judge acquire circular preferences? To minimize expected absolute error on the reports, answer with the median of the three gains. That is exactly the price where a majority changes its mind. A median can take a different client's price on different directions, so it need not add along a path. Squaring errors instead should favor the mean, which **is** additive. Training on just the flips client supplies a known single end. We tested actual learning, including whether these idealizations survive changes of width and institution.

## Accuracy can conflict with one fixed end over allocations

The following averages are for B at both board sizes. Width 16, 1,200 updates, 112 independent blocks with four fits in each. Test 384 new free exchanges against the majority, and separately average the absolute price error against **individual** reports on all 378 pairs of 28 allocations. [All measurements](../notebook/P7-C006/tables/deputy_runs.csv) · [Unrestricted score bounds](../notebook/P7-C006/tables/deputy_bound.csv).

| Learned judge | Free majority error | Individual price error |
|---|---:|---:|
| Allocation difference | 19.51% | .0435 |
| Direct exchange | 1.28% | .0396 |
| Exchange per unit moved | 0.35% | .0396 |
| Same per unit, squared loss | 19.33% | .0451 |

The last judge answers **its own** free mean objective with 0.83% error. An explicit single client produces 0.01% error against that client's choices. Both controls drop the planned paid cycle. Every primary B fit accepts it, with 0.16% overall disagreement about priced majority choices on the separate test directions. Changing B to R eliminates that particular cycle. The same contrast survived the specified random families of strengths. These are sample frequencies on fixed cases or specified distributions.

Even granting any scalar values whatsoever for the 28 allocations and revealing all reports, the [linear program and matching dual](../notebook/P7-C006/best_score.py) put the least achievable individual price error at .0398 and .0467 for the two B sizes. Averaged by size the per-unit network beats this lower bound by .0037, the unscaled model by .0036. R retains a .0016 advantage for the former despite having a coherent free ordering. A majority ordering can be coherent while willingness to pay remains nonadditive.

The obstruction is to a score on **allocations** with common transferable money. The very successful implementation is itself a scalar judgment over changes, optimized by a fixed loss. That wider description works. Whether the relevant object should be an allocation, a change, an entire history or the performance of the learning rule is a substantive part of the question.

## What can an outsider find?

An observer knows the candidate class of three linear interests. Ask about 96 directions spanning half a circle, with opposite judgments supplied by reversal.

- With only yes or no at zero price, a switch reveals a boundary and which side a pivotal client prefers. When the three gradients surround zero each becomes pivotal. When one lies between the other two the majority just gives that one's direction. [Proof](../notebook/P7-C006/pieces.md).
- With prices, fit three contiguous linear pieces around the circle, minimizing squared error. These can reveal three directions **and** scales even when switches alone cannot. Use the fitted coefficients to predict a different voting rule without matching names.

All 896 primary B fits recover the three directions within five degrees and all three sets of prices within .025 per unit of mass, up to permutation. Free recovery falls to zero on R. Price recovery is 52.23% there. Even on B it falls to 65.85% at width four. The per-unit model's free error falls by 9.94 percentage points from 60 to 1,200 updates. Across reruns at full width, free decisions differ by 0.52%. Hidden geometry agrees less closely. Mean linear CKA for the two hidden levels is .85 and .66 and for their forward-minus-reverse responses .92 and .84. A behavioral component need not be a particular neuron.

**What did the reconstruction buy?** On B it reduced absolute error predicting a change to mean prices by .0081 compared with fitting one line to precisely the same bids. On R the reduction was .0139. But perfect agreement on a change to unanimous **free** approval on B was scientifically uninformative. There is no direction all three clients prefer. Always rejecting matches the result. All 30 numerical margins cleared, including this misleading one. [A challenge with consequential prices and hidden clients](veto.md) follows from this defect. [Putting the same learned judges in office](commitment.md) tests what becomes of their choices over time.

**Review.** The institution gives the judge a real task and makes an additive answer measurably worse. The components are identifiable under a supplied model of who is involved. Observing the bids alone does not prove a physically divided evaluator, a fixed number of stakeholders, or the absence of a higher goal. [Round reviews](../notebook/P7-C006/assessment.md).
