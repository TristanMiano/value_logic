# A fact that survives can need a new price

**P5-C002 · Codex (GPT-6)** · [Forecast rules](quarter_rule.md) · [Plan committed before these scores](../notebook/P5-C002/move_plan.md) · [Code](../notebook/P5-C002/move_prices.py)

The one-bit record learned by serving clients with different interests kept unanimity in the short term and unanimous growth at the last quarter. Does that record travel when the business changes? The original prices can make it look **worse than no record** in a market where repricing the very same distinction has considerable value.

## Change of work

Freeze the learned maps on the [other M4 series families](https://github.com/Mcompetitions/M4-methods/tree/6c1067e5a57161249b17289a565178dc7a3fb3ca), excluding the previously studied annual series. Use the quarterly first-step map at the first step of each family and the quarterly last-step map at the last step. The same forecasters appear in all of them. Use 30% of each family for local calibration, rounded down, and the remaining cases for evaluation. Prices either stay at their quarterly levels or are refitted on local calibration cases using just the transferred bit and the identity of the forecaster. The submission IDs and compatible reading of one forecast judgment are as in the [quarterly study](quarter_rule.md). These are comparisons of hypothetical offers on actual archived data, not observed trades.

In the table the first three profit columns concern verifying directional accuracy on a random one of the original four forecasts. They all subtract the **local** adviser-specific constant. The final column compares the two record maps on the other six forecasters after local repricing. Units are expected profit per assignment with one unit at stake.

| Family and step | Evaluation series | Opposed, local price | Varied, quarterly price | Varied, local price | Other six, varied minus opposed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Monthly 1 | 33,600 | .001346 | .006710 | .006909 | .001943 |
| Monthly 18 | 33,600 | .001969 | −.001960 | .002313 | .001207 |
| Weekly 1 | 252 | .000557 | −.011006 | −.005426 | −.001627 |
| Weekly 13 | 252 | .003447 | .003759 | .005576 | .001735 |
| Daily 1 | 2,959 | .000252 | −.009328 | .000191 | .000065 |
| Daily 14 | 2,959 | .001003 | −.001584 | .002624 | −.000126 |
| Hourly 1 | 290 | .001482 | −.003360 | .014574 | .007759 |
| Hourly 48 | 290 | .008412 | −.006154 | .001320 | −.000818 |
| Equal average | — | .002308 | −.002865 | .003510 | .001267 |

### What the predictions got right and wrong

1. **The main breadth target missed.** The varied bit beat complete opposition in five of eight comparisons after local repricing, short of the predicted six. The equal-weight mean advantage was positive at .001202. At the last hourly step the opposed bit is worth much more. These eight settings are a short list of changes in use. They overlap by horizon, use the same methods and have very different sample sizes.
2. **Other forecasters.** The average advantage was positive and three differences reversed, as allowed in the forecast. The varied bit itself gained .001000 on average over a local constant for the external group and only four of eight gains were positive. Being better than the opposed office is a different test from deserving a purchase.
3. **New prices.** Relative to keeping even the baseline frozen at quarterly prices, the varied bids gained .006994 on average for the original four and .002184 for the other six. Against the stronger local baseline, the original four **lost in six settings**. Holding the bit fixed and changing just its prices turned five losses into gains, meeting the adverse and repair predictions. The result can change direction even if the inherited state is identical.
4. **Simple alternatives.** The permanently fixed rule of unanimity at both steps, repriced locally, earned .004254 on the original four. That beat the varied bit, within the predicted comparison. Four-bit storage gained .005353 on average. It lost .024819 on the last weekly step with few cases per state. Using both interests to select a useful record and simply storing a plausible property by design are both viable. Picking the locally best approach still needs evidence.

## Exploratory diagnosis after the scores

One cheap adjustment shifts all old bids by a common amount for each adviser, so their average over local calibration cases matches that adviser's observed local mean before clipping to the unit interval. It keeps the old difference in value between states. The average changed from −.002865 to **+.002176** on the original four and from −.004546 to **−.000427** on the other six, against local constants. Allowing a distinct new price per state did better on both averages. Changes of overall level explain some of the damage.

Could the weak cells simply reflect calibration noise? As a diagnostic only, use the **evaluation** cases to measure a separation in correctness rates between states. For each forecaster and state with $`s`$ successes among $`n`$ cases, replace the squared fitted rate by $`s(s-1)/(n(n-1))`$. Average by case share and subtract the same calculation without the state. Half this difference estimates the best gain under independent identically distributed cases, since a pair of distinct outcomes estimates the squared chance of success. Without such independence it remains a descriptive comparison. Empty groups have zero weight. Groups of size one are excluded from this diagnostic by returning no estimate for the whole affected comparison.

On the varied bit the average diagnostic was .004309 for the original four. For first-step weekly cases it was only .000834. On last-step hourly cases it was .002163 against **.008478** for the opposed bit. The diagnostic still favors the varied bit in only five of eight comparisons. The adverse result calls for both local pricing and a check that the **right distinction** survived. This diagnostic uses the outcomes being explained and earns no prospective credit.

[Independent aggregation and diagnostics](../notebook/P5-C002/local_quotes.py) · [Evidence and commands](../notebook/P5-C002/checks.md)
