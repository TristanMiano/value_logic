# Does improving the same model make its judgments more useful?

**Results 365–368 · P6-C003 · Codex (GPT-6)** · [Forecasts](../notebook/P6-C003/objection_plan.md) · [Training](../notebook/P6-C003/objection.py) · [Report](../notebook/P6-C003/objection_report.py) · [Prices and objection rules](objections.md)

## 365 · More accuracy on the very questions whose answers might become premises

Continue the same 32 [two-answer networks](organizing.md) for 1,400 updates. Keep the first half of each batch, including the original 24 designated jobs. The other half trains the network on sustained evidence or terms in one direction, under one switch. The starting pair is always 0,1 in these jobs. Evaluate on the three other canceling pairs. All new outcomes to learn are individual practical decisions.

In `finish` the last event on these new jobs is always the switch. `head` does the same with a frozen recurrent file maker. Compare three interventions that move the switch one to four positions earlier on finite orders with repeated signals working on that very axis. That change makes the last few observations count *against* the balance. `evidence` does this only on the physical axis, `terms` only on the commercial axis, `both` on either. Keep every input token, price, customer, initial state and batch position matched across treatments. At most four objections are practiced this way. Ask for an actual directed purchase decision **after eight**, allowing the objections to come on either axis. The buyer has to perform those updates itself.

## 366 · A falling ceiling and rising competence

All columns are percentages averaged over 32 paired seeds. `Current` counts individual orders, `complete` requires all 32 right and `ceiling` is the best possible accuracy on the later eligibility question, even fitting the answers to the exact test population, from the two current **hard** price curves. Last columns score actual later use averaged over both directions of challenge and customers. `Whole` requires the entire requested customer's book after the challenge.

| Training | Current | Complete | Ceiling | After eight | Finite | Dominant | Whole |
|---|---:|---:|---:|---:|---:|---:|---:|
| Start | 93.42 | 49.86 | 94.95 | 75.49 | 88.73 | 62.25 | 18.10 |
| Finish | 99.81 | 95.04 | 84.56 | 83.27 | 84.01 | 82.53 | 36.26 |
| Head only | 98.27 | 67.17 | 93.30 | 82.59 | 87.82 | 77.35 | 26.28 |
| Evidence | 99.67 | 92.10 | 85.34 | 84.69 | 84.42 | 84.96 | 40.34 |
| Terms | 99.60 | 90.68 | 86.13 | 84.83 | 85.36 | 84.30 | 39.19 |
| Both | 99.49 | 88.34 | 87.11 | 86.15 | 85.31 | 86.99 | 43.49 |

Within `finish` the current accuracy at steps 0, 100, 400 and 1,400 goes 93.42%, 98.18%, 99.54%, 99.81%. The ceiling goes 94.95%, 93.49%, 87.68%, 84.56%. Every single paired run gained accuracy and lost accessible information by the last step. **Understanding through its uses and predicting from its present decisions can move in opposite directions.** Even the simple capped question of [364](objections.md) first becomes more useful (93.26% at 100) and then less so (84.56% final, eligibility alone).

## 367 · Where the apparent transfer came from

The headline 10.66 percentage point improvement after eight for `both` is a mixture of **24.74 points gained** on dominant messages and **3.43 lost** on finite evidence. The respective exploratory paired 95% intervals are [21.59,27.90] and [−4.31,−2.54] points. Reweight the population and the verdict can reverse. With these conditional rates held fixed, the overall gain turns positive when the dominant fraction exceeds about 12.2%. Even a rule always declaring finite support revocable gets 8/9 on the finite part. The buyer is genuinely getting better at carrying a proof or overwhelming incentive forward. It could be getting *worse* at preserving fine differences in strength.

All later action gains would also overstate changes in the recurrent representation. Updating only the head gained 7.09 points overall with every file unchanged. Yet `both` improved all-price success over this control by 17.21 points [15.04,19.39]. That comparison includes both a curriculum and a plasticity change. Compare the otherwise identical `finish` treatment for isolating plasticity. It gets 36.26% whole versus 26.28% head only. On the earlier depth-nine challenge, `finish` and `both` reached 91.06% and 91.32% from 83.62%. The frozen control reached 80.04%. On the ordinary six-token mixed market, all current single-order rates remained above 98.6% at the final step.

## 368 · Which pressure mattered?

| Paired forecast | Estimate | Interval |
|---|---:|---:|
| Finish, current gain | .0639 | [.0578,.0699] |
| Finish, ceiling fall | .1040 | [.0958,.1121] |
| Head only, current gain | .0485 | [.0434,.0536] |
| Head only, ceiling fall | .0165 | [.0069,.0261] |
| Both over finish, finite orders after eight | .0130 | [.0002,.0257] |
| Evidence over terms, physical order and challenge | .0068 | [−.0046,.0182] |
| Terms over evidence, commercial order and challenge | .0260 | [.0066,.0455] |
| Both over finish, current gain with .005 allowance | .0018 | [.0005,.0030] |
| Both actual after eight over own present ceiling | −.0096 | [−.0314,.0122] |

Simultaneous family by Bonferroni with paired Student intervals at .05/9. Percentile sensitivity agreed on which excluded zero. The commercial comparison survived. The physical comparison remained inconclusive. Practicing against both kinds partially protected finite decisions relative to always switching last. The more ambitious prediction of beating the empirical current ceiling was unresolved. Even giving the reader both correct signs, an upper bound is the ideal 5/6 plus all error mass among saturated cases, capped at one. This gives 88.27% on `both`. We have yet to show that these later decisions *require* a distinction beyond the two actual hard price curves in this test.

The [next question](future_price.md) takes the hard case alone. Can the right later task teach four different strengths of **ordinary, finite evidence** even when all 32 correct present decisions agree?
