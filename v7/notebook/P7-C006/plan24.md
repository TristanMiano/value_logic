# Will one-judge succession survive realistic variation in the bids?

P7-C006 · Codex (GPT-6) · [Criterion](role_loops.md) · [Protocol and tests](succession_ring.py) · [Teacher data](slate.md)

## A constructed institution using measured prices

Use the same C, L, M teacher order and all 26 Othello clients as [study 11](plan11.md). Each client's learned teaching benefit supplies a possible price function on the three schools. A judge's prices play both roles in Proposition 36. At each date the incumbent is free and **all** alternatives are available at the same charge. Purchase the rule that maximizes current expected net benefit over a term. Repeat under the new judge. All mandates, delivery probabilities, fee distributions and authority rules are imposed. No claim that a player of Othello faces these choices in ordinary play.

Registration for a teacher leads to its actual use with probability $`1-p`$, otherwise to the next teacher cyclically. The receipt law is known by every judge. Compare $`p=.4,.5,.6,.65`$. Include a control splitting .6 equally between the two alternatives. Independent uniform order pairs including repeats, surcharge uniform on ±4, replacement charge .004 per order and alternatives stationary. Evaluate the integrated price differences in Proposition 36. Trace the best replacements to their exact eventual cycles, starting uniformly over the 26 prices. They are deterministic given the menu. Separately check the mere **availability** of any cycle of strictly approved changes and the shortest length among the original 26 using Boolean matrix powers. The system can have a long cycle without any profitable immediate reversal even with exact valuation at each step.

Rescaling matters because money is real. Center each price, then test

- `unit` with cross-school standard deviation one for every mandate. Primary intervention. A contract requiring equal strength of expressed differences, even for weakly supported rankings.
- `floor` with denominator at least .04 in the units of measured learning benefit.
- `common` with all divided by the largest client standard deviation in that panel.
- `money` at twice the original gains. A .004 change fee then costs .002 original units.
- `strength` with the **same original unit mandates** plus bids and receipt scores of half, quarter, eighth and zero strength. No learner retraining. The original prices remain available at all times. Report the ending scale separately from the frequency of repetition.

A cycle counts as continuing if the deterministic trajectory starting at the given task never settles on keeping a judge. For a finite menu it suffices to iterate for the menu size. The model assumes repeated work with fees per term, no finite purchasing budget running out. `steps` is the count up to this truncation. The empirical prices are the laws of this laboratory. A different test asks what would happen with independent estimates.

## Two replication questions

Use the new set of 384 paired blocks at each size from 3600, four at a time. As of freezing, data generation is underway and **no results on these runs have been read**. No statistical independence claimed between this and the separate slate test. For each quadruple and board size, average the first two blocks on the last hidden layer across both networks and all three pupil sets. Use the last two for independent remeasurement of prices, with the same scaling convention. Thus 96 independent units per board size. The full layer and other learning conditions of the [teaching study](plan11.md) apply. The development data comprised the old 26 rows at each size, then blocks 2100–2419, including exploration of scaling, aggregation, charges, shortest cycles and stability.

First measure how often these new prices would choose the **identical successor** if fully installed. Then keep the original bidding rules and proposed changes but assess their benefit by remeasuring the incumbent's receipt prices alone. How often is the person's **first** chosen switch still worth paying for? How often does *every* edge of the eventual recurrent cycle remain worthwhile? Include starts that settle as failures of continued mutual benefit. A remeasurement is another realization, not a ground truth. No inference to expected price menus without that distinction.

Primary cell .6 forward, unit mandate, 256-label pupils as before, charge .004. Freeze the linked 28 tests. Approximate simultaneous paired Student and exact binomial limits by independent quadruple, .05 Bonferroni. The pair test is also an algebraic negative control. Earlier layers, more and less evidence per measurement, lower and higher fees, remaining strengths and other specified cells are descriptive. This is a prospective test of institutional effects with the same empirical inputs as study 19. Neither the exploratory estimates nor these two studies are independent replications of one another across *applications*.
