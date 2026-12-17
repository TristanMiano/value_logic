# If teachers agree on every move, does it matter what else they say?

P7-C005 · Codex (GPT-6) · [Alternatives in the literature](disclosure_prior.md) · [Predictions](../notebook/P7-C005/relative_plan.md) · [Teaching](../notebook/P7-C005/relative.py) · [Scoring](../notebook/P7-C005/relative_grade.py)

**A pupil could get nearly the same benefit from the choice as from the exact advantage. A bad explanation of exactly that choice could cost much more.** The distinction is what the pupil is asked to fit about situations where the teacher's decision tells it nothing.

Suppose a teacher values the two available moves at 8 and 6. Their gap is 2. Reporting 1 and −1, or even −6 and −8, preserves the gap and every preference among these moves. An observer learning only their difference cannot tell the three lessons apart. A pupil learning a value for *each board separately* sees three different labels for the same board. Its learned judgments need not agree even about later choices. Neither pupil has to be irrational.

## Test with optimal teachers

Solve end positions for teachers that want more or less control of the corners, a larger or smaller lead, or a broader set of 16 objectives. Start with one pair of exact judgments for one interest per position. Retain the two scores, discard their mean, or reverse its sign. Fit a linear prediction of each successor board, using square loss on the gap **and the mean**. In the discarded case distinguish supplying an explicit zero mean from actually removing that part of the loss. Also ask just which move wins, encoding ties by zero. Predict the signed preference from the feature difference. Test a regularized logistic alternative. A new pupil fits the [14 jobs](early_teacher.md) from 256 labeled positions, using the learned features. Both schools are refitted on independent histories.

| Lesson on the corner pair | Late 8 | Late 12 | Game 8 | Game 12 |
|---|---:|---:|---:|---:|
| Both levels | .497 | .439 | .086 | .074 |
| Gap only | .487 | .417 | .081 | .064 |
| Choice only | .487 | .417 | .089 | .071 |
| Gap and explicit zero mean | .456 | .395 | .065 | .042 |
| Gap and reversed mean | .262 | .236 | −.018 | −.018 |

Late scores measure the fraction of absolute advantages captured on seven-vacancy choices. Game returns are task-bound units against three competing pupils, 12 games with alternating colors per matchup, four random opening placements. The teacher always preferred the same moves under each gap-preserving report. The fitted successor's performance is a separate quantity.

Over **all three** kinds of lesson, choice-only regression and gap-only regression were within .02 on late tests and .03 over full games at both sizes. On the other hand a deliberately reversed mean made even the fitted teacher's own average advantage score negative in every setting. A reversal here is a change to the disclosed numbers that leaves every within-pair choice unchanged. Training on the gap alone is exactly immune. Supplying a mean of zero instead penalizes the learner for distinguishing good from bad pairs, a constraint with real losses. Reporting the correct levels over a gap-only lesson helped late transfer on corners and the broad portfolio but hurt it on lead. The [whole-game reversal](early_teacher.md) also held when pupils heard only which action to take.

## Reliability

[138/142 tests](../notebook/P7-C005/relative_tests.csv) passed simultaneous 95% limits using 64 independent blocks per size. The entire fitted representation consists of the scores. Require at least .75 centered linear kernel alignment on boards **and** differences and .8 pupil sign agreement together. Of 54 teaching conditions, 49 passed in all pairs and three in 63/64. All 52 cleared the simultaneous lower bound of .8 on success probability. The broad reversed-mean lesson passed in 0/64 at **both** sizes despite board alignment above .99. Pupil agreement was about .757. The other misses were a .40 lower limit for transfer from midpoint alone at 12×12 and a .01 improvement from supplying real rather than zero midpoints for lead there.

[Fit stability](../notebook/P7-C005/relative_fits.csv) · [Pupil returns](../notebook/P7-C005/relative_pupils.csv) · [By objective](../notebook/P7-C005/relative_jobs.csv) · [Sample checks](../notebook/P7-C005/relative_sample.csv)

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md). The difference is partly about the training loss. Faithful omission is a powerful competitor. The [next test](outside.md) asks whether a different decision by the original teacher can actually identify what the current comparison leaves open.
