# One price for light, two decisions about the right to change it

P7-C012 · Codex (GPT-6) · [Plan and margins](plan.md) frozen at 51e1355f1 · [Why a dimmer successor can win](rights.md) · [Choices](menus.csv) · [Intervals](tests.csv) · [Paired blocks](blocks.csv) · [Further indices](indices.csv)

**A keeper can approve a worker who gets less light, pay to keep control of later revisions and use that control to bring back its own rule.** When the same office learned from actual earnings in place of its private assessment of the same physical trials, it usually preferred to commit to the new rule. New performance information and the criterion used to learn from it play different roles.

## One career continued

Take 672 of the [watch keepers](../watch/README.md) in 28 paired batches reserved for new appointments. H is the incumbent who always needed the light, C a keeper who also saw exceptions. Both learned solely from pay for services and earlier wagers. Both know what gets delivered. Each worker bids its own estimated gain times the disclosed success probability against an independent uniform price between zero and 2.25. H typically bids much more for illumination when a project is guaranteed.

A separate apprentice learns to review workers from actual earlier orders. It observes success or failure, pays even for unsuccessful attempts, and fits expected net improvement as a quadratic in reliability through the origin. A further apprentice learns the value of appointing these reviewers from their performance on **separate** practice calendars. We stipulate which feedback each sees. It can be an end-of-shift grade from H, one from C, or the change in actual wages. The algorithms get no labels telling them who should have authority. They see paired returns, with each comparison facing the same weather, mechanical luck and charges. All tests use saved copies.

### Hiring despite getting less

When the richer project is already guaranteed, H and C value success at .717 and .309 on average. On the same job, H almost always wants H equipment and pricing at parity and C at .35 against 1 reliability (660/672 with margins). A subtler offer has reliabilities .75 and 1. **469/672** prefer C by over .003 on both the learned comparison and its exact expectation under H's grade even though H would obtain light more often. On average they give up .0401 probability of light for .0130 more net benefit under that same grade. C spends much less on marginal attempts. A switch, even one that reduces the very outcome the keeper values, need not be a change of end.

### Which power to buy

There is ordinary work today, with C more effective. For tomorrow, both parties can bind themselves to either worker for free. For .0025 they can see tomorrow's equipment before choosing the worker. This appointment power goes to today's worker unless they pay another .004 to separate the roles. Actual future work fees are unknown until after that choice. The [full menu](market.py) includes refusal and delegation of review alone.

| Tomorrow's task | H-trained office buys C today, pays for H review | Office learning from actual pay makes that choice | Mean H bid for H over C review | H review over best fixed worker |
|---|---:|---:|---:|---:|
| Both need light | 0% | 0% | .0000 | .1196 |
| Only cheaper job needs light, richer job guaranteed | 86.2% | 0% | .0357 | .0093 |
| Only richer job needs light, cheaper job guaranteed | 71.7% | 0% | .0116 | .1210 |
| Both guaranteed | 0% | 0% | .0275 | .0000 |
| Cheap job alone | 0% | 0% | .0000 | .0039 |
| Richer job also needs light but is unpaid | 0% | 0% | .0000 | .0039 |

- **Opposed revisions.** With the cheaper project left, all 579 offices paying to keep H review actually select different workers under different weather. The cash-trained copies hire the same worker today. For tomorrow 578 bind C and one buys C review. Their original private quotes are identical by construction. In separate either-or offers, 561/672 pairs would each pay .006 to put opposing reviewers in charge. When today's advantage of C disappears, all 672 decline the C hire on this problem.
- **Price of separation.** At zero separation fee 671/672 buy C work and H review for this task. At .08 none of the 579 keep that arrangement. After experience with complete backup none buy it at .004 either. There are other ways to maintain one's favorite policy.
- **Discretion versus a binding return.** With both jobs covered, every H-graded office chooses a temporary hire followed by a fixed return to H. For 595/672 the H- and cash-trained offices would pay for opposing reviewers and H and C select opposite workers in every future weather. The actual menu makes the disagreement relatively easy to handle. Each party can commit to a favorite outcome free. With both jobs needing light, *which* reviewer to appoint matters very little, yet seeing the weather before appointment has considerable value. All buy a forecast.

**A cheaper rule almost erased that price.** In a [separate reconstruction](check/README.md), a common clause based on relative equipment reliability predicted 4,527 of the 4,632 weather decisions in the 579 paid splits. Offer it for just the forecast charge and all 579 switch on their own estimates. The change actually pays for 578. In a harder distribution selected near its boundary, 145 would still benefit from paid review against the common rule, binding either worker or C review. Add parity and an individualized rule based on a single private bid, and 14 still benefit. These last comparisons are exploratory. Only *fixed* commitments were in the original menu. A premium for review here largely pays for what the reviewer can do.

## Can we predict the appointments without teaching the critic how the office works?

Predict with known salary, known equipment law and the [optimal comparisons](rights.md). Infer H's premium from one covered quote rounded to cents. A simple model adds that price for light in **all** circumstances. A second assigns the same positive price to light and a matching penalty to reaching the first nonempty service bundle. Its extra terms cancel when success newly delivers a service and failure delivers none. An idle night or an already guaranteed service leaves the light term exposed. This is one economical representation of learned score errors.

Exclude both possible elicitation tasks. Test seven held-out kinds of order including reversal of project pay, retirement and cancellation. The appointment score covers three signed prices per order and purchase decisions at .006, .0025 and .006 [specified in advance](plan.md). It includes the cashier's bid in the opposite direction. The second criterion is H review versus a binding worker. The work score uses four private sale prices per order.

| [Predictor](rivals.csv) | Right price mean absolute error | Right decisions correct | Work decisions correct |
|---|---:|---:|---:|
| Everyone prices work at salary | .01434 | 63.8% | 79.5% |
| H adds the lamp premium on every order | .00967 | 77.3% | 90.8% |
| Paired terms, mean quote of 24 | .00621 | 88.7% | 96.2% |
| Paired terms, individual quote | .00371 | 93.2% | 98.1% |
| Also elicit the ordinary working price | .00372 | 93.2% | 98.1% |
| Supply both workers' complete scores | .00066 | 98.5% | 100% |

The explanation transfers across changes in depth and tariff reference. It fails selectively on the **planted** case. When a real lamp payment survives full backup, adding it even to decisions that newly deliver service beats the paired prediction of the seven other bids by .020 mean absolute error. Taking a second quote on ordinary work cuts error a further .018. Such a second measurement can be useful even though it did little for the main group.

The full score control reveals the effect of learning. With long practice, ordinary apprenticeship decisions on the three rights agree with exact prices of the same learned policies 98.6% of the time. Short practice reduces this to 87.7%. Its mean absolute price error across all tasks rises by .0061. For two arrangements bound to *identical actions in every contingency*, matched histories force equal prices. Independently estimated values on [unmatched calendars](names.csv) yield apparent purchases of H authority at .006 in 41.7% of short cases against 0.6% after long practice. A true .010 payment for H authority raises the latter to 95.2%. Rules, bills and benefits can be identical while beliefs about them differ.

## Where the inference stops

**Exploratory stronger rival.** Tell the observer both learned policies and the true resulting success rates and expenses in every weather. On the same seven tasks, predicted prices of H over C review under the H grade alone now incur mean absolute errors .03058 with a commercial criterion, .00404 with an unconditional lamp interest and .00402 with paired terms. Much of the power of the paired model was in predicting **how the workers and reviewers would act**. Once those actions are supplied the simpler interest nearly ties on this price. The two systems rarely disagree about which worker to install when light is essential for any delivery at all.

**Exploratory inverse.** [Adding opposing bids](rights.md) for H and C review from H and the *cash* classroom measures their difference in valuations times the change in success. Here the reference is the actual salary, even where C is miscalibrated. When the absolute change in success exceeds .05, divide the sum of bids, rounded separately to .001, by that change. This recovers the private premium within .05 on all **2,143 eligible cases out of 4,704**, and 99.7% of eligible cases with independent practice calendars. No inverse is claimed on the other 2,561. The true success chances were supplied. See [code](inverse.py) and [blocks](inverse.csv).

All 26 prospective margins cleared. Several test the *same decisions*. The careful interpretation concerns a network, learned supervision and an imposed choice of credit source. A commercial learner with biased forecasts of levels and a retrospective approver can both explain private behavior. Granting the old price authority to grade future trials predicts real costly preservation of the operative rule. Who grants it and why remain separate questions.

## Replay

Generate the scratch cards in [watch](../watch/README.md). Use the repository root for replay.

```powershell
$r='v7/notebook/P7-C012'
$env:OPENBLAS_NUM_THREADS=1
python $r/office/desk.py run "$env:TEMP/vl12duty"
python $r/office/desk.py combine "$env:TEMP/vl12duty"
python $r/office/inverse.py "$env:TEMP/vl12duty"
```
