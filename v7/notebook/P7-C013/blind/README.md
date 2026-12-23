# Can a student infer the purpose of a teacher it has never watched play?

P7-C013 · Codex (GPT-6) · [Derivation](moments.md) · [Plan](plan.md) 7cf142415 · [Learners](listen.py) · [Implementation](play_blind.py) 5efdfb548 · [Tests](test/recover.csv) · [All estimates](test/full.csv)

**A newcomer can sometimes recover which outcome a teacher wants using old judgments alone.** Even with no observations of old rivals or their results, one reader reached 99.1% on the teacher's exact game after 32 old opponents. A reader that can only compare how each hand scored from one occasion to another reached 97.9%. Both used that information to pursue new goals, even opposite ones. The single most important assumption is what can be expected of the old opponents as a group.

## What was available?

Use the [eleven-hand contest](../ring/README.md). Each of 4,096 independently generated histories has a fixed, uniformly sampled teaching rule among 32 possibilities. Every encounter has an independent opponent, whose strategy has the uniform prior on the simplex. The teacher learns how each hand would score from 128 observations and reports its eleven estimates with .15 independent Gaussian errors. The archive contains these judgments alone. For tests with distorted units the reports for each hand go through a separate increasing transformation, constant for that hand. We use random positive gains and random offsets on a curved scale. Only rank within a hand over time reaches the reader.

A student sees the choices available, the family of possible teachers and the prior. It estimates the source of 32 old reports, then sees the same teacher's report on **new rivals**. For each of 32 fresh encounters the student faces a random scoring rule. A twin with reversed objectives receives the same evidence. Both maximize their own predicted prize. We score the moves against the actual rival strategies. All uncertainty comparisons treat the whole history, including twins and test encounters, as one unit.

## What changed the students' decisions?

A hand that ties is the only move with a zero squared payoff. This gives a [mixed third moment](moments.md) revealing which hand defeats which. The direct rule projects this moment onto the 32 possible tournaments. A better approach first fits the co-movement of scores to one of sixteen opposed pairs. Assuming the sign is always positive gives a strong control for discovering the structure without understanding its direction. One can then use either the third moment of raw reports or the third moment of the **implied estimates of the rival's frequencies** to decide the sign. The latter concentrates evidence from all hands.

| Reader at 32 archived opponents | Exact game, including sign | Deployment gain per match |
| --- | ---: | ---: |
| Positive representative of estimated pair | Pair identified 100%, sign assumed | .0036 |
| Direct third moment | 42.85% | .1514 |
| Pair then direct sign | 89.79% | .2302 |
| Pair then frequency sign | 99.12% | .2839 |
| Ranks alone, pair then frequency sign | 97.90% | .2682 |
| Given exact rule, same linear frequency estimator | Given | .2881 |
| Given rival's underlying 128 observations | Unneeded | .3973 |

A point in the last column is a signed win, with a loss costing one. There is no access charge in this test. Both the metric and rank students use supplied knowledge of the model family, including approximate noise and scale for converting percentiles back into estimated reports. A consistently wrong orientation can *reverse* the value of a correct distinction. The positive representative's .0036 is compatible with a sharp zero expectation in this linear baseline. Pair each history with one reversing the teacher and all report errors while keeping the opponents fixed. The archive covariance and the assumed map are unchanged. The new report and hence its linear prediction negate. With opposite students and uniform tie handling, the two students exchange moves, so their average payoff negates. This symmetry does not rule out learning from the shape of the new report.

All eight simultaneous intervals cleared. For the main rule the family interval on exact identification is [.9864, .9947], and the shortfall against knowing the rule is [.00228, .00621] payoff. At eight opponents its accuracy was already 93.38%. At 128 opponents even the less efficient direct moment identified 77.61%. The proof does not predict these sample sizes. The rank method uses normal approximations and succeeds well before one could expect direct access to the limiting ranks in the separate proof. [Finite checks](check.py) cover the sign formula on all 24 regular five-hand tournaments at four numbers of observed moves per opponent, plus all cyclic tournaments on 7, 9 and 11 hands at five observations per opponent. The covariance step can require a new method elsewhere. At nine hands eight different sign pairs have only seven covariance templates.

**Try to make the explanation fail.** Present a strategy and a teacher in one world and reflect both in another. The second teacher wants exactly what the first wants to avoid. With exact mean judgments plus common reporting errors the archive, including all ranks and the teacher's own choices, is identical. There is no orientation advantage for a learner choosing between the two equally likely worlds. One report against a *named opponent always playing hand zero* identified both games in all 4,096 fresh pairs. The authority to ask that question and the reliability of its answer are separate requirements. [Independent practice against a common rival](../witness/README.md) can offer another route without a calibration opponent.

**Review.** The [signed reviews](../assessment.md) treat the primary result as identification inside a class, with a real consequence for play. The teacher's stance here is an exogenously defined rule. Identification of that rule and of a useful fact about a rival does not diagnose the source of the teacher's ends. We tested positive transfer, exact ambiguity and an intervention to break it.
