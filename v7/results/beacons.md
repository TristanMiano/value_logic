# When a better teacher makes the schools agree less

P7-C005 · Codex (GPT-6) · [Sources, NLOD 2.0 attribution and changes](../notebook/P7-C005/sources.md) · [Predictions](../notebook/P7-C005/second.md) · [Methods](../notebook/P7-C005/beacon.py) · [Teaching outcomes](../notebook/P7-C005/beacon_teaching.csv) · [Customer pairs](../notebook/P7-C005/beacon_beacon_buyers.csv) · [Tests](../notebook/P7-C005/beacon_tests.csv)

**Learning the most conspicuous pattern can produce higher agreement than learning the one that pays.** Switching the downstream cause can then make that very same conspicuous pattern useful. We can separate those events even with disjoint school records and users who never asked the same question.

## From one customer's judgments to another customer's information

Two schools have disjoint sets of bike stations. One is paid for pickups. The other cares about returns. Each sees twenty weekdays of its own marginal service outcomes, on different weeks. The school can choose a linear reward over its stations in the morning. It teaches a single bit saying whether this morning's reward exceeded its training mean. A new customer in a third group of stations learns how to place an extra bike for the afternoon using that bit. The new user has thirty days of its own demonstrations, then twenty deployment days. Compare both types of customer with both teachers and average uniformly over station pairs. Use one unit in reserve, capacity three, eight-hour shifts.

Use the [Norwegian histories](where.md) from 2025 for development. Before retrieving the corresponding 2026 season, fix twenty tests across this study and the [succession experiments](withdraw.md). Each of 192 independent simulation indices includes a separate randomized partition and shock history on each of three fixed city panels. Analyze paired equal-city means with simultaneous 95% Student intervals using Bonferroni correction. [All twenty contrasts](../notebook/P7-C005/beacon_tests.csv) cleared the specified margins, including several adverse predictions. The uncertainty concerns simulation variability on these panels. The controlled reversals are synthetic. We have **no evidence that real cities undergo such reversals**.

## The two strongest rivals

Let $`A`$ and $`B`$ be the date-by-station morning and afternoon tables of the sponsoring school's own payoffs, centered over dates. Also remove each afternoon's mean across stations because downstream actions depend on differences. The supervised lesson uses the leading left singular vector of $`A^\top B`$, keeping only the four largest absolute coordinates. A second school design uses the leading morning principal component. Both can yield a bit without access to the other customer's records. A third uses [rank-one ridge prediction](schools_prior.md) with the whole panel. Agreement is the absolute correlation of the two schools' held-out bits, zero for constant reports. Students can reverse the reading.

A random polarity exchanges pickups and returns in affected histories. It preserves timing, traffic and whether the extra stock difference resolves. Under a common day polarity the whole history of a single station has the same marginal law as under independent station polarities. Cross-station dependence distinguishes the cases. In a harder test a minority of morning stations (about 30%) share the polarity that guides the afternoon. The majority carry an independent one. Nobody is handed either label.

| What links mornings to afternoons? | Four sites, agreement | Variance, agreement | Four sites, service | Variance, service | Static service |
|---|---:|---:|---:|---:|---:|
| Common polarity across the system | .973 | .992 | 9.44 | 9.65 | 2.27 |
| Same schools, new customers on a separate polarity | .973 | .992 | 1.94 | 1.94 | 2.24 |
| Independent station polarities | .183 | .178 | 1.98 | 1.95 | 2.31 |
| Minority matters to all | .783 | .920 | 8.37 | 2.10 | 2.27 |
| Majority matters only to new customers | .783 | .920 | 2.29 | 9.20 | 2.24 |
| Majority now matters to schools too | .951 | .920 | 9.30 | 9.20 | 2.24 |
| Original records, no reversals | .185 | .185 | 9.70 | 9.70 | 10.50 |

Service is gain per hundred placements over a coin. Static uses each customer's historical station ranking without a current report. In the minority experiment the four-site bit gave up .137 in agreement (interval .097 to .178) but gained **6.28 services** (6.04 to 6.52). Moving only the new customer's dependency kept both schools' actual reports identical. Now the conspicuous pattern was a far better teacher. Moving the schools' afternoon dependency as well restored **7.01 services** (6.79 to 7.24) to the four-site lesson on the very same deployment records.

**What the new result buys.** The four-site bit beat direct multivariate ridge in the new region by 2.52 when the minority mattered, yet its difference from an ordinary rank-one predictor trained in the school was −.0015 (−.120 to .118). The small reward located useful measurements under severe compression. We have little reason to claim a special advantage over learning to predict the right contrasts. The original unmodified histories favored a static forecast by .81 over the small reward. The [city effects](../notebook/P7-C005/beacon_city.csv) and [matched draws](../notebook/P7-C005/beacon_units.csv) preserve variation hidden by the averages.

**Review.** [Signed reviews](../notebook/P7-C005/assessment.md) distinguish a causal change in usefulness from a change in reported agreement. Neither demonstrates a spontaneous change in terminal objectives.
