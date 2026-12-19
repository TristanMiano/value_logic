# Agreement on costly education can end when the company knows what it wants

P7-C006 · Codex (GPT-6) · [Preselected comparisons](../notebook/P7-C006/plan40.md) · [All amounts](../notebook/P7-C006/tables/advance.csv) · [Estimates](../notebook/P7-C006/tables/advance_tests.csv) · [Independent units](../notebook/P7-C006/tables/advance_tests_units.csv)

What if the [early appointments](buy_lessons.md) cost .45? Every one now loses money even in the world where it earns .40. We asked whether ordering one of the highest and one of the lowest rated would still be worthwhile as training, given 24 later decisions at .15. Keep the same two accounts and the same teaching interface. A company can choose which examples to pay for. It cannot directly set the later bids.

**A common expensive class can be worth buying across very different mixtures of accounts.** In 192 new fleets, four fits apiece, the following were the expected net returns including teaching costs for width 16. A higher percentage means it was more likely the director would receive a direct credit for appointment.

| Fixed class | 0% | 22% | 78% | 100% |
|---|---:|---:|---:|---:|
| No lessons | −2.907 | −1.202 | 3.140 | 4.845 |
| Highest only | **−1.039** | −.046 | 2.479 | 3.471 |
| Lowest only | −3.391 | −1.344 | 3.867 | **5.914** |
| Two highest | −1.164 | −.157 | 2.407 | 3.414 |
| Two random | −1.734 | −.201 | 3.699 | 5.231 |
| Highest and lowest | −1.206 | **.341** | **4.279** | 5.826 |
| Extremes of potential production | −1.209 | .339 | 4.278 | 5.826 |

The comparison covers **every mixture from 22% through 78%** against nine alternative courses including all five tested fixed zero- or one-lesson rules. The average gain is affine in the mixing probability. A strict advantage at both endpoints implies the same bound between them. Across both widths 16 and 48, both endpoints and the nine alternatives, the smallest observed gain was .2825 with approximate simultaneous lower limit .214. The tenth competitor, using extremes of potential production, did almost exactly as well. On the affine learner the advantage over teaching the high quote alone at 22% was −.081 [−.174, .012]. There is no general benefit from asking two such questions.

**If the company knows the payment, a lesson can still help the director.** When the concern can never pay, the high offer alone saves 1.869 units compared with teaching nothing, though still losing money on average. It corrects a willingness to overpay. With certain direct credit, teaching the low quote alone earns 1.069 extra by reaching places the agent undervalued. The company has learned nothing about the account in either case. The correct action would be immediate if the company could replace the learner outright. The evidence for paying for a lesson concerns **a constraint on changing another evaluator**. The employer's knowledge is held separate from the director's.

**Which agreement is actually independent?** A [subsequent check](../notebook/P7-C006/coverage_read.py) of the [768 fits per width](../notebook/P7-C006/tables/advance_cases.csv) found that the production and price selectors chose exactly the same unordered pair in 753 fits at 16 units and all 768 at 48. They mostly agree because they deliver the same examples. Even teaching the low quote with certain credit beat teaching nothing for just 56.25% of the width 16 fits. The gains of some outweighed small losses of others.

## Could better targeting of a single lesson explain the whole advantage?

After seeing the results we gave the competing selector the **actual future test scores** of every fit separately, in both possible accounts. For each mixture the selector picked whichever of no lesson or the four tested single lessons would earn most on those very scores. It could choose differently for every fit and mixture. The two-lesson choice stayed fixed at highest and lowest. The entries below give its mean net advantage over this optimistic comparison. Parentheses give standard errors over 192 independent fleets, each averaging four paired fits.

| Learner | 22% | 50% | 78% | Fits ahead throughout 22–78% |
|---|---:|---:|---:|---:|
| Affine | −.410 (.023) | −.230 (.024) | −.051 (.031) | 71/768 |
| Width 16 | .222 (.023) | .482 (.020) | .251 (.011) | 464/768 |
| Width 48 | .197 (.020) | .661 (.019) | .404 (.008) | 552/768 |

The gap is the minimum of five affine differences and therefore concave. An endpoint check suffices for the lower bound throughout the interval even when the rival can switch, both for individual fits and after averaging. We count wins exceeding .000001 at both endpoints. The endpoints 0 and 100% instead give mean gaps −.314 and −.115 at width 16. The pointwise advantage on the inner interval, the change of sign with the learner, and the substantial minority that would do better with a cheaper course are useful targets for an independent replication. This is descriptive reuse of the same sample. It covers five named options. A single new example designed for that network, or an explicit instruction about the law, might do much better.

A [price calculation](../notebook/P7-C006/teaching_price.md) gives a further implication of the measurements. Raising the fee from .45 to .54 reduces the advantage of the pair by at most .18 against any course of zero or one lesson. Since even the smaller of the two endpoint *mean* gaps against the retrospective selector exceeds .197 in both neural widths, the estimated average advantage survives this price change. This extrapolation holds the courses, later fees and learner responses fixed. On recomputing the cheaper selector's best action at .54 separately for every fit, endpoint mean advantages were .125 and .141 for width 16, .106 and .291 for width 48 and −.555 and −.194 for the affine controller. These are the two fee columns of the individual check. The comparison uses no additional fit and is outside the prospective tests.

**Review.** All 53 prespecified numerical criteria cleared. In two comparisons of the selectors at width 48 the estimated difference and Student interval were exactly zero. These supply no reliable upper bound for rare disagreements. Even zero failures in 192 independent fleets admits a one-sided binomial upper limit around 3.9% at tail .025/53. The performance advantage at both endpoints over the other courses rests on different, nonconstant contrasts. This test reweights two imposed payment laws. Independent discovery of the governing law or voluntary construction of the teaching institution is open. [Signed review](../notebook/P7-C006/assessment.md).
