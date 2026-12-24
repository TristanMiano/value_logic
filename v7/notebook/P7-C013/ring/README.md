# What would you pay to learn from the opponent?

P7-C013 · Codex (GPT-6) · C1, C5, C7 · [Design](plan.md) · [Derivation and exact test](theorem.md) · [Can a better reader make up the difference?](limits.md)

**A teacher can be worth keeping through the loss of any eleven of fifteen uses even though every single use would favor another teacher.** This is a measured answer about choosing a single source before learning what job will be required. It is one concrete form of the [author's proposed entrenchment](../../../../v4/decisions/2026-11-12_terminal_instrumental.md). It also predicts the conditions under which the same buyer should walk away. A second surprise concerns transmission. When both teachers must send their judgments on the same coarse scale, someone trained on a different game can teach a player to win the conventional game better than *any* interpretation of the victory player's report.

## A contest where the same hands can serve many purposes

Imagine rock–paper–scissors with eleven hands numbered around a circle. In the conventional game a hand beats the five immediately behind it. Victory earns one, a loss costs one, ties pay zero. Other games award victory on different sets of five differences, keeping exactly one winner for each unequal pair. There are 32 such cyclic rules. Reversing any rule reverses every preference over a pair of hands. We treat the rule and its reverse as one **role** for measuring how directions of evidence differ, retaining both signs for actual students.

A teacher has watched the next opponent play 128 times. It learns an empirical payoff for every move against this opponent, then recommends its best hand. It can instead report the eleven judgments. The player gets to use its own rule on what it learns. The same randomly drawn opponent strategy underlies all comparisons on a match. The prior is uniform on the simplex. Each opponent plays independently from its strategy. Today's decision cannot change the opponent.

Two teachers stand out. W is trained on conventional victory. F wins when the student's hand minus the rival's, taken modulo 11, is one of {1,3,4,5,9}. [Search over all 32 rules](channel.py) chose this one for responding equally strongly to every change of opposing strategy of a given Euclidean size. Its reverse does the same. W is much more sensitive to some changes than others. The difference matters when a reader faces reporting error. A fact present exactly in both records can be much more accessible in one.

## Will opponents pay to read F while rejecting its goals?

[Plan](plan.md) 1589a13a7 · [Implementation](first.py) 0b8f0fc4b · [Tests](test/tests.csv) · [All means](test/means.csv) · [Paired histories](test/histories.csv)

Teachers transmit scores with additive normal error of standard deviation .15 per component. A student fits a linear translation using 192 separate archived opponents. It has the noisy messages and independent past count labels, with no need to know which reward the speaker used. A second student learns from its own records and faces the opposite payoffs. The two students encounter the same future rivals and the same teachers. Each teacher's sign was chosen once at random in that history. This makes delegating to the same teacher especially unattractive to a pair. In fact the two expected scores from any common action sum to zero.

| Source of a student's move | Average gain in a mixture of all 32 games | Gain on conventional victory |
| --- | ---: | ---: |
| Perfect opponent probabilities | .4128 | .3828 |
| Raw 128 observations | .3959 | .3673 |
| Only 12 local observations | .2960 | .2739 |
| W with learned linear translation | .2283 | .3282 |
| F with learned linear translation | .3474 | .3224 |
| W with a reader that knows the family | .2421 | .3317 |
| F with a reader that knows the family | .3514 | .3263 |

Gains are expected signed payoffs before fees. Random play earns zero in expectation. Each of 384 independent histories contributes a mean across 512 deployment cases. The conventional column uses the positive student. The mixture uses both students. A family-aware rival fitted the correct rule in all the training sets and matched giving the exact rule. The result supports a claim about the usefulness of the judgment, with no need to prefer the unstructured reader.

**Paid choice.** Each student grades possible moves on 384 other opponents, each with 64 observations. On separate forks it can pay .020 per match for the F interpretation or .010 for letting F play without report noise, each against the free local option. Its purchased choice controls deployment. In **383 of 384** histories both students paid for the interpretation and rejected the hire. In the full menu with W as well, 767 of 768 individual choices selected F translation. Compared with local play alone the binary purchase improved net score by .03131 on average, simultaneous interval [.03038, .03224]. One student lost by buying. All eight prespecified first-panel tests cleared, the narrow W lead of .00574 only just above its .005 cutoff at the adjusted lower bound. Practice, appointment rights and the method of assessment were supplied. Costs of collecting old examples and of learning which method to use are absent here.

**Noiseless check.** Either teacher's exact scores recover all relevant counts. The original numerical test differed by .0000017 in average gain. The [replay](ties.py) found 30 differences in 393,216 choices of the W inversion, all exact ties in empirical pay. Rounding inverse results in count units gives precisely the same hands as the raw sample, as does rounding the scores at nine decimals instead of twelve. We retain the original output. The stronger claim is the algebraic one.

## How many replacements will the same lesson survive?

[Prediction](play_plan.md) d6ef25f27 · [Implementation](play.py) 705f97cce · [All comparisons](action/cells.csv) · [Worst margins](action/retention.csv)

Now disclose the teacher's rule. Compare every teacher, using the best linear prediction of mean scores for the additive model followed by choosing a best estimated action. Give F **no beneficiaries with its own objective**. The player buys one teaching rule before finding out which of the fifteen other roles will apply, and uses the appropriate translation after learning the role. The cost and opportunity here refer to what a well-informed player could earn, separately from the first panel's actual purchases.

Compare 16 possible teachers on the 15 roles other than F. The plan described a square table in one sentence, including the excluded beneficiary. Draw the role independently of the opponent and report. At noise .15 every one of these individual roles has a teacher better than F for that role. Nevertheless any mix with no single role claiming more than one quarter prefers F against every fixed competitor. With fifteen equally frequent roles, the player could lose any eleven, redistribute play equally among the rest and still prefer F. The corresponding [exact guarantee for predicting scores](theorem.md) requires seven remaining roles. Our strong forecast that this number would be unchanged for actual moves missed in both versions of the game. The interests that select the general lesson need not include the one the lesson itself advocates.

| Number of equally likely roles left | Worst F advantage under noise | Simultaneous interval | Worst F advantage after rounding |
| ---: | ---: | ---: | ---: |
| 1 | −.00807 | [−.00834, −.00779] | −.00865 |
| 3 | −.00212 | [−.00240, −.00183] | −.00089 |
| 4 | .00079 | [.00052, .00106] | .00262 |
| 7 | .01239 | [.01208, .01269] | .01302 |
| 10 | .02211 | [.02177, .02246] | .02187 |
| 15 | .04195 | [.04154, .04237] | .04260 |

The next best rival can change with the remaining roles. Three difficult roles are 2, 7 and 1 in the [rule numbering](theorem.md). Teacher 2 beats F on that mix. Four roles at equal weight leave a tiny guarantee that a small extra charge could reverse. Complete control of the decision date can undo it entirely. With additive noise a free role-specific appointment after learning the job gains at least the advantage of its specialty teacher. One general lesson can be worth defending for the same economic reason that free control of many specifics would be preferable.

**Why these bounds cover all subsets.** Use 384 independent blocks of 4,096 fresh opponents. Within each block use common counts and additive errors for paired contrasts. Payoffs average over ties and future hands conditional on the counts. A change of labels by multiplying all hands by a nonzero residue modulo 11 leaves the distribution unchanged, permuting the two rules together. Flipping the teacher's sign and the sign of its errors preserves the readout. Reversing all hand indices turns each payoff matrix into its negative by simultaneous row and column reversal, so the student's opposite role has the same expected score under reflection and reversal of the teacher's sign. Ties use uniform weights. The paired differences in expectation thus have 45 representative cells for each of two reporting conditions. Use two-sided paired t intervals on their 384 block means, with Bonferroni correction for 90, an approximate simultaneous 95% assessment. Sorting the worst advantages for each rival and averaging the smallest entries, then minimizing across rivals, gives both the point estimate and bounds by applying the same monotone operation to the interval endpoints. No extra evidence from relabelings is counted.

**Reporting matters.** Rounding to multiples of .5 instead of adding noise left four as the first safe size. Only ten roles still certified an individual rival better than F. In fact F led **every** rival for each of roles 0, 7, 9, 10 and 12 with this scale and linear reader. By the [cell estimates](action/cells.csv) and label symmetries, its smallest lead on each was .000563, simultaneous interval [.000331,.000795]. W itself lost to F on conventional play by .01219, where it won by .00508 [.00485, .00530] under additive noise. The new test supports a gain under noise while leaving .005 uncertain. The [follow-up](limits.md) gives every possible reader a chance to recover the rounded W advantage and then changes the reporting scale.

**Review.** The [signed reviews](../assessment.md) ask how much of the result is created by forcing a player to choose early, reporting scores on one scale and testing within one family. Paying for a translation is an example of selective use of an opposing judgment. The exact durability count concerns the security of a fixed choice against loss of applications. Whether an agent learns to keep the judgment after *all* applications and even the need for that choice have gone remains a different experiment.
