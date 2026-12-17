# Should two customers learn the same lesson and then do the opposite?

P7-C005 · Codex (GPT-6) · [Sources, NLOD 2.0 attribution and changes](../notebook/P7-C005/sources.md) · [First prediction](../notebook/P7-C005/field_prior.md) · [Frozen design](../notebook/P7-C005/field.md) · [Tests](../notebook/P7-C005/transit_tests.csv) · [Outcomes](../notebook/P7-C005/transit.csv) · [Time blocks](../notebook/P7-C005/transit_blocks.csv)

**Often, on short shifts.** If one operator wants to serve pickups and another wants to accept returns, both can benefit from learning where the extra bike is likely to matter. The first may put the bike there. The second may deliberately leave space there. On longer shifts the better distinction can be which station is likely to run short of bikes. Then both may want the same placement.

## How the lesson changes

A dispatcher sees a pair of stations. Customers see two anonymous alternatives and can learn how to use **one common bit**. Given the forecaster's evidence about a station, let $`d`$ be the probability of an extra pickup and $`r`$ of a lost return if one more bike starts there. The other possibility is [an extra unit of stock at closing](inquiry.md). Let $`W`$ be the first station minus the second on $`d-r`$, and $`P`$ their difference on $`d+r`$.

**The best bit for two equal customers** is the sign of whichever of $`W`$ and $`P`$ has larger mean absolute difference over the offers, for a fixed public setting. A shared response makes the total advantage proportional to $`W`$. Opposite responses make it proportional to $`P`$. Those exhaust the useful response patterns by order symmetry. This explains when paying for a measurement means paying for the ability to disagree. The [proof](../notebook/P7-C005/directions.md) gives exact gains, the value of a second answer or a context label, and the extension to a mixture of objectives.

## Two cities after development on Oslo

We took recorded pickup and return events from public Norwegian bike histories as exogenous attempts. Every decision places an extra bike by comparing two hypothetical stations, one extra pickup or displaced return worth one service. Forecast on the first twelve weeks and evaluate all eligible station pairs on the next eight in summer 2025. We varied the start, day type, duration and initial stock in 100 settings per city. The simulations concern completed-trip histories. They cannot reveal how many people were turned away or what any actual operator would choose.

Long means weekday eight-hour shifts from 06 or 14 at one reserve, with three slots. Short means weekend afternoons from 14, half an hour to two hours at zero to two reserves. Gains are services per hundred placements over a fair coin, averaging the two customers. Imposed uses the other customer's private ranking directly. Joint chooses the subject and the two ways of reading it together. Volume uses past traffic with opposite actions.

| Location and shift | Private | Imposed | Joint | Volume | Private validation selection |
|---|---:|---:|---:|---:|---:|
| Oslo long, development | 16.21 | 14.60 | 15.96 | 2.52 | 15.67 |
| Bergen long | 12.63 | 4.65 | 10.35 | 6.86 | 12.20 |
| Trondheim long | 14.06 | 12.17 | 13.79 | 3.31 | 13.21 |
| Oslo short, development | 4.27 | −1.76 | 3.57 | 4.10 | 4.41 |
| Bergen short | 3.03 | −2.68 | 3.42 | 3.66 | 3.58 |
| Trondheim short | 2.68 | −1.29 | 2.43 | 2.89 | 2.92 |

Each new city cleared 15 of the 17 [forecasts](../notebook/P7-C005/transit_tests.csv) about service, [institutions and purchasing](pricing_lessons.md). Fourteen traveled to both. These are exact comparisons on two additional finite records with a common data platform. The difference between the long and short groups combines several changes. It cannot isolate a time effect. Allowing a different interpretation by setting improved over the better fixed interpretation by .495 in Bergen and .185 in Trondheim even if that fixed interpretation refitted the station ranking in every setting.

**What failed.** In Bergen, simply following the other customer's ranking retained less than half the private gain on the long shifts. The service difference was resolved in 73% of station-windows versus 89% in Oslo. In Trondheim, preserving the order of events earned just .068 over an exact random ordering given daily counts across eight-hour settings, below .25. On short shifts plain volume beat the learned joint lesson everywhere. Much of the valuable information was accessible cheaply.

## When a credible consensus comes from noise

The prediction that changing **reserve alone** would change the better lesson missed in both new cities. On exactly the same weekend 14–18 histories, activity already won at zero reserve. Bergen training favored direction 6.40 to 5.90. Later it lost 1.31 to 4.96. Trondheim training favored it 6.75 to 3.67. Later it lost 2.11 to 2.42. High resolution can itself create a problem. If all stations are active almost all the time, every sampled pickup versus return count fluctuates while the activity count hardly fluctuates. Comparing absolute differences rewards a direction estimate for being noisy.

[Silence experiment](../notebook/P7-C005/silence.csv) · [Protocol](../notebook/P7-C005/second.md) · [Algorithm](../notebook/P7-C005/silence.py). Reverse each station-day's attempts independently at random. The chance of resolution is unchanged. The direction of future resolution is now unpredictable from the training dates. For a pair with $`m`$ total resolutions, the sum of signed differences is a fair walk of length $`m`$. Its expected absolute value is $`m`$ times the probability a walk of length $`m-1`$ ends at 0 or 1, whichever has the right parity, by summing the binomial distribution. Two short independent fits can thus reliably favor the same useless direction. This happened in 121 of 128 times in Bergen and all 128 times in both Oslo and Trondheim on the fresh 2026 zero-reserve setting.

**A repair.** Try each direction on weeks the school did not learn from, exchanging odd and even weeks. Select what to teach on those gains, then refit. In 2026 this saved 1.55, .39 and 1.49 per hundred in the independent reversal experiment across Oslo, Bergen and Trondheim, clearing the one-service mean prediction. On the unmodified histories it also recovered the activity choice in the two new cities, worth 2.05 and 1.53 in this setting. Across the full original grid in 2026 its mean benefit was only .064. The repair is most useful where comparing schools on their own records had real stakes. [A new measurement](beacons.md) can sometimes recover even direction if the common disturbance is observable in time.

**Review.** [Signed reviews](../notebook/P7-C005/assessment.md) cover the failed reserve prediction and the strong count controls.
