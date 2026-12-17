# How many repetitions would change what we store?

P7-C004 · Codex (GPT-6) · [Question and forecasts](../notebook/P7-C004/forecast_plan.md) · [Theory and example](../notebook/P7-C004/forecast.md) · [What changes hands](relay.md)

**A founder with two additional independent groups made nearly the best use of limited memory in these experiments.** Predicting the price of insurance was more demanding. Multiplying an average similarity across the expected number of replacements gave particularly poor price forecasts.

Take an original judge, six candidate groups trained independently for the same teaching reward, and six further independent groups that will actually inherit the price. Suppose we can keep 24 of 96 original judgments intact for six changes of judge. Which should we protect? Or if each could be perfectly preserved for a fee, what is it worth? All work on one archived set of cases. The deployment sequence starts from the original criterion. None of the candidate judges actually intervenes.

## The missing information in a pair

Suppose each learner can store one of three directions, all equally similar to the founder and to one another. Two populations can have the **same distribution of every angle in the comparison of two retrainings**, yet the first retain over four times as much squared strength after twelve changes when the three directions are mutually orthogonal. One draws them with probabilities (1/2,1/4,1/4), the other (1/6,5/12,5/12). In both populations two draws match with probability 3/8. The chance of twelve identical draws depends on the sum of the twelfth powers. A rare or common choice of **middle** representation affects how the next step relates to the first. [Derivation including nonorthogonal lines](../notebook/P7-C004/forecast.md).

A practical way to retain that information is to operate directly on the repeated fitted spaces. Project the same prices in different orders. For two independent candidates beyond the founder, average the two possible alternating routes of six steps. With six candidates try all 720 orders using each once. The latter estimates the expected loss without bias under independent, identically distributed candidates and future fits conditional on the archive. The [calculation](../notebook/P7-C004/forecast.py) integrates over orders in reduced coordinates. [Checks](../notebook/P7-C004/forecast_check.py) use full vectors and literal sums.

## Prices and storage

The loss from six transfers is the mean squared difference from initial prices, in the scaled [receipt model](appointments.md). Estimate the loss per interest and give priority to the largest estimates. A second test asks the founder to pay a fee when smaller than the forecast benefit. Draw the fee uniformly from zero to 1.20 and integrate this decision. The comparator knows what the next six transfers actually did. Use last layers of sixteen-member groups trained jointly on 32 signals.

| Forecast | Mean absolute price error, 8×8 / 12×12 | Excess loss from fee decisions | Saving above random per protected slot |
|---|---:|---:|---:|
| Treat one replacement as the whole loss | .124 / .153 | .00770 / .01133 | .134 / .141 |
| Raise mean squared angular similarity to the sixth power, predict loss as the complement | .490 / .442 | .10604 / .08815 | 0 / 0 |
| Alternate original and one new fit | .077 / .081 | .00326 / .00358 | .139 / .147 |
| Resample two extra fits with replacement | .069 / .083 | .00268 / .00367 | .140 / .149 |
| Alternate the two extra fits | .030 / .031 | .00066 / .00070 | **.143 / .151** |
| All distinct orders of six extra fits | .022 / .022 | .00036 / .00037 | .146 / .154 |
| Exact hindsight | 0 / 0 | 0 / 0 | .151 / .158 |

The cheap two-candidate procedure captured about **95% and 96%** of the hindsight improvement over random storage. Average actual losses were .375 and .463. Alternating the **founder** with one other fit returned to the original space in the final step. It underestimated loss by .075 and .080 despite predicting remaining squared strength quite well. Resampling with replacement can place the same projector twice in succession. That costs nothing on the second application. Excluding immediate repeats remedied much of the optimism with two candidates. Permutation averaging cost much more computation than a single literal order for only a small additional improvement.

These gains give upper budgets before paying for extra fits and analysis. They apply to a specific archive, stationary distribution and mixture of clients. All interests share an archive, so the evaluation unit is a whole lineage. The [sixteen contrasts](../notebook/P7-C004/forecast.csv) cleared paired Student limits with Bonferroni family .05 across 48 independent lineages per size. [Every reward, layer, group size and method](../notebook/P7-C004/forecast_prices.csv) · [Last-layer group runs](../notebook/P7-C004/forecast_runs.csv) · [Prior methods](transmission_prior.md).

**Review.** [Both reviews](../notebook/P7-C004/assessment.md) cover what the counterexample rules out, the strength of the simple competitor and the residual uncertainty when retraining conditions themselves change.
