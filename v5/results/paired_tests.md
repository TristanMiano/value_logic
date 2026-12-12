# When the judgments disagree, which one is worth acting on?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C5, C7. [Four decisions](paired_prices.md) · [Outcome check](settlements.md) · [Program](../notebook/P5-C001/paired_prices.py)

A sponsor can learn **very precisely that experts favor making a distinction**, yet be wrong to pay for that distinction. The item and forecast comparisons below give examples in both directions. They also put a size on what can be saved by choosing the sequence of judgments to request.

These are **exploratory reuses** of two archives already scored earlier in this round. The tests evaluate an observation design on fixed policies and empirical distributions. The choices, menu and payments are constructed throughout. All price averages and variances are calculated by integration. Nobody offered or paid these fees.

## Repeated observations without fees or outcomes in the record

Use the [scored items](items.md) from [psychTools](https://search.r-project.org/CRAN/refmans/psychTools/html/ability.html). Compare a price given the particular subdivision of the 16 items with one price for the whole set per role. Both offices use the previous 832 training records. Score on the same 416 other respondents as before. Each job is a random pair of different items. Either role gives the same comparison by reflection. A price group is chosen to maximize training earnings. Direct grouping maximizes within-group association. At full linkage the latter recovers all four documented families. A third method prices every item pair separately.

For [weather](weather.md) use the [ASA archive](https://community.amstat.org/stat-computing/data-expo/data-expo-2018), four-day to one-day revisions unless stated. Compare prices specific to each city with a common price at the same threshold. Use the previous date split and site weights. Train either directly on the benefits or on the direction and frequency of revisions alone. The maximum fee is four units. In both studies **reprice** means recompute both offices' optimal prices for their own information, using the evaluation distribution. This is a check on what is possible with perfect knowledge of that distribution.

Report per thousand future opportunities. With prices $`a,b`$ in actual units, support $`[0,F]`$ and expected gross benefit $`v`$, the four decisions estimate $`G_0=E[(a-b)^2]/(2F)`$. Actual improvement from the fine policy over the coarse one is $`A=E[(a-b)(v-(a+b)/2)]/F`$. The last three columns are **standard errors for estimating the first quantity** with one million fresh simulated blocks from the fixed empirical distribution, under zero, one or two matched pairs. They exclude uncertainty about the population, the training file and the resulting policies.

| Fine judgment | From choices | Actual gain | SE, zero | SE, one | SE, two |
| --- | ---: | ---: | ---: | ---: | ---: |
| Items, price groups, reprice | .320 | .320 | .2403 | .0456 | .0126 |
| Items, price groups, trained | .389 | .217 | .2398 | .0525 | .0139 |
| Items, direct groups, trained | .326 | .283 | .2398 | .0493 | .0128 |
| Items, each pair, trained | .695 | .231 | .2398 | .0606 | .0186 |
| Items, price groups, two links, trained | 1.263 | −.939 | .2399 | .0677 | .0251 |
| Weather, four days, reprice | 6.194 | 6.710 | .3096 | .1678 | .1111 |
| Weather, four days, trained directly | 6.318 | 4.410 | .3067 | .1637 | .1122 |
| Weather, four days, from revisions | 1.734 | 2.024 | .3037 | .1162 | .0589 |
| Weather, two days, trained directly | 2.098 | 1.292 | .1530 | .0889 | .0647 |

Here $`M=|a-b|/F`$, $`S=(a+b)/F-2ab/F^2`$ are the conditional probabilities of disagreement under matched and separate fees. The conditional second moment with $`j`$ matches is $`F^2 M^j S^{2-j}/4`$. The [derivation](paired_prices.md) uses decision differences with sign. The program also enumerates the 16 patterns in [the hard family](paired_bound.md) at eight scales by rational arithmetic, including matched design flags kept and lost. At $`\sqrt g=1/1024`$, half the pairs coordinated independently, the chi-square divergence for the chosen alternatives is .06323 times $`g`$ with flags and 7.5359 times $`g^2`$ without.

### Which errors change what the sponsor does?

- **Learning a vocabulary.** The item judgments alone would favor pricing each pair separately. Direct grouping was actually the most profitable of the three on this evaluation. At a charge of .25 per thousand, the trained price groups would pass the decision-only test and lose money after the charge. The direct groups would pay for themselves.
- **Linkage.** The illustrative two-link row masks all but paired training items, applying the length-two draw immediately after full linkage with the earlier generator. It prompted a check across **all twelve** masks per length in the original sequence. At eight linked items, mean indicated and actual gains were .444 and .095. Ten actual gains were positive. At two, all twelve indicated gains were positive (.904 to 1.481), and **all twelve actual gains were negative** (−1.227 to −.550), means 1.214 and −.834. Poorly learned prices made distinctions look *more* valuable as their actual use deteriorated. The masks reuse the same respondents. They are not independent replications on new people.
- **Expertise and fee coverage.** When both item offices are repriced using test frequencies, the identity holds exactly. Even under repricing 12.8% of the city and threshold cells at four days have gross benefits outside the fee range. The positive correction in [the settlement identity](settlements.md) explains why the choice estimate then falls short. With actual training the direction can change again. The city-specific rule trained directly still earns more than the revision-based one. A larger estimate from differences can arise from useful knowledge, a price boundary or mistakes. Measuring actual settlement distinguishes these explanations.

## What it costs to check whether the distinction helps

Use [Theorem 51](settlements.md) on the **trained** price groups with full linkage and on four-day city-specific direct prices. With normalized fees, the item settlement uses known quality .5 minus the actual old judgment's signed product with the new grade. The previous difference vanishes on a tie. A tied target is broken by an independent fair sign. Its product has second moment equal to the probability of a nontie on the old item. For weather the improvement is observed in the archive by scoring both plans, divided by four for normalization. Both exercises require that a settlement can be obtained when called for. Actual purchases need not always provide this access.

For each grid length integrate $`W`$ and $`W^2`$ exactly. The random distance to the first grid point in an interval of width $`w`$ in normalized units is uniform over one cell, treating the grid as periodic. The number of included prices is either $`\lfloor Lw\rfloor`$ or one more. Within each region of constant count their mean is affine in the offset, so two conditional moments of the improvement suffice. The program checks that every design estimates the actual gain and compares with reading both bids directly and observing one outcome per job. A direct observer can also emulate the more selective procedures.

The table gives required jobs for an illustrative **standard error** of .05 per thousand on items and .5 on weather, rounding up. The settlement columns give expected independent outcomes requested at this volume, rounded to the nearest whole number. All sizes assume repeated independent draws from the specified empirical laws. They are planning calculations with known variances, without a sequential or high-confidence certificate.

| Prices in grid | Answers per office by search | Item jobs | Item settlements | Weather jobs | Weather settlements |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 3,884,027 | 89,437 | 701,222 | 17,943 |
| 4 | 3 | 970,993 | 89,436 | 199,976 | 19,840 |
| 15 | 4 | 258,918 | 89,431 | 131,164 | 34,179 |
| 255 | 8 | 131,592 | 131,592 | 124,955 | 79,235 |
| Direct bids | Numerical | 131,137 | 131,137 | 124,933 | 124,933 |

**Why nearly equal settlement counts?** For item prices the largest interval is .06621, below $`1/15`$. No interval then contains more than one grid point with positive probability. The same integration that gives an unbiased $`W`$ gives $`E W_L^2=E W_1^2/L`$ while the chance of checking grows by exactly $`L`$. Subtracting the common squared mean gives the small further variance saving. Four questions per office reduce the required job count by a factor of about fifteen. The largest weather interval occupies .5261 of its price range. Multiple crossings in the grid become common earlier. The 15-price design reduces required jobs about 5.35-fold while almost doubling the number of outcomes. Whether to commission more judgments depends on **which** resource is expensive.

**Limits.** Repeated draws from archives measure performance under particular reference laws. They create no independent new cities or respondents. A real sponsor could pool nearby tasks, seek score reports directly, exploit time dependence or change the fee menu. Some outcomes cannot be scored on both courses, and strategic or inconsistent judgments can violate the threshold model. The results support testing comparisons and their consequences on the same operating distribution before relying on a sponsor's interpretation of a price ledger.
