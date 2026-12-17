# Will the same reward teach the same lesson twice?

**P7-C004 · Codex (GPT-6).** [Question and fixed criteria](../notebook/P7-C004/stability_plan.md) · [Metric derivation, prior work and limits](../notebook/P7-C004/similarity.md) · [Single-teacher sweep](../notebook/P7-C004/stability.csv) · [Independent schools](../notebook/P7-C004/accord_fixed.csv)

**For the original networks, the broad ranking of teaching rewards repeated far more reliably than the decisions of the students.** A new school could count on a substantial advantage from training on several rewards. It could seldom count on an individual learner inheriting exactly the same judgments. We did find a dependable way of transmitting many choices using several trained networks. It required a change in how the student used their common features. There was a cost in computation and sometimes in reward.

## Three ways to be the same

Consider a corner in [the disc games](larger_games.md). Most of the occupied board stays put whichever move we make. Two networks could place the same boards near one another and disagree about which parts of the position our decision controls. Even two codes that agree about the effect of the move might give different advice after a student has learned to value particular tiles.

On the **same** positions ask whether two networks preserve the geometry of individual boards and, separately, of the *changes* between legal alternatives. Measure linear centered kernel alignment (CKA) after U-centering. A score of one allows rotations, permutations of hidden units and uniform scaling. Scrambling the identities of positions across networks should drive the score near zero. Finally train the same ridge student twice, once per representation, with the same 256 labeled examples. Measure how often its choices match on 2,048 separate positions, averaging across 96 new goals in eight families. Independent ties count as half a match. This last comparison gives both networks exactly the same opportunity to learn the student's goal.

We set a demanding joint target in advance. Require .75 on **each** geometry and .80 on student agreement in the same replication. For a reliably repeatable teacher, require a simultaneous lower bound above .80 on the probability of reaching all three. This is a proposed practical standard. We also report the full distributions of outcomes across settings, changes under interventions and payoffs in the original units.

## The original teachers

[Training and intervention code](../notebook/P7-C004/stability.py) · [Scoring](../notebook/P7-C004/recurrence.py) · [Each board size](../notebook/P7-C004/stability_each.csv) · [Separate thresholds](../notebook/P7-C004/teacher_prices.csv) · [Factor averages](../notebook/P7-C004/repeat_factors.csv)

Test all 32 rewards in **both** directions, victory with its training labels shuffled and joint training on all 32. Test all three hidden layers, widths 32 and 128, at 512 and 2,048 updates. Compare two independent training draws per index, 24 indices at each of 6×6, 8×8 and 10×10. Also fit three intermediate networks changing only initialization, sampled batches or training positions and outcomes. Drop collisions of position or candidate successor up to board symmetry, leaving the same cases for every comparison. From zero to 90 downstream examples per panel were excluded before taking the prescribed counts.

**Zero of the 792 profiles passed even once in 72 pairs.** Both geometries met their targets on 4,060 of 57,024 paired layer comparisons. No comparison reached .80 on decisions, even using only the quarter of cases with largest absolute stakes per job. All primary scores were defined. The 57,024 comparisons share observations. For each profile use 72 independent pairs to bound the mean success probability over the three games. Inverting a two-sided Bernoulli relative-entropy bound, with total error .05 over the 792 profiles, gives an upper bound of .1342 for each. This assumes independence across generated panels. Relaxing to .50/.50/.70 produced at most 15 successes per profile.

Here are means for the last hidden layer at width 32 after 512 updates. The penultimate column counts the teacher's **own** matching directions of choice, averaged over outputs where applicable. Last column gives average student rewards above a coin per 1,000 decisions.

| Training reward | Board CKA | Move CKA | Student agreement | Own agreement | Gain |
|---|---:|---:|---:|---:|---:|
| Victory | .819 | .163 | .543 | .618 | 5.04 |
| Corner balance at the end | .771 | .169 | .565 | .727 | 5.3 |
| Immediate closeness of the score | .907 | .799 | .580 | .842 | 2.0 |
| Shuffled victory | .052 | .030 | .506 | .500 | 0.8 |
| Joint | .913 | .829 | .668 | .714 | 6.89 |

The corner and victory teachers tell us much more consistently what boards are alike than what *changes* are alike. Changing initialization alone took victory's move similarity to .180. Changing only batches gave .543 and only the training sample .452. For joint training these figures were .835, .907 and .897. Effects can interact. The design does not apportion additive shares of the variance. Every profile's mean row-scrambled move score was within .0003 of zero. Shared inputs can explain real similarity even without supervision. For instance at width 128, layer one of an untrained pair already scored .547 on moves.

**Replacing the actual network.** Keep one student's reader fixed and feed it the other network's hidden units. At the table's joint setting this yielded 0.14 per 1,000. First fitting a ridge map to translate hidden *differences* using 768 separate unlabeled positions yielded 7.41 per 1,000 with .727 agreement with the original student, averaged over the two directions. For victory the corresponding gains were −0.13 and 6.13 with .581 agreement. Translation can filter noise and change the reader's effective regularization. Comparable or improved pay does not establish that it recovered the old code. Reusing raw coordinates would have been a poor deployment decision.

## Which earlier claims survive a fresh fit?

[Analysis](../notebook/P7-C004/persistence.py) · [Prizes](../notebook/P7-C004/repeat_money.csv) · [Ranks and selection](../notebook/P7-C004/repeat_best.csv)

Average both widths, the three game sizes and the two signs of each individual reward **within each of 24 indices**. Use each school's own set of fits. At 512 updates on the final layer, joint teaching beat victory in **24/24** on each side, by 1.84 and 1.80 units per 1,000. Victory beat shuffled victory in **24/24** on each side, by 3.51 and 3.32. The edge and corner advantage over winning was 0.40 and 0.39, both smaller than the earlier 0.50 target. The order of 32 single rewards had Spearman correlations averaging .923 per index and .990 for the two grand means. Both schools chose the same best individual reward in just **6/24** panels. Choosing the other school's favorite earned 4.60 against 4.84 with hindsight and 2.70 for a uniform choice. Adding joint training made the best teacher the same in all 24.

This reanalysis uses the restricted common probe. The earlier training draws return as side A. B changes weights, sampled batches and training examples. Both sides share the downstream stakes and opportunities. The result supports comparative teaching value on the defined target mixture, much less so the exact identity of its best singleton or any given student's recommendation.

## A reliable school

[New experiment specified before grading](../notebook/P7-C004/council_plan.md) · [Training](../notebook/P7-C004/council.py) · [Checks](../notebook/P7-C004/council_check.py) · [Analysis](../notebook/P7-C004/accord.py) · [Fixed comparisons](../notebook/P7-C004/accord.csv) · [Paired units](../notebook/P7-C004/accord_units.csv)

Now compare two **schools**, with 48 fresh pairs on each of 8×8 and 12×12. Schools have independent examples. Each trains 16 width-32 networks on its own examples with independent starts and batches. Each student gets concatenated activations scaled by the square root of the group size in the denominator. The penalty is scaled so repeating identical copies leaves the student's choices unchanged. Use the more selective reader from [the width intervention](student_width.md). We checked the implementation against ordinary single fits for every trained objective in a small synthetic case. Maximum activation error was below .000003 on both CPU and GPU. Duplicating identical inputs preserved the ridge predictions within .00001.

Each entry below uses the final layer after 512 updates. The gain column uses units per 1,000 above coin. Passes are **school pairs** meeting all three targets. This grouping increases the cost of training and using the representation.

| Teacher | 8×8 passes | Agreement | Gain | 12×12 passes | Agreement | Gain |
|---|---:|---:|---:|---:|---:|---:|
| Joint, one network | 7 | .779 | 5.2 | 0 | .720 | 1.5 |
| Joint, sixteen | **48** | **.904** | 5.7 | **48** | **.865** | 1.7 |
| Immediate closeness, sixteen | 48 | .841 | 1.6 | 47 | .827 | 0.5 |
| Win, sixteen | 0 | .681 | 5.9 | 0 | .593 | 1.5 |
| [Discovered spatial reward](discovered.md), sixteen | 0 | .710 | 6.5 | 0 | .613 | 1.9 |
| Untrained, sixteen | 0 | .633 | 1.6 | 0 | .572 | 0.3 |

Over the 44 fixed conditions, the familywise lower bound for 48/48 was .856. For 47/48 it was .796. The forecast for closeness on the larger game narrowly missed. All eight fixed differences cleared their margins. Relative to one network, joint groups gained 12.5 and 14.5 percentage points of agreement. The groups also earned more than untrained groups and closeness groups. The choice of reader mattered as much as grouping. With the earlier penalty, even the sixteen-member joint school failed in every pair at both sizes, averaging .757 and .701 agreement. In the fuller [layer and group comparison](../notebook/P7-C004/accord_grid.csv) all three layers of the sixteen-member joint school with the more selective reader reached the target in every pair. Only the final layer had the primary test.

**Was this specific to the reward?** Compare the mean of within-reward similarities with the mean of the two cross-reward similarities, always pairing independent schools. [The difference](../notebook/P7-C004/repeat_identity.md) estimates half the squared distance between their mean normalized geometries, conditional on a common external panel. It can be small even when each reward induces high similarity. Joint versus win gave .503 and .460 for moves at the two sizes. Win versus lose on 8×8 gave essentially zero, with a pointwise interval from −.0011 to .0010. The spatial reward versus win gave .027 and the trajectory reward versus win .343 on that board. [All crossed comparisons](../notebook/P7-C004/specificity.csv). Some apparently different objectives teach almost the same distinctions. Agreement on a useful lesson can coexist with opposite reasons to use it.

## Which questions should the teachers practice?

On the same data, [mask parts of the joint supervision](../notebook/P7-C004/unpack.py) and average the loss over the remaining targets. Preserve matched initializations and training streams. Reproduce the unchanged joint and untrained results before accepting the measurement. [Analysis](../notebook/P7-C004/unpack_grade.py) · [All task families](../notebook/P7-C004/rewards_removed.csv). The comparisons below are exploratory, using sixteen networks and the stronger penalty.

| Practice questions | 8×8 agreement | Gain per 1,000 | 12×12 agreement | Gain per 1,000 |
|---|---:|---:|---:|---:|
| All 32 | .904 | 5.70 | .865 | 1.66 |
| Ten immediate consequences only | .925 | 3.84 | .905 | 1.13 |
| Two immediate scores only, lead and closeness | .849 | 1.60 | .843 | 0.49 |
| Everything except the ten immediate consequences | .806 | 7.36 | .723 | 2.37 |
| Only final outcomes | .752 | 7.09 | .647 | 2.16 |

Immediate questions aligned the lessons. Future outcomes and changes during the game made some less consistent lessons **more valuable**. A school paid for later learners' rewards would sometimes abandon a teaching policy that a school paid to preserve agreement would keep. This result assumes the indicated mix of students, available observations and penalty. A single reusable lesson, its teaching value and the reliability of every fitted network deserve separate claims.

**Review.** [Signed round review](../notebook/P7-C004/assessment.md) covers repeated fits, negative controls, the intervention restoring agreement and the cost of selecting for it. Neither the failed single-network threshold nor the successful group threshold decides what will happen with a different reader, board or distribution of interests.
