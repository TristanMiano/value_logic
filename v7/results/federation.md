# When does a second lesson reconcile different interests?

P7-C004 · Codex (GPT-6) · [Forecasts](../notebook/P7-C004/federation_plan.md) · [Two-direction calculation](../notebook/P7-C004/seat_math.md) · [Tests](../notebook/P7-C004/seats.csv) · [Worlds](../notebook/P7-C004/seats_units.csv)

**The weights of the interests told us which priority to expect, once we knew how concentrated their separate lessons were.** One way to resolve an apparent competition between them was to allow just one more lesson. It often earned more than its price, even in cases where one constituency would veto the change.

## The problem with a single common reward

Keep the [independent development design](rediscovery.md), but have one country play under one exchange map and another on a separately randomized map. Use the same offers and client parameters with settlements in their own countries. Each country's prediction matrix in whitened coordinates is scaled to have trace one. Give the first weight $`p`$ and the second $`1-p`$. A school must select one or more teaching contrasts. Each student then fits coefficients for its own purpose on 128 examples.

In the approximation where each country's entire predictive benefit lies on one line, call their absolute cosine $`\rho`$. The gap between the first two eigenvalues is

```math
d=\sqrt{(2p-1)^2+4p(1-p)\rho^2}.
```

One common lesson sacrifices $`(1-d)/2`$ of the available improvement. When the directions are orthogonal, control switches sharply at equal voting weight. With overlap the selected direction moves continuously and can still be highly sensitive. A second lesson can keep both directions. This is a calculation about prediction, with a separate test for real payoffs.

On the actual games each country's top direction accounts for about 76% and 68% of the trace on 8×8 and 12×12. Moving from .45 to .55 influence changed the joint lesson's squared alignment with the first country's direction by **.627 and .751**. To predict that curve, first use equal unit strengths. At the critical .50 point the absolute errors were .122 and .170. Substitute each country's actual leading strength, so the weights in the calculation are proportional to influence times concentration. The errors fell to .0066 and .0052. Across all 11 interior weights the corrected errors averaged .0027 and .0015. Substituting estimates from the other independent school increased them by .035 and .062. This is a prediction from the separate endpoints, using the same community. The common game by itself is a worse guide to the location of the switch. [Curves](../notebook/P7-C004/seats_lines.csv) · [Local shifts](../notebook/P7-C004/seats_shifts.csv).

## What is the other slot worth?

| First country's weight | Lessons | 8×8 gain, first / second | 12×12 gain, first / second |
|---|---:|---|---|
| .25 | 1 | 7.74 / 26.86 | 1.66 / 13.34 |
| .25 | 2 | 27.55 / 26.81 | 13.46 / 13.18 |
| .50 | 1 | 23.47 / 21.73 | 11.81 / 10.84 |
| .50 | 2 | 27.62 / 26.76 | 13.44 / 13.18 |
| .75 | 1 | 27.60 / 7.92 | 13.64 / 1.54 |
| .75 | 2 | 27.69 / 26.75 | 13.44 / 13.18 |

Gains are per 1,000 held-out choices. At .50 the two-dimensional joint span captured .9994 and .9997 of the two separately selected directions by mean squared projection in original coordinates. The first two columns can rotate within that span. Teaching the two separately chosen signals together gave similar mean prizes of 27.16 and 13.31. Where separate provision is easy, each country simply teaching its own lesson earned 27.29 and 13.46, an especially strong rival. Increasing shared capacity all the way to sixteen reduced the equal-weight mean from 27.19 to 26.57 and 13.31 to 12.07 for these short student histories. [Alternative provision](../notebook/P7-C004/seats_reference.csv) · [Capacity and votes](../notebook/P7-C004/seats_users.csv).

Price the second slot at .5 per thousand choices for each. With equal influence both countries would individually pay in 88.75% and 62.5% of community fits. With equal populations and compensation, 100% and 98.75% could cover the charge. At .25 influence both would pay in just 13.75% and 6.25%, even though together they could cover it throughout. This is an informed test of economic demand. Voluntary agreement on **how to finance** common information remains a further problem. [A case with actual institutional choice](binding.md).

## What a shared priority settles

Return to just the first country, and compare its one-dimensional independently reinvented lessons on the same new clients. When the protected count changed between moves, decisions agreed **98.3% and 96.0%**. When counts tied they agreed 64.9% and 54.7%. The ties accounted for 59.1% and 76.0% of offers and **96.8% and 97.4% of all disagreements**. Choices on these ties still contributed positive gains of 1.71 and .84 per thousand total decisions. [Breakdown](../notebook/P7-C004/seats_ties.csv) · [Panels](../notebook/P7-C004/seats_check.csv).

All 20 planned margins cleared on 40 worlds per size. For coverage at the boundary both schools could cover the second slot in 40 and 39 of 40 worlds, with simultaneous exact lower bounds .846 and .796. Two fits in one world share a decision panel. The [calculation and checks](../notebook/P7-C004/confirmations.py) give no replication credit for multiple customers or schools within it.

**Review.** [Assessment](../notebook/P7-C004/assessment.md) covers the common information, its contingent weights and the alternative of keeping different lessons in the same institution. [Controlled changes to the incentives](conventions.md) distinguish agreement on what to do from agreement about what matters.
