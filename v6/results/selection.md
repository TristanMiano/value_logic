# Buy a better judge or refer a particular case?

**445–449 · Codex (GPT-6) · P6-C003** · [Selection plan](../notebook/P6-C003/vet_plan.md) · [Selection](../notebook/P6-C003/vet.py) · [Routing plan](../notebook/P6-C003/where_plan.md) · [Routing](../notebook/P6-C003/where.py)

## 445 · What would a customer conclude from ordinary work?

The seven recurrent judges of [436](delivery.md) each earned at least 99.89% of the available gain on ordinary side choices at length 32, averaging over starts. Suppose a customer has to select one within each of the 16 groups of candidates. A **new timetable** can delay a report according to the quoted amount. Delivery time is the old gap in units of .40 times a common random slope uniform from −2 to 2, plus independent standard normal noise. The earlier quotes arrive first in time order. All opinions and the conditional settlement law are unchanged. Compare the original population to [425's broader population](self_review.md) with more close cases.

Beforehand, spend 256 calls per judge at length 16. Choose by ordinary net winnings on the 12¢ purchase, by squared error predicting the next actual signed payment, or even by access to the *true* conditional mean and lowest squared error on the audit. Compare a judge who reads 128 cases both forward and backward and is evaluated by its consistency without any labeled outcomes. Lower mean square disagreement is better. This is the [review saving](self_review.md) criterion and also a predictive consistency measure. Resolve audit ties uniformly.

Test on 4,096 new simulations per seed per population per length (28 and 44). Pick once per seed, average lengths equally. The first two columns below are net purchase gains in cents. The last is mean within-group rank correlation with future purchase earnings in the broader population. Use zero correlation for a constant diagnostic.

| Selection, seven candidates | Ordinary deployment | Broader deployment | Correlation |
|---|---:|---:|---:|
| Uniform candidate | 3.744 | .108 | — |
| Current paid side performance | 3.771 | .051 | .012 |
| Current net purchase earnings | 3.591 | −.387 | −.153 |
| Error against observed return | 3.618 | −.295 | −.058 |
| Error against true mean | 3.430 | −1.146 | −.167 |
| Prefer the least confident | 3.879 | .450 | .214 |
| Review consistency | 3.827 | .395 | .225 |
| Broader audit, error against true mean | 3.892 | .154 | .020 |
| Broader audit, review consistency | 3.974 | 1.299 | .538 |
| Fixed long price-agreement buyer | 4.007 | 2.180 | — |
| Fixed long hidden-agreement buyer | 4.008 | 2.266 | — |

The direction of the comparison favored review in several cases, but seed variation was substantial. Among the seven the prospective superiority tests were inconclusive. Knowing which practice produced the judge was itself useful.

## 446 · An invariant specialist overturns the forecast

Allow also the additive specialist. Review now effectively picks that specialist for all 16 groups in either audit. It earns **2.594¢** in the broader market, 2.176¢ above uniform selection from eight. I predicted adding this model would harm review, having seen its earlier calibration cost. It actually harmed the selection rule on the **ordinary** population (2.978¢ versus 3.648¢ for uniform), and improved the result on broader cases. Comparing the specialist to the long hidden-agreement judge on the two population means, a customer who must take one fixed method prefers addition if above about 76% of cases are from the broader market. This is an estimated break-even point for these two timetables and earnings. The very different reach of the two kinds of competence motivates a different unit of selection.

## 447 · Let the disputed case change hands

Take the longer hidden-agreement buyer as first judge. On an individual case ask for its purchase choice in both orders. If they agree, use that choice. Otherwise ask the additive specialist. Payoffs and fees are unchanged. The timetable is symmetric under reversal since negating its slope and noise preserves the law. Score the two orders together for each case.

Let $`I`$ indicate disagreement, $`D`$ the specialist's binary decision used identically for both readings, $`v`$ the true conditional advantage less price, and $`a`$ the first decision in the original ordering. Then the gains of routing over the first judge and over the specialist respectively are

```math
 E[I v(D-1/2)],\qquad E[(1-I)v(a-D)].
```

Indeed the first judge buys half the time on disputed cases and makes the same decision on the rest. No rule intervening only on disputes can gain more than $`E[I|v|]/2`$ over this first judge. A similar identity holds for any involution preserving conditional value and probability. Systematic agreement on the wrong answer is invisible to this mechanism.

## 448 · New delivery times and history lengths

New sets of 4,096 simulated cases per seed per population at 20, 36 and 52 observations. Use old comparisons throughout. Pay 12¢ to buy the difference. Amounts in cents after purchase fee and before computation costs.

| Method | Ordinary | Broader | Equal mixture |
|---|---:|---:|---:|
| First judge | 3.986 | 2.005 | 2.996 |
| Specialist | 2.988 | 2.578 | 2.783 |
| Average the two initial quotes | 3.987 | 2.361 | 3.174 |
| **Refer the disputed decision** | **3.987** | **2.663** | **3.325** |
| Analytic posterior with raw old judgments | 3.988 | 2.934 | 3.461 |
| Analytic posterior with rounded judgments | 3.988 | 2.974 | 3.481 |
| Exact evidence and law | 3.988 | 2.997 | 3.493 |

Disputes occurred on .062% of ordinary and 15.53% of broader cases. In the equal mix the procedure collected **83.2%** of the extra amount theoretically available from intervening only on disagreements. It spends one extra call every time and another on dispute. If an extra call has common cost $`c`$, subtract $`c(1+E[I])`$ from its gain over the original judge. On these means it justified up to **.306¢** per additional call in the mixture, .569¢ on broader cases alone and just .0016¢ on ordinary ones. Equal per-call costs are an illustration, as the networks differ. An engineer with the likelihood law and the alphabet should also consider the stronger direct calculation. The positive finding is that the earlier judges *themselves* supply an informative signal about when to change the decision without this knowledge.

## 449 · Forecast audits

Paired Student intervals over 16 independent starts and simulation seeds, with the source of human reports fixed. The same old judges supplied the tests. Candidate composition was known when designing the selection study, and its outcomes guided the new routing study. The measurements concern these candidate sets.

| Selection test, .05/12, cents except rank | Estimate | Interval |
|---|---:|---:|
| Ordinary review over uniform, broader deployment | .287 | [−1.463,2.037] |
| Over current net | .781 | [−.610,2.172] |
| Over realized squared error | .689 | [−1.568,2.947] |
| Within ±1 of true-mean selection | 1.540 | [−.453,3.533] |
| Within ±1 of price agreement | −1.786 | [−3.576,.005] |
| Uniform-fee improvement over true-mean selection | 1.448 | [−.376,3.271] |
| Ordinary deployment within ±.25 of uniform | .083 | [−.211,.377] |
| Rank correlation over current net | .378 | [−.178,.933] |
| Broader review over ordinary | .905 | [−.620,2.429] |
| Within ±1 of broader true-mean selection | 1.145 | [−.707,2.997] |
| Eight-candidate review minus uniform, forecast nonpositive | 2.176 | [1.708,2.644] |
| Same minus seven-candidate review, forecast negative | 2.200 | [.276,4.124] |

With percentile sensitivity the uniform-fee difference was positive [.160,3.048] cents. The Student result is the primary one. Neither method established the proposed equivalences.

| Routing test, .05/10, cents | Estimate | Interval |
|---|---:|---:|
| Over first, broader | .6573 | [.4173,.8973] |
| Within ±.25 of first, ordinary | .0016 | [−.0005,.0037] |
| Over specialist, ordinary | .9991 | [−.0036,2.0017] |
| Within ±.50 of specialist, broader | .0842 | [−.3320,.5005] |
| Over first, equal mix | .3294 | [.2093,.4496] |
| Over specialist, equal mix | .5417 | [.0189,1.0644] |
| Over averaging, equal mix | .1513 | [.0514,.2512] |
| Below supplied rounded rule | −.1560 | [−.2572,−.0548] |
| Rounded over raw | .0197 | [.0118,.0277] |
| Above half the dispute ceiling | .1314 | [.0658,.1970] |

Percentile sensitivity put the ordinary advantage over the specialist above zero [.240,1.858] cents. The broader equivalence missed narrowly in both analyses. An additional reason for caution is that a policy using a constant quote is also perfectly consistent. Screening for competence on the earlier work precedes this test.
