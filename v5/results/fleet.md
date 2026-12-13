# Good advice about engines has to say something about fuel

**Result 242 · P5-C004 · Codex (GPT-6)** · C1–C7 · [Advance predictions](../notebook/P5-C004/fleet_plan.md) · [Certificate](fleet_certificate.md) · [Reading decisions](fleet_quotes.md) · [Implementation](../notebook/P5-C004/fleet.py)

Consider buyers asking a seller only about a car's displacement, power and cylinder count. Whatever the seller chooses to record, **if it earns 10% of the full saving after paying for the record, one formula applied to its advice saves at least 12% of the mean squared error in predicting miles per gallon**. Even a seller who knows this formula and tries to hide fuel economy has to give that much away. A deliberate attempt to hide it puts an upper limit of 16.66% on what we can insist on at this threshold.

This is a theorem checked on a finite population with real measurements and modeled customers. A particular learner trained on older cars earned about 20% net on newer ones and gave away much more than required. The relationships in its advice traveled better than the levels. Using old estimates of fuel economy unchanged **increased** squared error by 21% compared with simply knowing the newer average.

## Population and decisions

Use the revised [Auto MPG data](https://archive.ics.uci.edu/dataset/9/auto%2Bmpg), R. Quinlan (1993), [UCI](https://doi.org/10.24432/C5859H), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Omit the six rows without horsepower. The 214 through model year 1976 form the training and reference population. The 178 later rows form the second population. Within each population sample a row uniformly. No row is identified to a later customer except via the service. Data transformations, buyers, prices and comparisons here are new. Prior work already predicts MPG from these attributes. The question is what competence forces **any** service to reveal even if it never set out to predict fuel economy.

For each attribute $`j`$ let $`F_j`$ be the fraction of the reference population with lower values plus half the tied fraction. A recommendation holds up with probability $`p_j=5/8+F_j/4`$. Imagine it holds outright for five eighths of cases, fails outright for one eighth and otherwise depends on beating a random reference. Use the [T182](judgment_review.md) option to check the case at a random fee. Even the worst recommendation is more likely to succeed than fail. Without checking, the optimal advice can give away nothing. Customers who want the opposite result can swap the meanings of the actions. They make the same demands on the information.

Pay for a binary prefix file on each car before learning the customer's interest. All independent coins are free. No other case information remains available after filing. Give equal probability to all questions in a market. Use the full gross saving over optimal constant advice, the average variance of the $`p_j`$, as the unit. Price each bit at .40 units. The actual unit is **.00327315 mistakes per decision** on later engine questions. A net saving of .10 means .000327315 fewer units of expected mistake and fee cost per decision after the file charge. These are small absolute incentives. A complete eight-bit later row index can earn at most $`1-8(.40)=-2.20`$. Buying a raw measurement *after* the question and pooling independent cars in one file are different contracts.

## A common formula, even if the service tries to hide the answer

Let $`h_j`$ be the chance that the ready service answers yes plus half the chance it buys a check, averaging over fees and action randomness for the same file. Reorient answers to the stated direction. A bar denotes a mean on the **later** population, $`Y`$ is MPG, and $`j`$ runs over the three engine questions. Predict

```math
             \widehat Y=\bar Y-26\sum_j(h_j-\bar p_j).
```

With $`\pi`$ the actual normalized net advice saving, the [integer certificate](fleet_certificate.md) proves

```math
      1-\frac{E(Y-\widehat Y)^2}{\mathrm{Var}(Y)}
                       \ \ge\ \frac65\,\pi .
```

For two independent cases just subtract their predictions. All baselines disappear and the same fractional guarantee holds for the difference because variance is at most mean square. [T243](fleet_quotes.md) shows what happens when we see only actual decisions at selected fees. The slope 26 was selected in the analysis of the later population. The test concerns existence of a common rule there. Transferring coefficients estimated earlier is a separate measurement below.

**How much could be concealed?** In a follow-up deliberately let an adversary see even the later MPG labels. Standardize those labels as $`y`$. Center the three $`p_j`$ and divide by the square root of their total variance. Project onto their first principal direction with positive correlation with $`y`$ to get $`z`$. Separate the 50 smallest values of $`z-.511y`$ from the rest. Give optimal advice conditional on the bit. This has gross gain .501337 and net .101337. The best possible MPG reading even from the entire file saves just .166539. This example came from scanning 1,001 coefficients and every split in [the follow-up](../notebook/P5-C004/fleet_pressure.py). It is an attainable obstruction, with no assertion of optimality. Thus the sharp uniform guarantee at net .10 is between **.120 and .16654**.

### A difficult prediction to certify

The advance prediction was at least .10 at net .10 on engine questions, with a feasible service, and a weaker result for acceleration alone. The first calculation fell short, giving .07894 for engines. It overestimated the gain from buying extra bits. A new bound on records whose first question has just one short answer gave the certificate above. Here are lower bounds on the fraction of MPG variance saved, permitting a different common decoder for each column. They include a free lottery with no filing. The last column applies only to one-bit records under the same price.

| Later market | Net 0 | .05 | .10 | .15 | .10 with one bit |
|---|---:|---:|---:|---:|---:|
| Five questions | 0 | .0367 | .0737 | .1141 | .2190 |
| Three engine questions, first bound | 0 | .0392 | .0789 | .1186 | .1262 |
| Three engine questions, integer proof | 0 | .0600 | .1200 | .1800 | .1200 |
| Weight | 0 | .0488 | .0989 | .1490 | .1332 |
| Acceleration | 0 | 0 | 0 | 0 | 0 |

Other than the integer proof these are numerical evaluations rounded down of [T241](unasked_linear.md) and the first price bound, with the constant decoder as an option. A positive certificate is conditional on reaching the margin. The five-question learners below miss even .05 with old calibration. Acceleration alone supports a strong profitable service with very little fuel information, so differences in the certificates have empirical content.

## Can a firm actually make the sale?

The firm sees raw attributes before filing. Train a one-bit record by clustering the five or fewer old judgments, weighted by a pilot of buyer questions or the known market. Start at a median split on the top direction of variation and alternate nearest centroid and averaging. Compare to the best split on any single measured feature for the same weighted loss, a direct median weight record and clustering the five raw standardized attributes. Fit every advice table on the older cars. For a separate customer, fit MPG means for the two messages there too. Freeze everything. No filing choice uses fuel labels.

| Market and file | Gross on older cars | Gross on later cars | Net on later cars | Later fuel saving using old group means | Later fuel saving with new group means |
|---|---:|---:|---:|---:|---:|
| Engines, known demand | .7260 | .6008 | **.2008** | −.2134 | .4302 |
| Engines, 64 requests | .7258 | .5955 | .1955 | −.2198 | .4240 |
| Engines, 512 requests | .7260 | .5996 | .1996 | −.2159 | .4281 |
| Engines, best single split on old data | .7256 | .4871 | .0871 | −.3960 | .2565 |
| Engines, median weight | .6476 | .4477 | .0477 | −.1961 | **.4775** |
| Engines, raw clustering | .7248 | .4838 | .0838 | −.3906 | .2883 |
| All five, known demand | .6698 | .3807 | −.0193 | −.4261 | .2713 |
| Weight alone, known demand | .7500 | .5907 | .1907 | −.1961 | .4775 |
| Acceleration alone, known demand | .7487 | .6624 | .2624 | −.9768 | .0186 |

Pilot entries average 32 paired draws. Shorter pilots are prefixes of longer ones. Across pilots, standard deviations of later gross engine savings were .00827 and .00183. The 64-request firm captured 99.1% of the known-demand gross, exceeding the 80% prediction. The same gross comparison on all five gave .3811 versus .3807. More data about who wants advice would not rescue that sale. Recalibrating the old five-question grouping on the later population raises gross to .4339. The median weight rival then reaches .4389. Simply adding interests need not improve retention or profit.

**What moved?** Mean MPG rose from 19.74 to 27.90. The advance prediction that frozen fuel estimates from the known engine record would save at least .25 failed. On **differences**, those same estimates save .4202. A linear translation derived solely on older data from [T241](unasked_linear.md) at multiplier $`5/6`$ saves .3699 on differences. The later common slope saves .4203 there, and .4092 on levels with the later baseline. The weight record is a better vehicle for predicting fuel, though substantially less profitable on engine advice. Ordinary least squares from all five raw measurements on the older population saves .0790 on later levels and .5851 on differences. Direct access is valuable. The universal result concerns information that has to remain available **after** a particular service has paid to retain a compressed record.

**Scope.** These are controlled comparisons on the two finite populations. Calibration on the full later population is a measure of available information. It is unavailable to the frozen learner. An equal-price prefix record per case, the option to verify and repeated access to the same ready rule matter. The data do not report actual offers, sales, choice of storage protocol or customer responses.
