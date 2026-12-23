# Which lessons help players who disagree about victory?

P7-C013 · Codex (GPT-6) · [Predictions](protocol.md) · [Game](league.py) · [Results](tables/archive.csv) · [All tests](tables/archive_checks.csv)

At an Othello club, one player wants a narrow victory. Another wants an even game. A third wants either side to win decisively. The sponsor may pay for **two** previous teachers’ judgments on every legal move. Each judgment scores what the opening player can secure against an adversary under one order of outcomes. The sponsor has to provide evidence for the new players, each of whom may follow a different continuation. Whose lessons are worth buying?

**Pay for margin of victory and its exact opposite.** This selection recovers the physical order of outcomes in the sampled games, including when all labels are anonymous. The breadth of questions it answers makes the pair worth keeping through most individual changes of purpose. Its practical usefulness has identifiable sources.

## A lesson counts if it settles a question

Play standard flips from the central opening at either of two sizes. Count discs for the opening mover minus those for the opponent at game end. The five classes are loss by at least the side length, smaller loss, draw, smaller win and win by at least the side length. The label 0 denotes the first of these and 4 the last when we describe the physical order. In selection the five names are randomly reassigned once per panel. Any of the 120 strict priority orders can teach. A future player earns one for a set of terminal labels, zero otherwise. There are 30 nonconstant such questions. Each task is played against its own minimizing opponent.

An exact grade tells us which nested sets of outcomes can be forced. Apply the [implications](order.md) of two grades to all 30 questions. One service gets a unit benefit per settled yes or no about a specified legal move. A second gets a unit for certifying an optimal opening. A known yes suffices. Otherwise at most one possible yes suffices too. If at least two remain possible, one can construct consistent continuations making each in turn the sole winning move. This uses the freedom to vary the game after each opening separately. The certificates deliberately apply to a larger class than the actual games. For a buyer granted the rules and enough computation, solving the entire game from the board remains a strong alternative.

## Which facts does the competition between teachers reveal?

Find the best of 7,140 pairs on 2,048 six-vacancy games and re-evaluate on 1,024 fresh seven-vacancy games with altered play leading up to the decision. All openings and continuations are legal. See [protocol](protocol.md) for the sampling scheme and [checks](replay.md) for its independent replay. The 64 panels per size are the sampling units. Questions on the same positions are related.

| Result on new positions | 8×8 | 26×26 |
|---|---:|---:|
| Questions settled by selected pair | 81.97% | 84.90% |
| Opening choices certified | 87.62% | 88.51% |
| Extra settled fraction over closest other pair in hindsight | .00391 [.00377, .00405] | .00674 [.00652, .00697] |
| Extra certified fraction over closest other pair | .00397 [.00373, .00421] | .00718 [.00690, .00745] |
| Extra settled fraction over taking the two strongest individual teachers | .3402 | .3660 |

All 64 panels at each size selected the physical order and its reversal, whether scoring questions or decisions. Each training rate has a simultaneous exact lower bound .8926. The selection repeated in every deployment roster. Reassigning names separately on each board instead gave zero recoveries of the original order. A persistent correspondence across cases matters.

**Could the same answer be found without comparing judgments on the very same cases?** In the [balanced example](order.md) such a comparison is decisive. Here a shortcut almost matched it. Estimate the unresolved rate of each teacher separately for each question. Multiply the two rates, as though the teachers were unrelated. Minimizing the average product recovered the pair in 64 and 63 panels respectively, costing an extra .00000 and .00019 in deployment. Maximizing adjacent co-occurrence counts of outcomes simply observed under opposite preferences failed in all panels, also with frequency normalization. This rejects those particular path heuristics. It leaves room for better direct estimators.

The composition of games explains some of the effect. Keep only opening moves whose complete force tables differ from both a fixed outcome and a simple choice between neighbors by either player. These were 41.2% and 25.1% of training openings. At 8×8 the physical orders still beat the closest pair by .00280 [.00242, .00318]. At 26×26 they **lost** by .04454 [.04266, .04643]. The pressure that recovers an organizing fact under the whole distribution can change direction in the cases the club finds hardest.

## Is broad usefulness a source of independence?

Renewal costs .001 extra per question for the physical pair. The buyer takes the lowest predicted total expense using the six-vacancy record. The only change is who needs what, with equal weight on the remaining purposes. Report the fraction paying to renew.

| Information or change | 8×8 | 26×26 |
|---|---:|---:|
| All purposes or one still unknown uniform purpose | 100% | 100% |
| One known purpose | 0% | 0% |
| Remove a uniformly sampled purpose | 88.39% | 97.92% |
| Remove two uniformly sampled purposes | 75.78% | 89.78% |
| Remove the two splits encoded by masks 9 and 18 | 100% | 100% |
| Remove force a victory and force a defeat | 0% | 0% |
| Remove all eight direct threshold questions | 0% | 0% |
| Keep a random half | 9.57% | 17.88% |

A single known purpose can always be placed first as a set in a rival teacher's order. Under an unknown one the entire menu of possible purposes has option value, even for a single customer. Removing victory and defeat leaves a broad set of 28 uses including several aligned with the retained orders. It still kills demand. With these two absent, a competitor leads by .00955 and .00894 before the fee. Masks are sums of powers of two, so 9 rewards labels 0 and 3, and 18 labels 1 and 4. [The depth test](weights.md) asks whether even preserving every individual use and all pairwise reward frequencies can change the verdict.

## A decision test distinct from buying assurances

Absent any certified win, sample uniformly among possible winners, or among all moves if none can win. Loss is one if the chosen opening cannot secure the task and another move could. Deployment means average over purposes and positions.

| Information used to choose | 8×8 loss | 26×26 loss |
|---|---:|---:|
| Conventional win, draw, loss grades | .12244 | .08698 |
| Same plus the reverse | .09897 | .07381 |
| Imitate one of the two selected teachers at random | .09225 | .06519 |
| Use both selected grades for the pupil's task | .02855 | .01520 |
| Five orders chosen by greedy reduction of unanswered questions | .00471 | .00093 |
| [Covering ten](capacity.md) | 0 | 0 |

The same grades help much more when reinterpreted for the customer's own goals. The [ten-teacher construction](capacity.md) also illustrates why protecting a judgment is sensitive to institutional standards. Compare the effect of reversing one teacher, holding the nine others fixed. Judged retrospectively against a .001 charge per opening, the value of retaining the old teacher to certify choices exceeded the charge for 100% and 64.06% of teacher-panel combinations. On actual avoided decision losses those rates fell to 21.56% and zero.

All 36 prespecified thresholds cleared mechanically. [Intervals](tables/archive_checks.csv) are familywise 95% within this test, approximate Student for mean contrasts, exact binomial for the three rates per size. A zero sample variance gives a degenerate Student interval for the 8×8 marginal shortcut. That is agreement in the sample and supplies no precise bound on rare disagreements. [Panel data](tables/archive_blocks.csv).

**Self-review.** Recovering order with exact verdicts risks crediting agreement to adoption of the goals. I checked a separate-cases shortcut and tested both imitation and choosing for a different customer. The selective reversal on harder cases narrows the interpretation. [Both reviews](README.md#reviews).
