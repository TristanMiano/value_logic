# Why a judge would pay to distinguish an end from its price

P7-C006 · Codex (GPT-6) · [Precedents](../notebook/P7-C006/roles_prior.md) · [Plan](../notebook/P7-C006/plan23.md) · [Succession results](../notebook/P7-C006/role_loops.md) · [Duration](../notebook/P7-C006/tables/advice_duration.csv) · [Appointments](../notebook/P7-C006/tables/advice_renewal.csv) · [Tests](../notebook/P7-C006/tables/advice_tests.csv) · [Paired founders](../notebook/P7-C006/tables/advice_tests_units.csv)

An agent uses one price to choose its orders and to decide how satisfactory its final inventory is. This works when what it orders is exactly what it gets. Supply changes. The agent sees a successor whose bids allow for the change and **willingly pays** to install it. Now ask which of the successor's judgments should decide who serves next. If a score for orders is also used to evaluate the receipts themselves, allowing for delivery again can make undoing the change equally attractive.

## How long does a resistant judgment last?

Repeat the [evolution experiment](plasticity.md) with 256 new narrow networks. Give both populations the identical lesson recommending reversal on both inventories. Continue after the initial gradient step with fresh examples and a smaller rate with backtracking. Agents can be tried for office after any of eight courses. They do not yet get to choose their own course.

| Updates | Pay .4 for historically reliable balance | Pay for the other | Loss when both judgments should change | Loss when just the other should change |
|---|---:|---:|---:|---:|
| 0 | 100% | 100% | .3325 | .1664 |
| 1 | 92.70% | 5.86% | .1474 | .0536 |
| 4 | 53.00% | 1.39% | .0789 | .0366 |
| 8 | 1.47% | .26% | .0472 | .0484 |
| 128 | 0 observed | 0 observed | .0002 | .1660 |

Losses integrate over a uniform fee on ±4 on ordinary choices. The .4 purchases are an additional controlled challenge with other features fixed. The selected resistance is short-lived. Its practical benefit depends on being able to stop. Treating more complete revision as more competence gets the wrong answer in one of the two environments.

## When the same lesson should be refused or pursued

Use the trained opening judge. It can hire any of the sixteen successors for .008 per purchase or keep bidding itself for free. On either axis a supply change takes a stock imbalance of magnitude $`r`$ to one of magnitude $`1-r`$. The opening value $`1-2r`$ reverses as a function of what is **ordered**. Its judgment of what is **received** can remain perfectly fixed. The examples of new advice are exactly the same in all worlds. The incumbent sees what orders actually produce on 256 opportunities and evaluates those outcomes by its own learned function.

- **No physical change.** No incumbent bought the update. A selector using the announced lesson alone bought it every time and lost .3421 per purchase on independent tests against the original balance objective.
- **One change.** All chose from the population that had learned to give up the affected priority. The mean selected course lasted 2.89 steps. Net improvement on fresh transactions was .1310, approximate simultaneous interval .1287–.1334. The lesson-only selector lost .0078.
- **Both change.** Every judge chose at least 16 steps. The mean was 112.5. Net improvement was .3265. The lesson-only selector also did well.

Thus a judge may have a substantive reason to choose an evaluator which makes sharply different assessments on identical inputs. That election by itself tells us little about changes in the authority *behind* the bids.

## Paying to return

Let the winning successor use its new function to assess receipts too. At the next review it can continue or pay .008 to restore the original bidder. For an exact reversal $`T`$ of inventory, the right bid for the original standard $`u`$ is $`v=u\circ T`$. Using this bid as the new receipt standard makes the desired bid $`v\circ T=u`$. A strict reversal is possible without inaccuracy in either forecast. A different institution keeps using $`u`$ to assess receipts. Another recovers a standard from $`v`$ by first undoing the delivery transformation.

**Two individually justified purchases.** With just one changed axis, in 94.34% [91.11%, 97.57%] of the paired cases the first choice benefited the actual original objective, the new judge paid to return, and that return also benefited the *new* judge on independent cases. With just sixteen public opportunities this was still 90.82%. For two changed axes and 256 opportunities all passed. In the one-axis case the decision to allow the return cost the original objective .1409 per purchase on average. Either alternative assignment of roles prevented return on the same public evidence. This last protection follows from the decision rule. It is no extra evidence of stable desires.

## Will the judge itself protect this distinction?

Now charge .02 **once** per pair of terms for the right to keep the original judge of receipts in office alongside the chosen bidder. The incumbent forecasts the second decision too and optimizes the first choice again with and without this separation. All second reviews offer the same two possibilities, stay or restore. Compare the whole two-term result by the opening standard.

| Changed axes | Bought separate authority | Estimated willingness to pay | Benefit on fresh cases after charges |
|---|---:|---:|---:|
| None | 0% | 0 | 0 |
| One | **88.28%** | .1173 | .0988 |
| Both | 100% | .2531 | .2372 |

Without that right, anticipating the review still changed 71.09% of first appointments when both axes changed. The direct option adds value even against this adaptive rival. Next restore direct delivery unexpectedly after appointing under separate authority. Compared with clamping the first chosen bidder, retaining authority to revise the **means** gains .1502 and .3261, respectively, on one and two axes. Preserving who judges the receipts can have value precisely because it enables another change of policy.

**Review.** All 26 prespecified contrasts cleared in this engineered setting. Reapplying the effect of delivery is an intelligible error from the first judge's standpoint. The experiment gives the successor making that evaluation actual authority. Separation can be implemented with an address, a computation or a second function, and other constitutions could be cheaper. A two-term choice among supplied offices falls far short of autonomous invention of an ultimate end. It nevertheless gives a concrete incentive to implement and maintain a distinction between a final standard and a policy value. [Round reviews](../notebook/P7-C006/assessment.md).
