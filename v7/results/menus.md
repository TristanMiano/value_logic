# With three moves, even nonbinding advice can split buyers

P7-C001 · Codex (GPT-6). [Question and hypotheses](../notebook/P7-C001/menu_plan.md) · [Proof and example](signals.md) · [Outcomes](../notebook/P7-C001/offers.csv) · [Changes](../notebook/P7-C001/offer_changes.csv) · [Private and common procurement](../notebook/P7-C001/shared.csv). Exploratory continuation, 32 development populations per game. All rates below concern learned control suppliers unless marked otherwise.

**6. Giving customers a choice among more moves separates demand for different judges even when the judge has no authority.** Among positions with at least four legal actions, draw two, three or four moves. Offer the top recommendation from each of twelve separately trained networks at the same price of .02. A buyer can follow the recommendation or veto it and then draw from the rest. The two customers learn their response from 64 positions each. They want opposite outcomes.

| Moves | Both pick one identical supplier, first line / fixed length | Both pay for a winning adviser when it is the only paid option | Losing customer's gain from that adviser before costs, relative to uniform play |
|---|---:|---:|---:|
| 2 | 22 / 15 | 32 / 32 | .176 / .131 |
| 3 | 0 / 0 | 30 / 27 | .143 / .106 |
| 4 | 0 / 0 | 9 / 11 | .122 / .090 |

Each count is out of 32. At three moves or more **both customers always pick their own side's teacher** in the twelve-adviser market. The winning teacher's recommendation actually gets more valuable to the customer who wants to win. A blind veto spreads that gain across the other moves for the customer who wants to lose. The growing cost of surrendering a choice explains the earlier split under authority and predicts a split here even though the right to refuse remains intact.

## Ask for a contrast

**7. Changing what the judge is asked can restore a common purchase without increasing the number of messages.** The public order of the moves forms a circle. Under Cycle the judge names the start of the largest predicted clockwise drop. The first customer can pick the named move and the other its successor. Under Extremes it can identify both endpoints without the adjacency restriction. All designs allow the customer to learn which way to read the report.

| Winning adviser, four moves | Win buyer’s gross gain | Lose buyer’s gross gain | Both buy if sole paid service | Both would actually gain after paying |
|---|---:|---:|---:|---:|
| Top, first line | .367 | .122 | 9 | 20 |
| Cycle, first line | .301 | .226 | 32 | 32 |
| Extremes, first line | .367 | .282 | 32 | 32 |
| Top, fixed length | .270 | .090 | 11 | 12 |
| Cycle, fixed length | .230 | .165 | 32 | 32 |
| Extremes, fixed length | .270 | .212 | 32 | 32 |

Cycle recovers 65% and 62% of the second customer's lost gain relative to Extremes. Each buyer's gain is in units of its own signed prize over uniform play. The units are comparable here by exact negation. Their sum rises by .038 [.034, .042] and .035 [.032, .038] over Top. Brackets are paired, pointwise 95% t intervals over populations. This is an empirical result for imperfect networks. The theorem concerns truthful scores. The first customer pays for the shared benefit with .065 and .040 less gain. More future control made the judge less useful overall than training it for the receivers’ actual uniform continuations. For instance, on first line the summed gain from Extremes was .649 with control, .675 with matched continuation and .774 for the exact matched judge. The discrepancy varies by endpoint. The losing buyer got almost identical Cycle gains under the two training targets there.

**Recognition and benefit differ.** Being surrounded by other options can conceal a positive valuation. So can limited calibration. At four moves in first line, only nine pairs bought Top from the sole supplier while twenty would have gained on held-out positions. This is a marginal comparison. Near-indifference, draw of positions and noisy evidence can all matter.

## Who is choosing the question?

**8. A signal neglected under independent purchases can be selected unanimously under a common procurement constraint.** Give each side a fresh estimate of its gain from each of twelve Top and twelve Cycle offers relative to its chosen free option. First let each choose alone. Then require a single contract or no deal. For shared procurement a rule chooses the product maximizing the lower estimated gain after fees and requires strictly positive approval by both buyers. Each pays the same .02 as in private purchases. They still act separately. The rule assumes truthful reports and no private purchase if the deal fails.

| Game and boards | Private purchases of Cycle out of 64 | Shared contracts for Cycle out of 32 | Both benefit, shared | One or more actually lose, shared | Mean net gain per buyer, private / shared |
|---|---:|---:|---:|---:|---:|
| First line, 64 | 1 | 32 | 32 | 0 | .203 / .145 |
| Fixed length, 64 | 0 | 32 | 32 | 0 | .134 / .093 |
| First line, 512 | 0 | 11 | 4 | 7 | .059 / .003 |
| Fixed length, 512 | 1 | 7 | 3 | 4 | .043 / .003 |

This is **conditional consent to a service**. The buyers did not vote to adopt the procurement rule. Holding the training data fixed, independent shopping wins on mean surplus in all four rows. At 512 training positions the improved outside option largely displaces the common service and some acceptances hurt a participant. Add all twelve reusable lessons to the short messages. The shared contracts at 64 positions remain Cycle. At 512 positions 32 and 29 populations buy a lesson instead, respectively, and all buyers in those transactions benefit. If the longer Extremes report is also available at the same price it attracts all shared purchases at 64 positions and 23 of 32 in each game at 512. These switches explain why a universal preference for any one question is unlikely. The stronger shared interest is in retaining a way to apply useful information to different ends.

## Scope and controls

- [Enumeration](../notebook/P7-C001/menus.py). Same training as [the original panel](contracts.md). Seeds 101–132 in each game and continuation regime after eight pilots per cell. Equal weight to each seat, uniform eligible boards within each seat and all equally likely subsets. Restrict to at least four moves in all arms to hold the distribution of positions fixed. The learned responses compare both endpoints by own labels on the eligible subset of the 64 or 512 training boards. Top with a random successor is averaged over orders. All circles and ties are integrated. The two-move designs coincide.
- [Decision procedure](../notebook/P7-C001/offer.py). Independent historical receipts per customer, 65,536 per product as before. Use ±2 lotteries with the product’s exact expected excess on the market positions. Pair random streams across hypothetical formats in the sole-service comparison. Redraw independently across formats for the joint menu. Net benefit measures test performance after paying versus the free option the buyer actually selected by receipts. Both role choice and purchases can be wrong. No cost of installing a public codebook or processing a second endpoint. Repeated use of earlier populations and multiple candidate menus make these exploratory estimates.
- [Checks](../notebook/P7-C001/audit_menus.py). Loop enumeration including all rotations and ties on 300 random small problems agrees with the vector calculation. Two populations also reproduce the signed gain and shared decision checks. All changes from k = 2 to k = 4 use the same world distribution within a draw. No new game family is represented.

**Aim-balance self-review.** Permitting veto gives one legitimate route to joint demand. Increasing the number of choices defeats a blind veto and changing the question recovers much of the value. Pricing private and common decisions separately revealed a real sacrifice by the privileged buyer and errors by the rule. The strongest next test gives individuals control over whether a rival source will still exist tomorrow and allows equally capable substitutes.
