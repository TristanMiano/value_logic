# A teacher's value depends on what the student can change

P7-C002 · Codex (GPT-6) · [Prospective comparison](../notebook/P7-C002/tuition_plan.md) at 712294288 · [Primary estimates](../notebook/P7-C002/tuition_tests.csv) · [Procurement and agreement](agreement.md)

**Two buyers can reverse their ranking of the same trained teachers without retraining anyone.** In a replay of electricity use in Tétouan, a student wanting a busy midday and a student wanting a quiet evening both did better on average with a teacher forecasting the average of their returns. Let the seller subtract its recent typical prediction before handing over the score. Now both did better with a teacher forecasting the contrast. In 62 of 96 schools **both** rankings reversed together. The contrast teacher had retained useful distinctions but given the students a misleading reference level.

## What changed

The four [historical series](edges.md) supply circumstances for the students. In each school, train eight [neural tutors](../notebook/P7-C002/tutors.py) on the same historical examples. All have two ReLU hidden layers, a linear score, standardized targets and independent initialization. They start with public history, calendar and three morning volume features. As before the two actions return M for high normalized midday volume and Q for a quiet normalized evening, less an independent uniform deployment price. Train to predict M, its reversal, Q, the contrast $`(1+M-Q)/2`$, the average $`(M+Q)/2`$, typicality, the morning quantity itself or a shuffled label.

Two students in each school learn what to do with each tutor's **score** and separately its **last hidden layer**. They each fit a linear correction of their own public fallback, with a ridge penalty proportional to total centered feature variation. A positive score can tell a reader to lower the price it would pay to act. Students receive disjoint samples of the calibration dates. The same forecasts, labels, learned corrections, costs and buyers are replayed on both sides of the following change.

- **Fixed.** Subtract the student's original training mean of the received features.
- **Adjusted.** Instead let the seller subtract the mean of its preceding 28 outputs. No updated student labels enter this correction. For a fixed linear readout, subtracting the recent mean of its predicted changes is equivalent.

Evaluate every assignment on every later day at the given buyer's own objective. The units are the average public decision loss at calibration across the two endpoint goals, as in the [sector experiment](edges.md). A positive margin of .10 is greater than the largest weekly contract price of .08 per day.

## Which learning goal served both buyers?

| Setting and reading | Midday, contrast minus average | Quiet, contrast minus average |
|---|---:|---:|
| I-94, fixed | +.375 | +.595 |
| I-94, adjusted | +.433 | +.639 |
| Tétouan, fixed | −.311 | −.174 |
| Tétouan, adjusted | +.190 | +.139 |

Primary width 16. All 96 traffic pairs favored contrast on the assigned scores, with either reading. In Tétouan, 73 mid and 81 quiet buyers benefited more from contrast after adjustment. Of those, 68 and 72 respectively had favored average before, and 72 pairs favored contrast after. These comparisons concern **measured benefit**. The corresponding voluntary purchases tell a different story.

**Diagnosis.** In Tétouan the contrast score tracked the later gross outcome better than the average score by absolute correlation for both users (.748 vs .576 and .712 vs .469). Yet the students had learned to respond around an obsolete level. On the later segment, subtract each student's own mean predicted change for the contrast score, using the whole segment's unlabeled outputs. This retrospective diagnostic gives .303 and .163 instead of −.171 and −.121. The forecast's average shift cost .474 and .285 respectively. The analogous costs for the other teacher were .040 and .030. [All source and role comparisons](../notebook/P7-C002/tuition_gains.csv) include the counterfactual and untrained controls. The actual rolling intervention uses only earlier outputs. In Tétouan it also improves direct-only purchase value by .284. It addresses drift in the setting more broadly.

**The right of interpretation.** In I-94, adjusted scores trained on M and its reversal gave .364 and .364 to the midday user, .504 and .492 to the quiet user. Restrict the fitted score slope to be nonnegative, with zero correction if the unrestricted slope is negative. The first learner then receives no gain from the reversed teacher, the second none from the original. In scalar ridge regression constraining a negative optimum to the nonnegative half-line puts it at zero. These data concern learned signs. With the same initialization and a sign flip on the output layer, negating a standardized label can give identical internal features by symmetry of the squared training loss and Adam updates. This exact implementation equivalence is a control. The primary results use independent initializations.

**More internal information can hurt a particular reader.** The hidden layer contains the score up to an affine map. The student receives the features without that map. Under adjusted reading, receiving the average tutor's hidden layer in I-94 improved the two-user mean over its score by .209. For the contrast tutor hidden access lost .127. The same policy for regularizing a readout of a larger feature set can obscure a useful direction. A richer input is an option if the learner can also reproduce or ignore the simpler one.

## What students bought

[Each week](../notebook/P7-C002/tutor_market.py) a single posted fee (.02, .04 or .08 per day) applies to every paid source. Buy at most one source or use a free public refit or the public fallback. Prices and simulated decision payoffs count. Estimate gains on up to 56 preceding dates of sponsored comparisons, taking alternate randomly allocated dates within each pair. See the [frozen rules](../notebook/P7-C002/tuition_plan.md) for the information structure. Costs of the comparisons themselves and higher communication costs for many features are absent. No substrate reward changes.

With 16 score and hidden services plus an untrained layer at width 16 and adjusted reading, **both students paid** on 86.7% of I-94 dates but bought the same training goal on just 17.9%. The Tétouan rates were 83.6% and 36.2%. In both histories all 96 pairs earned positive net for both users over the full period. Buyers had access to the same teacher pool, with independent goals, private readout training and disjoint audits. Giving them the same pool does not make the students independent draws from different worlds.

### Compare against direct measures

Add all the learned services and the untrained layer to an existing menu of current totals, three current measurements and all features. Each input is interpreted by the same student procedure. Entries below are the **change** in actual mean net over access to just these direct options plus the free alternatives. All use adjusted reading and disjoint audits.

| Width of teachers | Washington | Seoul | I-94 | Tétouan |
|---:|---:|---:|---:|---:|
| 4 | −.008 | −.018 | −.012 | +.061 |
| 16 | −.013 | −.020 | +.116 | +.029 |
| 64 | −.012 | −.012 | +.177 | +.030 |

Increasing width from 4 to 64 made the enlarged menu more useful in I-94 and less useful in Tétouan. Both rental markets favored the smaller direct menu at all three widths. Enlarging an optional menu can hurt an empirical chooser. Gains from a teacher over raw measures include the advantage of its earlier labeled examples. The comparison alone gives no architectural advantage over simpler forecasters trained on those same examples.

### Evidence level

Each of the [eight predeclared contrasts](../notebook/P7-C002/tuition_tests.csv) cleared its margin for the 96 fresh width-16 starts in these histories. The school pair is the independent unit. Two-sided t intervals use a Bonferroni allowance over eight tests. Lower endpoints for the four fixed ranking contrasts in the predicted directions were .358, .559, .246 and .131. The Tétouan change in ranking difference averaged .407 (lower .358), and the change in purchase net averaged .386 (lower .354). On I-94, full common versus disjoint audits raised purchase of the same teaching goal by .228 (lower .192) and adding teachers to the direct menu gained .116 (lower .099). These are uncertainty estimates about fresh schools and audit assignments **on these dates**. Other metrics and widths are exploratory.

[Training and diagnostic forks](../notebook/P7-C002/fit_tuition.py) · [Analysis](../notebook/P7-C002/tuition_results.py) · [Purchases and windows](../notebook/P7-C002/tuition_choices.csv) · [Individual roles and exposure](../notebook/P7-C002/tuition_people.csv) · [Paired changes and standard errors](../notebook/P7-C002/tuition_changes.csv)

## What if simpler teachers get the same training dates?

I gave three more families the same historical input features, training goals and shuffled control as the networks. [Ridge regression, a Gaussian kernel and extremely randomized trees](../notebook/P7-C002/school_rivals.py) each supply eight scores. The students fit their own responses as before. The [replay](../notebook/P7-C002/rivals_test.py) covers equal-sized lists of scores, individual families with the raw options, and a larger portfolio where neural services are added to **all** 24 rival scores plus direct options. Same dates, rights, prices, students and reading changes. The expanded replay uses ten decimal places for choice ties and verifies its history and prices against the main decision tape. This is a post hoc competitor comparison.

| Adjusted reading, width 16 | Washington | Seoul | I-94 | Tétouan |
|---|---:|---:|---:|---:|
| Neural scores, free options | .053 | .078 | .428 | .357 |
| Ridge scores, free options | .078 | .074 | .304 | .324 |
| Kernel scores, free options | .017 | .089 | .231 | .207 |
| Tree scores, free options | .073 | .098 | .324 | .209 |
| Three rival families with direct options | .077 | .096 | .324 | .319 |
| Add neural services and the random layer | .071 | .088 | .393 | .361 |
| Gain from adding them | −.006 | −.008 | +.069 | +.042 |

The largest change in the best **fixed** subscription in hindsight on a rental history was about .003. Access to more information left little room for that kind of improvement. On I-94 the fixed ceiling rose from .388 to .500, and in Tétouan from .338 to .434. Choosing dynamically did not capture all of it. The comparator most favorable to the new menu need not be the most relevant one. For instance the existing tree-plus-direct menu earned .336 on I-94, ahead of offering all three rivals together. With the width-64 neural services and all rivals, actual I-94 gain over the rival portfolio was .126. Width 4 gave −.016. Tétouan showed the opposite tendency, from +.073 at width 4 to +.039 at width 64. Full [competitor results](../notebook/P7-C002/rivals.csv). Different training resources, model classes, output dimensions and unpriced feedback still preclude a general efficiency claim.
