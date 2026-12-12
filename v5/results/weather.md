# A forecast can be worth buying while its errors remain hard to see

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C7. [Test specification before scoring](../notebook/P5-C001/weather_plan.md) at commit 1d731dae · [Acquisition and scoring code](../notebook/P5-C001/weather_test.py) · [Implication for opposed users](weather_replacement.md)

A city customer has a plan based on a four-day temperature forecast. Should it pay to revise the plan one day before the event? Could an office decide this from earlier changes of plan alone?

**In a held-out year, the office earned 82% of the net return of a buyer trained on the full forecast and outcome history. Yet 32 temperature checks per city were enough to estimate the actual mean error more accurately than the complete record of changes did.** Giving the office both kinds of evidence lifted its return to 96% of the full-history rule. A strong pooled comparison leaves a smaller return to collecting the extra records. The gap matters for deciding whether to collect them.

## Where reality enters

The [American Statistical Association's 2018 Data Expo](https://community.amstat.org/stat-computing/data-expo/data-expo-2018) pairs archived US National Weather Service forecasts for cities with historical weather at nearby airports. I used its [original archive](https://ww2.amstat.org/sections/graphics/datasets/DataExpo2018.zip). Forecasts, dates and temperatures are historical. The following customers, purchases and comparisons are constructed. The exercise tests transfer of a proposed decision rule. It makes no empirical claim about which evidence people actually keep.

For each target day let $`Y`$ be the observed airport high less the early forecast and $`X`$ the one-day forecast less that same early forecast. Round each difference to whole °F and cap at ±16. Thus a factual prediction of $`E Y`$ concerns a **capped mean error** on matched days. Forecasting for a city and measuring at an airport can introduce systematic discrepancies. Agreement between forecasts alone will miss them.

An active plan earns $`Y-s`$ over the alternative. Its threshold $`s`$ is measured relative to the early forecast. It acts if the forecast difference exceeds $`s`$. This initially uses zero, then $`X`$ if the customer pays. For example, a relative threshold of 2.5 is crossed by an upward revision of 3. Whether this helped depends on $`Y`$. Reversing the actions and the stake yields the same improvement. The office sees the city, an equally likely threshold among the 32 half-degrees from -15.5 to 15.5, and an independent uniform fee between 0 and 4. Its whole rule for buying is fixed from the training data.

Define $`D_s=1_{\{X>s\}}-1_{\{0>s\}}`$. The actual value of consulting in a given city is $`V_s=E[D_s(Y-s)]`$. The net return at a purchase threshold $`x`$ clipped to $`[0,4]`$ is $`x(V_s-x/2)/4`$. This integrates exactly over offered fees. Compare all policies on **every** test opportunity, weighting sites equally and dates equally within each site. Full direct estimation uses all training observations to estimate $`V_s`$ separately for each city and threshold. It is an attainable comparison with that history. The hindsight rule uses test frequencies and is unattainable in advance.

The [panel builder](../notebook/P5-C001/weather_panel.py) takes targets from September 1, 2014 through August 24, 2016 for training. It scores September 1, 2016 through August 31, 2017. Requiring the two forecasts and the airport outcome, then at least 300 training and 180 evaluation dates, gives the following.

| Early forecast | Cities of 113 | Training rows / possible | Test rows / possible | Test dates of 365 | Days per retained city, test | Capped test revisions / outcomes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Four days | 112 | 70,776 / 81,812 | 33,024 / 41,245 | 297 | 196–297 | 53 / 282 |
| Two days | 113 | 71,860 / 81,812 | 34,230 / 41,245 | 306 | 203–306 | 3 / 102 |

Missing dates affect both the populations and the comparison of leads. Multiple forecasts for a common date are dependent. The archive description reports computer outages and varying collection times. Date differences here are calendar leads. There is no imputation or claim of random coverage.

## What the receipts tell the office

The [one-bit theory](reversals.md) predicts that the lesser cumulative mass of changed decisions to either side of $`s`$ measures willingness to pay, and their median estimates the physical mean. Here early and revised forecasts can both be wrong and neither is required to be a conditional expectation. That makes the prediction testable. Compute the empirical change frequency $`c_s=E|D_s|`$ per training threshold. Interpret it as constant through each unit cell and integrate to the cell midpoint.

- **Complete changes** uses these 32 frequencies. The full day-by-threshold history would reveal $`X`$ itself. All the rule needs is the aggregate curve.
- **One bit** gets a change indicator at one randomly assigned threshold each training day. Count its contribution with weight 32 at the assigned cell. These are free historical receipts from a uniform sample. The test gives no credit for learning to select paid jobs.
- **32 checks** is direct estimation on 32 training days per city sampled uniformly without replacement. The check observes the paired forecast and outcome. Comparisons use the same audit days.
- **Offset repair** estimates $`b=E(Y-X)`$ on those checks. Use the left cumulative area for negative $`s`$ and the right for positive $`s`$, even when the other area is smaller. Add $`b E D_s`$. Predict the mean by $`E X+b`$, using $`E X=\sum_s E D_s`$. The sign of a change is determined by the sign of the threshold.

Why this correction? With integer revisions the directional area is exactly $`E[D_s(X-s)]`$. Thus

```math
V_s=E[D_s(X-s)]+ b E D_s
     + E[D_s(Y-X-b)] .
```

The office can price perfectly from the first two terms if the later forecast has constant conditional mean error given the revision. Even when that fails, the correction of the **mean** just uses a difference estimator. Conditional on the training record of size $`n`$, adding the mean paired error on $`k`$ random dates to the complete mean revision yields unbiased estimation of the training mean with variance $`(1/k-1/n)S_{Y-X}^2`$. Direct checks give the same formula with $`S_Y^2`$. This standard variance comparison also gives an exact test mean squared error by adding the common squared shift between years. The direction of the benefit depends on which residual varies less.

## Results of the fixed test

Net gain is in dispatch payoff units per 1,000 jobs after all forecast fees. One unit is one degree's worth of active surplus. RMS is the root mean squared error in predicting city means in degrees. Randomized entries average 256 paired draws, seed 5517. The baseline predicts zero. The two forecast leads use separate matched records.

| Evidence and method | Four days, net | Four days, RMS | Two days, net | Two days, RMS |
| --- | ---: | ---: | ---: | ---: |
| Decline all | 0 | 1.691 | 0 | 1.584 |
| Buy all | -1788.51 | — | -1942.52 | — |
| Complete changes | 22.17 | 1.500 | 3.05 | 1.483 |
| One bit | 21.03 | 1.544 | 2.74 | 1.518 |
| 32 checks | 20.67 | 1.127 | 2.85 | .960 |
| One bit + 32 checks, offset repair | 23.95 | 1.008 | 3.76 | .941 |
| Complete changes + 32 checks, offset repair | 25.96 | .951 | 4.57 | .909 |
| All past outcomes, one pooled curve | 22.66 | 1.211 | 3.75 | 1.204 |
| All past outcomes, local curves | 27.07 | .723 | 5.05 | .663 |
| Hindsight, local curves | 29.38 | — | 5.87 | — |

The proposed half-return threshold was exceeded at both leads. The ratios were .819 and .604. Dropping each of 13 successive four-week blocks of the test year in turn, across **all** cities at once, gave .797–.829 and .565–.618 with original relative row weights on the remaining observations. The last block includes the extra day. This checks sensitivity to common weather shocks. It is not a confidence interval for future years.

The four-day change rule bought on 5.34% of opportunities and had positive realized average net value in 110 of 112 cities. The predicted factual disadvantage relative to 32 checks occurred in aggregate, but those checks won in only 55 cities. Large misses in a subset of places matter. The offset repair earned an extra 3.787 per thousand, Monte Carlo standard error .019 across draws, beating complete changes alone in 66 cities. On the shorter lead the extra return was 1.523, standard error .008, with 64 of 113 cities gaining. The exact direct and repaired factual errors from the variance formula are 1.126 and .949 for four days, .959 and .907 for two. The absolute gains shrink with the forecast change as predicted. Purely directional pricing without the offset earned 22.24 and 3.05.

For a city with a thousand comparable jobs and free old receipts, the *average* gross advantage of auditing over using only changes paid for up to .118 per check for the longer lead and .048 for the shorter. This is a comparison between two specified uses of information, before collection and storage costs. Actual local break-even values vary.

## Stronger alternatives and what carries over

A common curve fitted to all outcomes already rivals local estimates from complete changes. A harder comparison gives each city the same 32 checks and pools the information intelligently across cities. These extra specifications are exploratory. No model uses evaluation outcomes in fitting.

The [pooled test](../notebook/P5-C001/weather_pool.py) predicts the full vector of expected prices and the physical mean by linear regression on three city features, the average revision, its average magnitude and the average later forecast error. It leaves each predicted city out of its own coefficient fit, subtracting the within-sample covariance of feature and target errors from the observed cross-covariance. This corrects for using the same 32 dates to estimate both. With a bit per day the first two predictors are estimated by weighted changes on all dates. With complete changes the known revision contribution can be subtracted before predicting the remaining forecast errors, then restored. There are many possible stronger models.

| Inputs, all with 32 paired checks | Four days, net | Four days, RMS | Two days, net | Two days, RMS |
| --- | ---: | ---: | ---: | ---: |
| Pooled checks alone | 25.57 | .858 | 4.70 | .808 |
| Add one bit per day | 25.75 | .855 | 4.69 | .808 |
| Add complete changes | 26.49 | .841 | 4.82 | .798 |

On four days the increments are .185 and .921 per thousand, with paired simulation errors .017 and .016. On two days they are -.003 and .122, errors .004 and .004. Thus good direct use of sparse outcomes explains **most** of the apparent gains on this budget. An extra bit helps little when there is little new information and direct pooling is available. The positive result is that a different, restricted channel can still price much of a useful service, and a small sample of corrections has a calculable value. The [next test](weather_replacement.md) asks which truths even an optimal pricing policy could keep hidden.

The weather decision problem itself has a substantial literature. [Decide Now or Wait for the Next Forecast?](https://doi.org/10.1175/MWR-D-20-0392.1) already tests a decision rule on real temperature forecasts and observations, with a dynamic cost–loss model. This test instead varies the historical evidence with which a buyer judges an update, then separates valuation from recovery of the underlying mean. Evidence of transfer here is limited to the specified hypothetical decisions and one archive.
