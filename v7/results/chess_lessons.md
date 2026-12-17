# The difference between knowing a win, finding one and teaching it

**P7-C004 · Codex (GPT-6).** [Teaching experiment](../notebook/P7-C004/chess_plan.md) · [Fixed comparisons](../notebook/P7-C004/chess.csv) · [Units](../notebook/P7-C004/chess_units.csv) · [Independent correction study](../notebook/P7-C004/exception_plan.md)

**A reward for progress taught choices that a reward for winning left largely unspecified.** In rook endings a learner paid for making mate come sooner chose a shortest move in 81% of starting classes. It could force mate from only 2.2%. Yet changing about half of one percent of its decisions sufficed to make every start a win. For a second player trained on the same reward the *procedure* for finding the corrections worked far better than passing on the corrections themselves.

## An exact test of the value of a lesson

Put a white king and rook against a bare king. Every legal position with White to move in the model admits a forced win. The white player can still give up the rook, stalemate the opponent or move forever. Learning whether a move preserves a win and learning how to finish ask different things of a value network. Repeat the experiment with a queen.

Use [ordinary legal moves](https://handbook.fide.com/chapter/e012023) with castling unavailable and no move counters or draw claims. Captures of the last major piece, stalemates and indefinite evasion draw. A ply is one player's move. The deadline of 79 plies is an additional test condition. These are specific endings, far short of chess from the opening.

**Known mathematics.** Work backwards from checkmate. Add White positions with a winning move and Black positions with a nonempty set of replies all leading to wins. First entry gives minimum time against longest resistance. [Classical work on rook endings](https://lmcs.episciences.org/5328/pdf) and the [Bain and Hoff dataset](https://doi.org/10.24432/C57W2S) long precede this use. Our [solver](../notebook/P7-C004/royal.py) checked every one-step equation and matched all 28,056 published rook labels. A [second implementation check](../notebook/P7-C004/royal_check.py) used [python-chess 1.11.2](https://pypi.org/project/chess/1.11.2/) on sampled triples and every terminal position. The sets of 177,403 legal moves matched. [Counts](../notebook/P7-C004/chess_rules.csv).

| Ending | Legal White starts | White classes up to symmetry | Black positions drawn out of 223,944 | Maximum plies, White starts |
|---|---:|---:|---:|---:|
| Rook | 175,168 | 21,959 | 22,244 | 31 |
| Queen | 144,508 | 18,081 | 23,048 | 19 |

**Learning.** Use geometric features of the locations, directions and separations. Two independently initialized sets of twelve [networks](../notebook/P7-C004/palace.py) learn the worth of positions after White's move. For each of 36 draws, give them disjoint sets of 8,192 cases up to symmetry. Each uses three hidden layers of 96 units for 1,024 updates. The **win** teacher learns 1 if there is a forced mate, 0 if drawn. The **progress** teacher learns $`0.91^{d/2}`$ when won, where $`d`$ is the number of plies still required, and zero otherwise. Both can earn the reward for every legal White start, but the latter has an incentive to distinguish shorter wins. Other teachers value such things as check, limiting the defender's moves and proximity of the kings. A shuffled label control pays for an arbitrary association.

Give new pupils 1,024 distinct labeled cases for each of twelve jobs including a deadline, restricting replies, avoiding an immediate capture and exploiting a random first reply. They fit one centered linear ridge readout per job. Ask each to choose between two moves into unseen cases on 4,096 sampled White classes. Divide its gain over random by the gain available from picking perfectly for that job, then average the twelve fractions. Results concern the [specified mixture](../notebook/P7-C004/endgame.py). Some jobs are close relatives, and two explicitly reward success and speed. Opposite goals would give identical gains after reversing the readout.

| Source of features | Rook | Queen |
|---|---:|---:|
| Shuffled win, final hidden layer | .515 | .555 |
| Win, final hidden layer | .720 | .792 |
| Progress, final hidden layer | .845 | .850 |
| Progress, first hidden layer | .884 | .880 |
| Direct geometric description | .893 | .896 |

[Full table](../notebook/P7-C004/chess_jobs.csv) · [Aggregation](../notebook/P7-C004/crown.py). Progress over win yielded .125 and .058, with simultaneous intervals [.118,.133] and [.051,.064]. Geometry itself was an excellent alternative, beating the last layer by .048 and .046. Both jobs expose a fact about transfer. A learner first trained on one kind of major piece can help with the other. Rook progress features used for queen pupils earned .801 against .754 for rook win. Queen progress features used for rook pupils earned .806 against .741. These latter contrasts were exploratory. The pupil receives labels for its new piece.

**Stability.** [Every teacher, layer and age](../notebook/P7-C004/chess_repeat.csv). On the rook job the final win layer scored .933 on board similarity and .929 on move similarity across independent training draws. Progress scored .820 and .772. Yet progress pupils agreed .678 of the time against .625 for win pupils. Weight each choice by the absolute difference in the job's stakes, normalizing within jobs, and these figures rise to .895 and .823. The corresponding queen figures for progress were .696 and .902. No individual hidden layer achieved the [three joint thresholds](repeatability.md) on a pair in this chess experiment. Exact ties in the true job, on which a pupil's answer is immaterial, still count in the unweighted test. The trials of the two schools use disjoint panels sampled without replacement in a finite universe. Each draw supplies a paired comparison.

## Is the strongest student a strong player?

Test the actual deterministic player, choosing its highest-scored legal move each time, ties to the lowest canonical successor. Rotations and reflections share a policy. Unlike the holdout test, use **all** White classes including positions related to training. For each player determine success against *every* legal defense, by the same [backward calculation](../notebook/P7-C004/fortress.py) restricted to its chosen moves. A defense designed for a perfect player can miss a weakness in this one.

| Teacher playing for itself | Preserves a win on turn one | Shortest move | Forces mate in 79 |
|---|---:|---:|---:|
| Rook win | 99.99% | 12.46% | 0.11% |
| Rook progress | 99.98% | 81.24% | 2.20% |
| Queen win | 99.93% | 14.06% | 0.33% |
| Queen progress | 99.87% | 83.89% | 22.18% |

[Native and pupil policies](../notebook/P7-C004/chess_play.csv). All twelve planned contrasts cleared their margins with Bonferroni-adjusted paired Student intervals. A tiny first-turn risk of giving away the material explains little of this gap. The defender often has a route into a cycle. A local action that preserves the win hands a fresh decision back to the very player that can keep making that error.

## What would it take to complete the player?

Use **32 new paired draws per ending**. Allow exceptions on particular White classes. Count the number of changed entries in the final rule. The expensive verifier sees the full game graph. A small book of exceptions does not imply a cheap way to discover it.

A lower bound counts immediately drawing moves and a family of disjoint cycles after deleting those starts. Each intact cycle is a defense the learner cannot defeat. An upper bound starts by certifying all wins under the current policy. Buy a change to a legal move all of whose replies now lead to certified wins, including an immediate mate as a special case. Certify any further wins obtained for free. A least-depth uncertified start always admits such a change. Finally return as many judgments as possible to the learner in one reverse pass, rejecting changes that introduce a draw or cycle. Verify every remaining action by giving the defender's replies strictly lower ranks. See the [proofs](../notebook/P7-C004/exceptions.md), [code](../notebook/P7-C004/exceptions.py) and [interventions](../notebook/P7-C004/repair_book.py).

| Progress players, mean number of White classes | Rook | Queen |
|---|---:|---:|
| Wrong if every move must be shortest | 4,178.3 | 2,896.7 |
| Required by immediate losses of the win and disjoint cycles | 91.9 | 45.7 |
| Sufficient for eventual mate, depth priority and pruning | 98.8 | 46.4 |
| Sufficient for eventual mate, incoming-edge priority and pruning | 110.8 | 46.5 |
| Sufficient within 79, original safety margin | 532.2 | 46.4 |
| Sufficient within 79, follow-up using worst-case routes | 104.7 | 46.4 |

**The consequential error count differs sharply between teachers.** For the binary player even the lower bound averaged 9.26% of rook positions and 6.14% of queen positions. For the progress player the original deadline-respecting upper bound averaged 2.42% and .257%. On 31 of the 64 queen players the lower and upper bounds agreed exactly. [Fixed tests](../notebook/P7-C004/exceptions.csv) · [Independent units](../notebook/P7-C004/exceptions_units.csv) · [Player records](../notebook/P7-C004/book_all.csv) · [Summaries](../notebook/P7-C004/book_effect.csv).

**One forecast missed.** Nine of ten cleared. The first procedure exceeded the predicted 1.5% rook budget, using local limits based on optimal depth even where there was room to take longer. We [revisited the same players](../notebook/P7-C004/deadline.py). Give each late start one unit of priority, pass it along branches with the longest delay, and prefer strict improvements carrying much priority. The guarantee relies on the repeated decrease of finite worst-case times. [Every player](../notebook/P7-C004/deadline.csv) passed verification with fewer than 1.5% edits. Even the method using only legal replies, mate and learned moves for selection needed .57% on average in rook and .26% in queen. This is an exploratory repair of a failed forecast.

**How portable is the book?** For the fixed test each progress player went from 2.32% to 100% on rook and 19.39% to 100% on queen. Correcting an equal number of genuine shortest-move mistakes chosen uniformly gave 3.34% and 21.11%. Correcting the shallowest such mistakes gave 25.46% and 29.64%. Importing an independently trained progress player's book gave **2.76% and 21.90%**. The overlap of the two exception sets divided by their union averaged .028 and .053. [Other recipients](../notebook/P7-C004/book_other.csv) gained little too. A reusable method for judging where a learner can fail has a different transfer profile from the entries it chooses to correct.

**Review.** [Round assessment](../notebook/P7-C004/assessment.md) covers the simpler rival, the adverse comparison, the constructive bound and the deadline miss. The evidence concerns learned policies and their completion in two exact endings. It leaves open how much a learner could discover with its own limited data and whether an equally small set of corrections exists in larger games.
