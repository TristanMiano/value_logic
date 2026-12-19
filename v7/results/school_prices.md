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
