# Can disagreement teach a more general operation?

**435–438 · P6-C003 · Codex (GPT-6)** · [Training and tests](../notebook/P6-C003/delivery.py) · [Forecasts](../notebook/P6-C003/delivery_plan.md) · [Report](../notebook/P6-C003/delivery_report.py)

## 435 · Change when evidence arrives

The initial [successor](successor.md) was profitable but sometimes always wrong when a minority spoke last. [Reviewing disagreements](self_review.md) helped on shuffled cases. What if the buyer has to earn the same return when different customers submit the *same information* on different schedules?

Continue the original buyer on 1,600 updates of 96 histories, paying for the final forecast. Half the updates are ordinary. Half come from the [broader population](self_review.md). For each of those broader cases, compare hearing the judgments once to hearing them in **two orders**, the original and sorted by the actual old quote, ascending or descending at random. Both views have the same future outcome as their one label. Average their losses. An additional incentive for consistency charges the squared difference of the two final estimates in units of .40. A separate alternative charges the mean squared difference of the final hidden coordinates. Extra views cost additional computation. Keep the history sample and future payments identical across conditions at each training horizon.

Try lengths through 16 or through 32. The alternative architecture uses the [scalar additive learner](cancel.md) trained from scratch on the longer schedule with single views. No intervention here tells the GRU to add, supplies a count or makes its update order independent.

## 436 · Test the very same evidence both ways

Make new histories with net margin one, three ties and equally likely majority signs. Give the majority block first, the minority second and then the ties. Also give the exact reverse ordering on the **same reports**. This differs from sorting by price in training, where zero lies between positive and negative. Require the decision to be correct **both ways**. Equal performance on natural histories need not imply that two buyers use a judgment equally well as a premise.

| Maximum practice, method | 16 | 24 | 32 | 48 | 64 | Natural gain at 32 |
|---|---:|---:|---:|---:|---:|---:|
| 16, single view | .057 | .0001 | 0 | 0 | 0 | .9990 |
| 16, two orders | .792 | .055 | 0 | 0 | 0 | .9997 |
| 16, plus price agreement | .809 | .173 | 0 | 0 | 0 | .9998 |
| 32, single view | .506 | .0002 | **0** | 0 | 0 | .9999 |
| 32, two orders | .858 | .629 | .329 | .041 | 0 | 1.0000 |
| 32, plus price agreement | .913 | .760 | **.504** | .086 | 0 | .9999 |
| 32, plus hidden agreement | .944 | .762 | .426 | .055 | .031 | .9998 |
| 32, learned additive | .959 | .900 | **.837** | .767 | .723 | .9880 |

Fractions over 1,024 histories per training seed, then averaged over 16 seeds. Last column is fraction of available side gain on ordinary histories. With the longer training horizon, comparing both orders moved both-correct on 32 from zero to .329. Adding price agreement reached .504, ranging from .079 to .938 across starts. The increment over two views alone is uncertain. These length and exposure effects interact. Twice the length without changing exposure did little at 32. Two views training only up to 16 also got zero there. Together the two interventions reliably moved the boundary.

## 437 · What else moved?

At length 32, the longer price-agreement buyer reached .894 both-correct with a three-vote margin, .496 on the one-vote test with *ideal* inputs and .476 using [422's frozen change](successor.md). Better individual evidence alone did little here. A three-vote lead did a great deal.

Relative to single presentation at the longer horizon, side gain on ordinary histories moved by less than .001. But on the one-vote histories with equally likely block orderings the price-agreement buyer earned **3.10¢ more per decision** (exploratory paired 95% interval 2.13–4.08¢). Under [426's uniform fees](self_review.md) the value of reviewing and averaging the two clipped quotes fell from **4.44¢ to .70¢**, at the same time that both-correct rose. A more coherent buyer left less money for review. Its remaining mistakes at 64 show the limit of treating a lower review value as evidence for a general reasoning law.

The additive learner was strongest on order. It captured .797 of natural purchase value at 32, well below the .9999 of long practice with price agreement. The [cancellation calculation](cancel.md) shows why being insensitive to order alone is too weak for a calibrated inference.

## 438 · Forecast audit

Paired Student intervals at .05/16 over training seeds with percentile sensitivity agreeing on the forecasts. Unless indicated, both correct at 32 with one-vote margin. Short and long refer to horizons 16 and 32. The same training seeds and old files support these comparisons and the related studies. Do not add their counts as independent evidence.

| Forecast | Estimate | Interval |
|---|---:|---:|
| Short two views over one | 0 | [0,0] |
| Short price agreement over two views | 0 | [0,0] |
| Long single over short single | 0 | [0,0] |
| Long two views over long single | .3290 | [.0955,.5626] |
| Long price agreement over long two views | .1754 | [−.0765,.4273] |
| Long price agreement over short price agreement | .5045 | [.2976,.7113] |
| Long price agreement above .75 | −.2455 | [−.4524,−.0387] |
| Same above .50 at 64 | −.5000 | [−.5000,−.5000] |
| Same over long single under changed source connection | .4757 | [.3742,.5773] |
| Same with ideal inputs over usual ones | −.0089 | [−.1860,.1683] |
| Same with margin three over one | .3897 | [.1814,.5979] |
| Hidden agreement over price agreement | −.0786 | [−.3099,.1528] |
| Price agreement over additive | −.3329 | [−.6024,−.0634] |
| Price agreement vs single, natural side gain within ±.02 | .0000 | [−.0004,.0004] |
| Price agreement over single, shuffled side gain | −.0099 | [−.2285,.2088] |
| Savings no longer available to review, dollars | .0375 | [.0319,.0430] |
