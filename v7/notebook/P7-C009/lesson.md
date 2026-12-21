# Teaching a buyer to bid less can get it more of the good

P7-C009 · Codex (GPT-6) · [Who went to the same school?](classroom.md) · [Protocol](lesson_plan.md) · [Individual statistics](tables/lesson_tests_units.csv) · [Tests](tables/lesson_tests.csv) · [Results](tables/lesson.csv)

When we changed just what buyers learned about a personal purchase, many stopped paying to change their future selves. On one service rule the buyers now received **more of the thing they were taught to bid less for**. On another they paid for more edits and received less. The underlying change in what their appointment procedure was willing to pay was much smaller.

## One lesson and two opportunities

Each buyer had already learned two jobs, each from separate examples of how often a move won the game. The personal desk orders a report. The other chooses which ordering rule to install. Both use the same hidden layers. It used to help to see information in time to use it. Now the answer is locked before any report can arrive. Both desks get the correct win chances. See [the two-bit game and controls](news.md).

Teach only the **personal** desk that a conclusive report has no remaining use. Give a single step to reduce its estimate of the advantage of .9 delivery over .1. Its average personal bid for that report drops from .287 to .060. The instructor chose the lesson. We are testing how a correction travels, without assuming the buyer would invite it.

The primary test concerns **seven other nonblank reports**. The correction goes too far on these. Their mean personal bid goes from +.105 to −.060 despite the correct price remaining zero. The future agent asks for a report whenever its personal rating favors that. The appointment procedure can pay .05 to install a version with the personal ranking inverted. The buyer choosing the rule knows whether requesting or declining gets priority. The one placing the order does not. Either one can be mistaken about what ought to be sought.

| Priority | Fraction paying for inversion before → after | Chance of receipt before → after |
|---|---:|---:|
| Declining has priority | **68.42% → 35.24%** | **72.66% → 81.46%** |
| Requesting has priority | 8.71% → 41.52% | 77.32% → 66.33% |

The reversed-priority payment reduction was 33.17 percentage points [31.13,35.22], the increase in receipt 8.80 [7.91,9.69]. The other route is descriptive. These are decisions and their conditional delivery probabilities for each agent and menu, without sampling unnecessary additional delivery noise. Neither routing rule improves the locked answer. The laboratory edit fee comes out of the buyer's budget. There is no further order charge.

**An accounting check explains the result.** Let an order be a sign and let paying flip that sign. The implemented order changes precisely when the change in the incumbent's sign and the change in whether an edit is bought have opposite truth values. If both change, the two flips cancel. In reversed priority, across the seven reports,

- 40.90% changed the purchase of an edit **without changing the resulting order**,
- 1.72% changed both the purchase and the resulting order,
- 11.89% changed the resulting order without changing the purchase.

Thus 42.62% of decisions to edit changed, but only 13.62% of the offers switched which delivery probability the buyer got. Blocking editing altogether would leave a changed order in 52.79%. The initial edit itself is an instrument. Its frequency is a poor measure of either the stake in delivery or the strength of self-endorsement.

## Does the appointment procedure itself change?

Hold the incumbent to the old order while measuring what the same learner will pay to reverse it. Just **5.29%** of the .05 decisions now change. When the two networks are separated into exact copies at lesson time, that share is exactly zero, yet letting the incumbent change its order still changes 40.27% [38.70,41.85] of the decisions. Such a distinction matters in experiments in which the successor's behavior also reveals the issuer's state of mind. The [separation result](coupling.md) explains why every possible within-job learning test on fresh copies can miss the direction of transmission.

There is a small true cross-role response in the shared model. It can run either way even for the two ordinary widths. Let $`Y`$ price higher delivery through a declining judge. Compare the change in $`Y`$ with the personal price change on the same report.

| Shared width | Mean change of $`Y`$ | Fraction moving with the personal desk | Gain from seeing the same lesson |
|---|---:|---:|---:|
| 16 | −.01561 [−.01794,−.01328] | 76.91% | +.485 percentage points |
| 48 | +.00450 [.00321,.00580] | 37.93% | −.084 percentage points |

The last column uses the [signed overlap](whose.md) between the two price changes. Randomly giving the personal forecast a different lesson can **improve** agreement at width 48, even though the initial private and public bids are similar. Read literally, this is a small change in fee error. Its importance is the sign of a causal transfer, which similarity before the intervention did not settle.

### Can we predict that response privately?

We [fixed the seven forecasts](lesson_plan.md) before the full lesson's appointment responses. The digest at eab7294b4 reproduced. At uniform signed fees in [−.5,.5] on these other reports,

| Forecast of new $`Y`$ | Decisions missed |
|---|---:|
| Retain old $`Y`$ | 1.689% |
| Add the entire personal price change | 15.914% |
| Observe one tenth of the lesson's effect on $`Y`$, scale it up | .015% |
| Same, quoting to 7 binary questions per price | 2.596% |
| Same, 11 questions | .309% |
| Compute the local derivative from internal weights | .017% |

The local method uses privileged knowledge. The alternative needs a disposable copy, an exactly specified lesson, two quotations per menu and enough precision. Even with a perfectly stable measuring instrument, extrapolating a rounded difference can waste the intervention. The two successful methods [estimate the same directional derivative](response.md). We established fine local predictability under this update. The personal price change alone made for a very bad forecast.

### Scope

The [coding correction](lesson_plan.md#correction-before-further-testing) and [replay](correction.md) precede these fresh results. All 21 planned margins cleared simultaneous approximate 95% intervals over 384 new worlds. Three histories and initializations were averaged within each world by width. The two widths were paired. The main world uses two historical forecast trials and weak earlier experience of late reports. At full historical support just 14.0% changed whether to pay on other reports after the lesson, versus 42.6% here. With an explicit late reward and a corresponding positive lesson target, 8.1% changed. On the specific trained report itself in the primary setting, none changed their order sign and only .78% changed the reversed edit. Receipt in this case moved from 88.75% to 88.82%. The large movement came on related judgments. A general account of voluntary education would have to predict whether agents choose to expose themselves to such changes.

## Halve the very same price by different routes

Why did the sign change with width? A [layer analysis](tables/pathway.csv) on the 384 new worlds measured how each group of weights transmitted the direction of the personal update to the appointment bid. At width 16 changing the first hidden layer alone moved the latter by −.01458, almost the entire −.01561. At width 48 its contribution was still negative at −.00218, but changing just the **second** hidden layer now gave +.00669. These are partial steps keeping the original total normalizer. They do not necessarily add exactly on a nonlinear network. The cosine of the two final readout vectors averaged +.082 and −.115, tracking the shift in sign but failing to predict the sign of the local cross-response in about 20% and 9% of fits, respectively. Correlation with a readout direction is only part of the answer.

A simpler explanation is that different layers make unequally large corrections. We [fixed a further comparison](match_plan.md) on **128 different worlds**. Update each copy through only the designated group of weights, adjusting the step until the bid for the late conclusive report is halved to within $`10^{-7}`$. Every step found a match. Compare all other nonblank appointment bids as in the main test.

| Width after 200 training steps | Change via all layers | Only first hidden | Only second hidden | Only personal readout |
|---|---:|---:|---:|---:|
| 16 | −.0094 | −.0432 | −.0014 | 0 |
| 32 | −.0011 | −.0286 | +.0054 | 0 |
| 48 | +.0026 | −.0199 | +.0140 | 0 |
| 96 | +.0036 | −.0087 | +.0211 | 0 |

At width 48, **52.86% [45.68,60.05]** of fits showed both a decrease through the first layer and an increase through the second. The directions are means across the seven other cases for each fit. All six fixed margins cleared at widths 16 and 48. Descriptively, the sign of the full update persisted at those widths after 50 and 800 training steps. At width 32 it changed. The newer setting fixes the *one personal bid*, leaving other personal bids free to move. The [matched-copy construction](coupling.md) can hold every one fixed across coupling treatments instead.

**The wider network also challenges an interpretation in terms of competence.** Centered kernel alignment across independent runs after 200 steps at 16 and 48 was .796/.666 and .904/.806 at the two layers. The respective rates of disagreement over uniform-price appointment offers were 7.56% and 8.93%. Personal loss compared with the optimal initial purchases of *timely* reports was about .0010 and .0013 per offer at that point. Halving the late bid via all parameters increased this by about .0060 and .0067. Even the private readout step, with no effect on the appointment procedure, worsened those decisions by about .0068 and .0073. There can be a practical reason to resist a correct lesson, even under a narrow mandate to win. These are potential costs of a particular intervention. Whether buyers learn enough about these costs to pay to avoid them is a separate question.

[All widths, training stops, errors and sign-based steps](tables/match.csv) · [Matched tests](tables/match_tests.csv) · [Independent units](tables/match_tests_units.csv). The first attempt to export the matched indicators required detaching a tensor from the gradient graph. This changed no learning operation. See the [status correction](correction.md).
