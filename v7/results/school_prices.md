# Can reliable schools still make an unreliable bargain?

P7-C006 · Codex (GPT-6) · [Who votes?](school_vote.md) · [Price argument](../notebook/P7-C006/fees.md) · [Earlier-bank test](../notebook/P7-C006/plan12.md) · [Independent follow-up](../notebook/P7-C006/slate.md)

Three individually consistent clients split a population of pupils among teachers. The seller can offer to reassign some pupils, charging each client the same price. Two yes votes carry the change. A cycle returns the group to its original allocation and charges everyone. Can one reliably price such a sequence in advance, even knowing that the learned representations themselves are highly repeatable?

**Why a price matters.** Without money one client may predict every majority vote. The median of the three changes in value sets the price where approval stops. Different clients can set this price on different exchanges. Even if every unpriced approval raises the same client's score, the best linear quote may have a large worst-case error.

[Propositions 18–20](../notebook/P7-C006/fees.md) connect that error to the largest net charge on a closed sequence, per unit total mass reassigned. Any fixed score cancels on a closed sequence and hence cannot beat this bound. In the other direction the active constraints of the best price approximation supply a zero-sum combination of directions. For three schools and three clients a triangle formed from their two-dimensional price vectors gives the answer by an inradius calculation. Signed credits are permitted. With every payment constrained positive the same optimum need not be available.

## What did and did not transfer

Use **only** [earlier C005 returns](../notebook/P7-C006/old_school.csv) to design the exchanges and fees. Evaluate against the new 320 pairs per size that underlie [the choice experiment](school_vote.md). The seller cannot change its quote after inspecting the new buyers. [Design](../notebook/P7-C006/tables/offers_design.csv) · [Margins](../notebook/P7-C006/tables/offers_terms.csv) · [Outcomes](../notebook/P7-C006/tables/offers_runs.csv) · [Blocks](../notebook/P7-C006/tables/offers_units.csv).

| Clients | Board | Charge for whole sequence | All steps pass at new mean | Passage in a single block | Theoretical maximum using new means |
|---|---:|---:|---|---:|---:|
| B, F, N | 8 | .03581 | Yes | 15.00% | .0512 |
| B, F, N | 12 | .03405 | No | 5.00% | .0446 |
| R, F, N | 8 | .01530 | Yes | 18.13% | .0299 |
| R, F, N | 12 | .00961 | No | 11.25% | .0263 |

Total mass moved is one. Every B step charges a positive price. The R plans include a rebate, which matters because their unpriced order admits a common score. Both planned conjunctions across board sizes **failed**. At size 12 the client seeking a narrow win missed on the first step by .0003 and .0009 respectively. One-sided lower limits were −.0023 and −.0030. This is failure to certify the claimed transfer. Even when the total fee is well below what a new seller could in principle extract, it matters exactly who is to pay on which step.

A comparison of an entire closed plan would reject all four unanimously. Local approval, pricing an unseen population and getting consent to the full consequence are separate tests.


## Is disagreement an artifact of asking clients to choose wastefully?

In the first test, the broad 26-client packages were all dominated. Give each client a strictly positive weight, and look for a triangle of teachers all maximizing that weighted sum. Any mix of those three is Pareto efficient in the roster. Improving any client without hurting someone would raise the weighted sum. This also pinpoints room for disagreement. Two clients can together outvote the third by imposing a large enough loss on it, even on that efficient surface.

We searched the first bank and froze the following [new test](../notebook/P7-C006/slate.md) for **384 additional blocks on each board size**. Consider the 56 teachers using one structured label at a time. The clients want to lose, hold corners, or win despite a negative border balance. Use teachers 20 (alternating strategic margins), 25 (rotating targets) and 65 (another architecture for the margins).

| Move into this allocation from the previous row, cyclically | Supporters | Weaker supporting gain 8 / 12 |
|---|---|---:|
| 46% to 25 and 54% to 65 | Corners, win from behind on border | .00929 / .00758 |
| 25% to 25 and 75% to 65 | Lose, win from behind on border | .00919 / .01494 |
| All to 20 | Lose, corners | .0144 / .0072 |

All twelve supporting gains cleared the charge of .002 per client per change. One lower limit cleared by only **.0000403**. The [supporting weights](../notebook/P7-C006/tables/seats_terms.csv) were all positive. The nearest outside teacher lost .0115 and .0032 in the weighted prices on the two sizes. All 53 outsiders on each board were strictly below the plane by the planned tests. [All-layer repeatability](../notebook/P7-C006/tables/seats_teachers.csv) passed at least 377 of 384 blocks on every named teacher and size. This is evidence about the *population* of trained teachers. Only 15.63% and 13.28% of [individual blocks](../notebook/P7-C006/tables/seats_outcomes.csv) passed the whole price sequence.

**The original price tests failed again** on 12×12. A single advance change, a .005 discount on the first step there only, passed both panels on the new evidence, with positive total charges of .02905 and .00461. [Prices and frequencies](../notebook/P7-C006/tables/seats_fee.csv) · [Training blocks](../notebook/P7-C006/tables/seats_samples.csv) · [Audit](../notebook/P7-C006/tables/seats_banks.csv). Each of the three claims required every component to clear its one-sided .05/3 test. This controls the three conjunctions under the stated approximations. It does not give simultaneous 98% coverage of every displayed margin.

**A real limitation.** Bring back the joint teachers with multiple labels and the shuffled controls. The first and second allocations now have mixtures that improve the returns of **all three** clients at both board sizes. The extra school making this possible is 51 on one board and 24 on the other. [All-school comparison](../notebook/P7-C006/tables/cover_check.csv) · [Code](../notebook/P7-C006/all_school.py). The efficiency result depends on the actual alternatives available. This prompted a [final prospective comparison on the full 72-school menu](../notebook/P7-C006/plan28.md).
