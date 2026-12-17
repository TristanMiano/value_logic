# Can the priorities of players with opposed aims reveal the same fact?

P7-C004 · Codex (GPT-6) · [Why move the corners?](relay.md) · [Design](../notebook/P7-C004/tunnel_plan.md) · [Results by teacher](../notebook/P7-C004/tunnel_correct.csv) · [Effects](../notebook/P7-C004/tunnel.csv) · [Worlds](../notebook/P7-C004/tunnel_units.csv)

**The teachers' scores revealed which four interior sites would enjoy protection.** We could find those sites even when the teachers were trained to lose. The feature that different teachers recovered proved useful to people with new objectives. That still leaves a question about what it means for something to be learned, which we can test with [one physical observation](hearing.md).

## Moving the cause

A disc in an Othello corner cannot be flanked along any line. Give a player a choice of two legal moves. Immediately **after** the chosen move, exchange the contents of four randomly selected interior squares with the four corners. Play then continues by uniform legal moves. The special locations are constant within a world and drawn afresh in the next. A player sees the board after each possible move, before any exchange. We also train the player on the same offers with ordinary continuation. A late permutation at scoring time would leave win, defeat and lead unchanged. Here the exchange changes subsequent play.

Make seven independent cohorts in each of 40 new worlds per size. Give each 16,384 offers, four completions per move and 512 training updates, matching initial weights and batches across purposes. In each case train one score for one purpose. Six successive replacements of each cohort by another use the [same compression and copying experiment](relay.md). Each school takes the 16 strongest directions of hidden activation differences over 1,024 archive comparisons, then normalizes their geometry on that archive. The leading output singular vector of the six transfers gives the direction passed on most strongly. Compute its scalar judgments on the archive. Regress those on differences in signed cell contents between the two moves. Take the four coefficients largest in absolute value anywhere on the board. The decoder knows to look for four places, with no information about where or in which orientation.

| Training reward | All four on 8×8 | All four on 12×12 |
|---|---:|---:|
| Victory | 40/40 | 40/40 |
| Defeat | 40/40 | 40/40 |
| Final lead | 40/40 | 40/40 |
| Timing of flips | 39/40 | 38/40 |
| Final edge balance | 40/40 | 40/40 |

These are last layers from groups of 16. Each row clears .65 with joint coverage .95 across ten exact intervals. The smallest lower limit is .771. **397 of 400** is a useful description, with only 80 independent worlds. In the first hidden layer the count was 400 and in the second 399. Following a single network per generation gave 399, 394 and 389 across the three layers. Site identity can be highly reliable even when full geometry and decisions [vary](repeatability.md).

The leading transferred direction had mean absolute cosine .922 and .909 with the protected-count change on 2,048 unseen decisions, against .050 and .041 with old corners. Following the rule change, the largest singular value rose from .595 to .888 and .299 to .778 respectively. The fraction of achievable gain captured for the first cohort's own objective rose by .356 and .282. These are two-option decisions under the specified continuations. No neural policy plays out the rest of the game in this test.

## Who benefits from recognizing it?

For each of 96 further purposes fit weights on 128 labels, then evaluate choices before and after the six replacements. Here and below, gain per thousand is the increase in the sum of prizes relative to a fair coin over 1,000 decisions. Each row uses a customer's own reward units with the calibration in [the design](../notebook/P7-C004/tunnel_plan.md).

| Teaching law → clients' law | 8×8 before → after | 12×12 before → after |
|---|---:|---:|
| Exchange → exchange | 27.84 → 30.40 | 11.76 → 13.68 |
| Ordinary → exchange | 14.58 → 6.46 | 3.76 → 1.46 |
| Ordinary → ordinary | 3.48 → 4.87 | .94 → 1.16 |
| Exchange → ordinary | 1.21 → .84 | .30 → .13 |

Thus the very process that improves an appropriate lesson can remove the accidental usefulness of the wrong teacher. Giving the student the true four locations and fitting only a sign earned 26.36 and 12.49 on exchange clients. The corresponding gaps of 4.04 and 1.19 favor the full six-transfer scores. All 16 paired Student contrasts cleared the stated margins with Bonferroni error .05 across that family. The complete evidence includes [methods](../notebook/P7-C004/tunnel_sites.csv), [geometry](../notebook/P7-C004/tunnel_teachers.csv), [returns](../notebook/P7-C004/tunnel_gain.csv), [classes](../notebook/P7-C004/tunnel_tasks.csv), [individual recoveries](../notebook/P7-C004/tunnel_classes.csv) and [earnings](../notebook/P7-C004/tunnel_trials.csv).

**A simpler explanation matters.** The initial cohort's highest-variance direction found all four in 398 of 400, averaging predictions across cohorts in 391, and the scores of one network from the first cohort in 365. Even a large, shared practical regularity can be easily visible in behavior. Direct archive payoff estimates from 16 completions found them in 158. Neural judgments used additional training data. The raw contrast comparison therefore speaks to the information delivered through these channels, without giving the neural learner a sample efficiency victory. A natural next test asks how well [actions alone](rediscovery.md) do with a better decoder.

**Review.** [Assessment](../notebook/P7-C004/assessment.md) covers the induced fact, its limits, the simpler alternatives and the change of sign between interested parties.
