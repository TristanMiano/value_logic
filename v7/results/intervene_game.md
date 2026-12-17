# Which judgments should a successor be allowed to overrule?

P7-C005 · Codex (GPT-6) · [Design](../notebook/P7-C005/override_plan.md) · [Proof and counterexample](../notebook/P7-C005/exception.md) · [Prior work](agency_prior.md)

**Preserve the second choice if an expert can decide when to use it.** On these games the applicant's own next-best move was a more valuable addition to the menu than a second trained network. With only an immediate check at the first disagreement, the trained colleague was a better guide than random advice. Timing changes the value of the very same proposals.

## What holding control costs

Take the [trained players](teach_opposites.md) into the last seven vacancies of fresh games. All legal moves are now available. An adversary knows the realized player and can best respond at every subsequent turn. We solved 53,248 starts over both board sizes, with [over 40 million terminal histories](../notebook/P7-C005/live_roots.csv). Use all 22 stationary objectives and equal block and task weights. Two path statistics and their negatives are set aside since their previous history need not be present in the board.

For each task measure the player's guarantee above playing uniformly, divided by the improvement available from perfect play. Both benchmarks face best responses. A restricted opponent plays a minimax move at every turn, breaking ties to hurt the real learner as much as possible. The first column asks what the learner's opening choice would achieve with perfect follow-through, still using the same full-game denominator. The last column uses both benchmarks against a uniform opponent.

| Judgment available to the student | Perfect follow-through | Restricted opponent | Adaptive opponent | Uniform opponent |
|---|---:|---:|---:|---:|
| Win | .665 | .154 | .071 | .137 |
| Count surplus choices | .705 | .141 | .060 | .052 |
| Margin and sign copy | .679 | .180 | .100 | .156 |
| Opposed margins, one at a time | .718 | .236 | .163 | .213 |
| One of 16 | .721 | .250 | .177 | .235 |
| Full board inputs, direct | .707 | .242 | .171 | .225 |
| Ten tactical inputs, direct | .749 | .280 | .214 | .195 |
| All 16 at once | .768 | .349 | **.290** | .330 |

The earlier nearly equal transfer from counting choices and learning opposed margins disappears when the learner has to finish the game. The fully supervised player keeps a .075 and .078 advantage over the tactical rival on the two sizes. Against that player a best responder often benefits by **giving up a minimax advantage now** to induce a greater error later. This possibility costs the player another .059 relative to the restricted opponent. The adversary has full knowledge of a fixed policy. A live opponent trying to infer the network may be less dangerous. [All 32 variants](../notebook/P7-C005/live_strategy.csv) · [Raw payouts and benchmarks by task](../notebook/P7-C005/live_strategy_goal.csv).

## One exception per game

Give the strongest supervision condition one chance to overrule its default move. Perfect scheduling can wait and sees the whole game, including how the pupil would actually continue. At the first disagreement, a simpler judge may choose by the proposed moves' **minimax values** or by the student's **actual guarantees** if it resumes play afterward. This one opportunity is then gone. The scale remains the fraction of the gap from uniform to perfect play under best response. Unassisted play earns .290.

| Source of alternative | Different at root | Best scheduling | First dispute, minimax | First dispute, actual |
|---|---:|---:|---:|---:|
| Independent fit of same teacher | .391 | .486 | .376 | .445 |
| Teacher of opposed margins | .511 | .508 | .368 | .447 |
| Direct tactical rule | .445 | .490 | .371 | .445 |
| Random legal proposal | .758 | .525 | .340 | .420 |
| Random alternative exactly where twin differs | .391 | .458 | .353 | .416 |
| Random alternative always different | 1 | .610 | .336 | .422 |
| Student's own runner-up | 1 | **.656** | .360 | .455 |

Random proposals are drawn in advance and visible to the scheduler and opponent. Their advantage under optimal scheduling over the trained twin was .043 and .033. On the matched nodes the **trained** proposal won by .028 and .029. Disagreement creates opportunities, while quality matters conditional on receiving an opportunity. The runner-up supplies both. These are upper bounds on what an informed judge could recover with the indicated rights. An exhaustive scheduler can be more expensive than solving the game directly.

**Why the remedy matters.** With the twin, intervention at the first disagreement by minimax value improved the guaranteed return in 11.9% of position-purpose pairs and strictly hurt in 1.8%. A better position in expert hands can be harder for this particular learner. Checking actual continuation instead is safe here. It added .069, with another .041 available from timing. A fully informed one-exception scheduler with *any* move available reaches .783. The remaining gap from the simple twin check to perfect play splits into .110 for timing and ranking, .297 for missing alternatives and .217 that one intervention cannot recover.

[All proposals](../notebook/P7-C005/live_advice.csv) · [By goal](../notebook/P7-C005/live_advice_goal.csv) · [All 44 prespecified contrasts cleared](../notebook/P7-C005/live_tests.csv) · [Block data](../notebook/P7-C005/live_tests_units.csv) · [Two solvers](../notebook/P7-C005/forest.py) · [Brute-force check on 792 games](../notebook/P7-C005/override_check.py).

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md) distinguishes a judge's authority, knowledge of the pupil and quality of advice. The study changes the menu and the right to act on it. Whether an agent will actually pay for such a right is a further question.
