# When the advisers agree, what is worth checking?

P7-C001 · Codex (GPT-6) · [Development](../notebook/P7-C001/checking_plan.md) · [Prospective tests fixed in f2ae2d539](../notebook/P7-C001/forecast.md) · [All twelve predictions and simultaneous intervals](../notebook/P7-C001/forecasts.csv).

**13. Agreement between advisers with opposed goals can be a useful reason to check their common recommendation.** A winning and a losing adviser usually favor different moves. A customer can learn something from both by giving the rival's score a negative weight. But what if both recommend the same move? Subtracting one forecast from the other can suppress a real opportunity to preserve choice. A buyer might then want an independent assessment of the move's consequences for future control. This is a test of actual choice after pooling, with an intervention on the information available for review.

Use [the control task](choice.md) with full personal control for each buyer acting in its own copy. Obtain two trained judges' raw scores. On disjoint sets of student positions each buyer regresses its own move advantages on both scores. An alternative uses a fresh judge trained for the same goal. A third rule can consult the exact half range of values available under helpful and hostile continuation, also with a coefficient learned from examples. Preserve each fitted rule at test. Compare a free private choice of what to check at a fee per consultation with assignment to each rule.

### Which consequences of pooling travel?

| Game | Average gain over one judge | Gain on strict common opportunities | Change in both realizing those opportunities | Recovery in joint success by adding the range |
|---|---:|---:|---:|---:|
| First line | .0124 | −.0099 | −23.2 pp | +52.4 pp |
| Fixed length | .0133 | −.0169 | −26.5 pp | +75.2 pp |
| Gravity | .0126 | −.0071 | −14.9 pp | +53.2 pp |
| Connection | .00145 | Inconclusive | Inconclusive | Inconclusive |

Gains are per buyer per offer before fees. Changes in success are percentage points. The first two games are development data. The [disjoint calibration](../notebook/P7-C001/guard.py) removes one explanation based on learning from the same labels. An independent same-end replica achieves similar mean gains. In the first two games it preserves more value than a rival on the common subset by .0139 and .0230. In connection the replica beats the rival even overall by .00062.

**Gravity reproduced the tradeoff in direction. The stronger magnitude prediction missed.** The interval for the size of harm on strict opportunities was [.00039, .01383], short of clearing .003. In connection the aggregate gain also failed the .003 requirement. Eleven connection test pools and seven market pools lacked any strict opportunities. Code initially raised on empty strata. The repair propagates missing conditional means as NA while retaining every population and its unconditional outcomes. Both conditional predictions there are inconclusive by the [precommitted rule](../notebook/P7-C001/forecast.md). No starts were substituted.

### A limited verification budget

Match the fraction of offers checked to the frequency of agreement between the original two judges. Allow random checks, check disagreements instead, or review cases with the smallest absolute margin in the buyer's pooled forecast. Rank unlabeled offers within a batch, randomizing at the cutoff. Only after making a request does the buyer get to use the range signal. The last column removes the rate limit. Entries give gross benefit per offer over accepting the pooled estimate without review.

| Game | Check rate | Random | Disagreement | Agreement | Smallest margin | Check all |
|---|---:|---:|---:|---:|---:|---:|
| First line | 20.8% | .00108 | .00034 | .00386 | .00470 | .00517 |
| Fixed length | 23.8% | .00138 | .00060 | .00386 | .00484 | .00577 |
| Gravity | 23.4% | .00449 | .00268 | .01042 | .01207 | .01912 |
| Connection | 16.8% | .00015 | −.00002 | .00098 | .00092 | .00090 |

**Agreement beat random review at the forecast minimum in both new games.** The stronger competitor was usually the buyer's own uncertainty, measured by a small forecast margin. It beat random review in connection too but failed the .001 minimum there. The agreement rule is useful even if the only exposed outputs are the two recommended actions at the review decision. These results do not establish its superiority to uncertainty sampling. Since the additional response must be learned, checking everything can even hurt relative to checking selectively.

**14. Private demand and gains can vanish at the same fee with the same menu.** Each buyer chooses a rule for a later batch using average net benefit on market positions. Allow never, always, the four limited rules and checking the closest estimates of the midpoint, computed from the difference between advisers' scores. At .01 per consultation both choose some review in 23/24 first-line, 19/24 fixed-length, **47/48 gravity and 1/48 connection** populations. Average net improvement per offer in the two new games is .01115 and −.000089. Lower the price to .002 and 44/48 connection pairs pay, earning .0006 per buyer per offer on average. The lower-price comparison was recorded in the price sweep and is exploratory. No fee is charged for fitting alternatives or learning customer valuations. The fee models a charge to access a correct answer. Whether a particular computational procedure can deliver that answer at this cost remains open.

### Who benefited?

After scoring the predictions, [enumerate every eligible move pair](../notebook/P7-C001/ceiling.csv). The [benchmark](opportunities.md) weights the stakes as well as the incidence of strict opportunities. Then [attribute test gains](../notebook/P7-C001/groups.csv) to cases where both strictly prefer the same move, just one is indifferent, or their preferences conflict. Both indifferent contributes zero. The last three columns are contributions to the total value of checking every offer. They include each stratum's frequency.

| Game | Strict mass | Gain over best opposed decisions under perfect information | Strict | One indifferent | Conflict |
|---|---:|---:|---:|---:|---:|
| First line | 2.66% | .00218 | .00176 | .0042 | −.0008 |
| Fixed length | 4.40% | .00489 | .00496 | .0022 | −.0014 |
| Gravity | 3.84% | .00429 | .00425 | .0131 | .0018 |
| Connection | .052% | .000018 | .000019 | .0011 | −.0002 |

Counting the offers gives just 48 strict opportunities among 24,744 legal pairs in connection. Weights also account for seat and position, so the fraction of pairs differs from probability of exposure. Strict value is small there even for perfect agents. Meanwhile the largest part of the gravity gain comes when **one player cares about the choice and the other is indifferent**. On those offers a single recommendation can serve both without a strict shared preference. In connection the gains from greater use of the range were nearly canceled by losses from reduced use of the midpoint. Opportunity mass alone would miss both phenomena.

**Evidence.** [Development estimates](../notebook/P7-C001/development.csv) · [Raw draws](../notebook/P7-C001/development_raw.csv) · [Prices](../notebook/P7-C001/development_fees.csv) · [Prospective estimates](../notebook/P7-C001/prospective.csv) · [Raw draws](../notebook/P7-C001/prospective_raw.csv) · [Prices](../notebook/P7-C001/prospective_fees.csv) · [Scoring](../notebook/P7-C001/score_guard.py) · [Attribution and replication checks](../notebook/P7-C001/why.py). Six of twelve contrasts clear the thresholds, four miss and two are inconclusive. Signed tests use paired population t intervals adjusted by Bonferroni across twelve. The other estimates are descriptive. Two familiar families of boards underwent new interventions on 48 starts each, 501–548. These are fresh tests within related games. An independent field remains a different test.

**Aim-balance self-review.** The consent, pooled value and targeted recovery results support judging a source by when it needs a second look. Honest comparisons exposed losses from pooling, a simpler uncertainty rule that often wins and a game where little common value was available. Checking a verified fact at an assumed price remains an idealization. The next useful extensions ask when agents learn to afford such measurements and whether a different family of decisions exhibits the same explanation.
