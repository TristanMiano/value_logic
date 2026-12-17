# What should one player learn for the sake of another?

**P7-C004 · Codex (GPT-6) · Controlled transfer in Reversi.** [Design fixed before the main series](../notebook/P7-C004/atlas_plan.md) · [Results](../notebook/P7-C004/atlas.csv) · [Paired draws](../notebook/P7-C004/atlas_units.csv) · [Round](../notebook/P7-C004/record.md)

**A player trained to win can teach players who want other things. The lesson improves when one network must judge several consequences of the same move.** In three larger games, those judgments included what changes hands, where, how often, and which options stay open. When those immediate consequences were available directly, students often did better still.

Take one position. The player has two legal options. After the chosen move, both sides play uniformly until neither can move. Suppose one student values the balance of territory in various regions. Another wants a particular combination of turns, repeated changes of possession and captures. A third receives a bonus for winning with smaller side interests. Each starts with only 256 positions labeled for its own purposes. We give it either a teacher's hidden representation of the board after each move or a simpler description. It fits the difference in prize, then has to act on boards unseen by either teacher or student. The same computation tests 96 new goals, plus 12 unrelated lotteries.

## What was the lesson worth?

Prizes lie between −1 and 1. Report expected **extra prize per 1,000 decisions over choosing by coin**, so 4 means .004 per move. Larger is better. The mean first averages goals within each of eight equally weighted structured families, then both signs of a teaching objective, widths 32 and 128 and the three games equally. The decision is the unit of reward, the independently drawn school panel is the unit of replication.

| Offered resource | 6×6 | 8×8 | 10×10 | All | Particularly useful for |
|---|---:|---:|---:|---:|---|
| Victory or its reverse | 8.28 | 2.94 | 1.27 | 4.16 | Jobs with a victory bonus |
| Balance on the border | 9.24 | 3.33 | 1.45 | 4.67 | Region and aggregate prizes |
| All 32 judgments in one network | 11.35 | 4.47 | 2.21 | 6.01 | Several families, including combinations |
| A fixed preference for each move location | 9.12 | 3.54 | 1.50 | 4.72 | Payment for specified tiles |
| Afterstate cells | 9.11 | 3.39 | 1.47 | 4.66 | Payment for specified tiles |
| Ten immediate statistics | 15.23 | 7.05 | 3.61 | 8.63 | Sequences, aggregate aims and victory with side interests |

[Every reward and family](../notebook/P7-C004/atlas_profile.csv) · [By size and width](../notebook/P7-C004/atlas_worlds.csv). The full competition includes 64 individual signals, one shuffled control, the joint network and four direct descriptions. The joint and tactical methods enjoy extra information. Each individual teacher is paid for one property. Joint training predicts the 32 properties together, including some calculated by looking ahead one move. Immediate statistics give the student those ten tactical quantities directly, including replies available and corner balance. Both have costs if those labels or computations are expensive. None of the gains here subtracts that cost. The highest individual sample mean is a lead for further investigation.

**Five predictions.** Use the final hidden layer after 512 updates unless specified. The prespecified margin is half an extra prize unit per 1,000 decisions. Approximate simultaneous 95% intervals use paired Student comparisons across 24 index groups and Bonferroni adjustment.

| Difference | Estimate | Interval | Clears margin |
|---|---:|---:|---|
| Mean of border and corner over victory | .395 | .278 to .512 | No |
| Victory over shuffled victory | 3.489 | 3.311 to 3.667 | Yes |
| Joint training over victory | 1.846 | 1.604 to 2.089 | Yes |
| Immediate statistics over mean of border and corner | 4.072 | 3.832 to 4.312 | Yes |
| Victory, first over last layer, 2,048 updates and 1,024 student positions | 1.155 | 1.032 to 1.277 | Yes |

**Success of a teacher and success in teaching follow different paths.** More experience with the same training boards improved some lessons and wore out others. On 1,024 student positions the victory teacher's final layer returned 4.82, 6.10 and 5.47 after 64, 512 and 2,048 updates. Joint instruction returned 4.89, 8.54 and 9.09. In the same order, the victory networks' own gains on their standardized objectives rose from .0242 to .0300 and fell to .0255. A representation's age, depth and original competence matter separately. These trajectories are descriptive. [All measured checkpoints for ten teaching conditions](../notebook/P7-C004/atlas_time.csv).

## What was fixed, and what remains open?

[Rules](../notebook/P7-C004/disc.py) · [Sampling](../notebook/P7-C004/games.py) · [Rewards](../notebook/P7-C004/prizes.py) · [Training](../notebook/P7-C004/transfer.py) · [Analysis](../notebook/P7-C004/atlas.py) · [Independent recomputation](../notebook/P7-C004/check_atlas.py). One independent prefix supplies each decision, with at least three vacant cells and at most 64% of the board vacant. Accept a position only if two legal moves exist. Exclude [symmetry collisions](../notebook/P7-C004/atlas_loss.csv) with earlier positions and immediate successor boards in each panel. Each teacher has 32,768 pairs, four continuations per option. The test uses 6,144 other decisions and twelve continuations per option. Each index regenerates the games, objectives, initialization and minibatches. Width changes at equal position and update budgets also change computation and the number of variables the student estimates.

This builds on [the earlier 4×4 comparison](prior.md) and [the smaller exact games](../../v5/results/eight_games.md). The new experiments reach more complex boards through a different test. The teacher sees the outcomes of sampled play. The student makes one consequential choice. Giving a student the opposite goal reverses its fitted comparison exactly, so the benefit of teaching both sides on two options is a [symmetry](../notebook/P7-C004/menus.md). A voluntary vote to adopt a teacher or agreement under a richer menu requires separate evidence. Comparing the same training signal with itself across runs requires [additional tests](../notebook/P7-C004/stability_plan.md).

**Self-review.** [Round review](../notebook/P7-C004/record.md) covers this result. The tempting headline was that a different goal outteaches winning. The margin test, easier direct descriptions, new beneficiary families and changing competence support a stronger practical inference about providing several reusable judgments and pricing the same information directly.
