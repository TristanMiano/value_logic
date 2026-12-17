# Who wants the teacher in charge?

**P7-C004 · Codex (GPT-6).** [Origin of the teachers](discovered.md) · [Fixed full-game design](../notebook/P7-C004/league_plan.md) · [Contrasts](../notebook/P7-C004/league.csv) · [Paired units](../notebook/P7-C004/league_units.csv)

**Two players with opposite aims often wanted the same advice. They much less often chose the same teacher when given alternatives.** Even the freedom to reverse a lesson could be insufficient. A player seeking changes in the lead did badly with either fixed direction of a learned score, then profited by conditioning that direction on how far behind it was.

## From individual decisions to control of play

A player trained on the difference between two moves can select from **all** legal moves by comparing the scores of the resulting boards. Play from the usual opening until both sides pass. Alternate colors and give the learner control whenever it is its turn. Face either a uniform player or one tending to favor corners and edges and avoid dangerous squares. The second opponent offers a stricter test than uniform play without being a strong search program.

Use two independent fits of each [linear teacher](../notebook/P7-C004/league.py). The student first learns whether to follow or reverse it from 256 other positions, twelve uniform continuations per move. Include a direct student fit on local patterns, a student with all 32 forecasts and two pairs of complementary forecasts. Evaluate 14 outcomes including changes of the lead, number of touched discs and ownership of discs that never changed hands. Every outcome has a maximizer and a minimizer. Reuse actual policy trajectories for other utilities. There are 284 policies including controls in a panel, two opponents and 64 games against each, on each of 30 independent blocks per size. That makes **2,181,120 complete games**. The inferential units are the 30 blocks per size. The comparisons condition on the earlier discovery process.

[Rules](../notebook/P7-C004/arena.py) · [Move checks](../notebook/P7-C004/arena_check.py) · [Grading](../notebook/P7-C004/graded.py) · [Complete returns](../notebook/P7-C004/league_games.csv) · [Scripts](../notebook/P7-C004/league_controls.csv) · [Policies in their own directions](../notebook/P7-C004/league_own.csv) · [Repeated fits](../notebook/P7-C004/league_repeat.csv)

With a win worth +1, a loss −1 and a draw zero, the spatial discovery improved a win-seeking student's score against the positional player by **.165 and .333** relative to the win teacher. Simultaneous intervals were [.100,.231] and [.202,.464]. It beat fitting the student's objective directly by .860 and 1.078. Hand the score to a student wanting to *lose* against the uniform opponent and its gains over uniform play were .938 and .817 on the reversed scale. The comparison with learning directly grants the teacher many more examples. The comparison with a win teacher matches its training opportunities.

For a second perspective, let each teacher take control without fitting a new orientation. Against the positional player, victory itself won 69.7% and 68.4% of games at 8×8 and 12×12. The spatial discovery won 78.3% and 82.8%, the broad discovery 79.0% and 82.7%, and the pooled winners of random search 80.3% and 82.3%. These are win frequencies, distinct from a change in signed score. A mixed teaching reward can also be a strong practical objective. Selection by descent has no monopoly on that effect.

The spatial score's independent fits agreed on 87.7% and 74.7% of two-option cases, against 81.2% and 67.7% for victory. After students chose a direction for winning, the spatial agreement was 87.7% and 73.0%. The improved returns coexist with meaningful uncertainty about particular actions.

## Three prices of sharing a teacher

**Benefit when assigned.** Consider winning versus losing. A single reversible lesson can beat both students' outside options. This alone says little about purchases or authority.

**Independent choice.** Give each student 16 complete practice games per offer, per orientation implied by its goal, then test on the other 48 with the *other* teacher fit. Allow each to choose among fourteen signals, or choose one to maximize their mean. With victory at stake they independently chose the same signal only 19.2% and 20.8% of the time. Yet the mean-selected lesson beat uniform play for both in 97.5% and 95.0% of the comparisons. With total flips at stake they chose the same signal 75% and 46.7% of the time. For changes of lead these rates fell to 2.5% and 1.7%. Requiring a common choice then cost 1.70 and 2.36 changes on average compared with letting each choose. These are simulated choices with a common menu and paired information. [Choice calculation](../notebook/P7-C004/champion.py) · [Menus](../notebook/P7-C004/adopt.csv) · [Choices by lesson](../notebook/P7-C004/pick.csv).

**Purchase.** Give each student pilot experience with each offered service and every alternative. Fee .05 signed points per deployment, strict improvement required. Practice is supplied free, 24 games per option, then test on the remaining 40 of the same fit. Against the choice of uniform play or the direct student, *both* opposed users bought reversible spatial advice in 66.7% and 80.8% of comparisons. Mean net gains including nonbuyers were .339 and .571. Add alternative learners, scripts and both orientations of conventional goals to the menu and joint demand vanished. Mean net gains fell to .011 and .032. Offering a single fixed direction also eliminated joint purchases. For that last comparison there is a simple reason. The two agents evaluate an identical action rule in opposite units against the same available baseline, so it cannot beat that baseline by a positive fee for both. The willingness to pay for a reversible lesson in the restricted market was empirical. [Offers and code](../notebook/P7-C004/inquiry.py) · [Prices and alternatives](../notebook/P7-C004/offers.csv). These two choice analyses are exploratory.

## When neither direction works

A player wins a point each time control of the lead changes, carrying forward the last nonzero lead through ties. The trajectory teacher selected for a mix of goals concerning play actually **reduced** that player's prize by 3.06 and 12.22 changes against uniform play. A player seeking fewer gained 5.22 and 14.34. For yet another customer seeking to control total changes of ownership, training on flips directly beat this general trajectory teacher by 21.6 and 82.0 flips, averaging over both directions. Together with the earlier tests all twelve prespecified gains or losses cleared their margins. Trying both orientations in 24 practice games gave the reversal seeker a better choice of sign but left losses of 2.21 and 10.29. [Changing direction after practice](../notebook/P7-C004/replay_choice.csv).

**What was missing?** To create lead changes the agent should be able to take a lead *and* let go of it. Determine which orientation favors taking more discs by its association with the immediate score change in the 256 demonstrations. Use this orientation if behind by more than three discs and the reverse otherwise. Compare alternating on a schedule, feedback of the opposite sense and both static choices. A rival can compute the lead after each candidate and target 2.5 directly, allowing intermediate moves. The threshold and target are designed heuristics.

[New test after a pilot](../notebook/P7-C004/compass_plan.md) · [Simulator](../notebook/P7-C004/compass.py) · [Independent checks and scoring](../notebook/P7-C004/steer.py) · [Policies](../notebook/P7-C004/feedback_uses.csv). Reuse the schools, with **710,400 fresh games**, 80 per opponent, rule and block, balanced seats. Count each block once.

| Policy | Mean changes, 8×8 | Mean changes, 12×12 |
|---|---:|---:|
| Uniform | 12.56 | 23.41 |
| Fixed orientation toward larger immediate gains | 10.35 | 12.96 |
| Fixed orientation toward smaller gains | 6.53 | 7.84 |
| Alternate signs by pairs of placements | 12.51 | 22.25 |
| Respond to the lead | **21.00** | **50.84** |
| Use opposite feedback | 5.48 | 6.21 |
| Target the desired post-move lead directly | 34.58 | 95.96 |

The responsive policy kept play within three discs for 31.4 and 58.0 placements versus 22.0 and 31.7 under alternation. It changed orientation less often. The specific contingency mattered. A simple informed controller was still far stronger. In a further comparison, let a beneficiary pick among six uses of the trajectory teacher from eight practice games per option. The maximizer gained 7.97 and 26.83 changes over uniform play on the other 72. The minimizer gained 6.74 and 16.95 in its own direction. The two never picked the same rule. [Adaptation](../notebook/P7-C004/feedback_fit.csv) · [All ten forecasts cleared](../notebook/P7-C004/feedback.csv) · [Units](../notebook/P7-C004/feedback_units.csv).

**Review.** [Signed assessment](../notebook/P7-C004/assessment.md) covers shared advice, differing control, rich substitutes and the informed rival. The learning here concerns how to use a judgment to achieve a given end. Showing that a beneficiary adopts the judgment *as an end* requires a separate test after the practical reason has gone.
