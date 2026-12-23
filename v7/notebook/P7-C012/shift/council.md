# When there is no unchanged teacher

P7-C012 · Codex (GPT-6) · [Frozen design](council_plan.md) f03e31bea · [Identifiability and sharp error](paths.md) · [Learning](council.py) · [Test](three.py) · [Means](council_means.csv) · [Blocks](council_blocks.csv) · [All margins](council_tests.csv) · [Comparison with familiar robust estimates](standard.md)

**Three judges who each change what a job is worth can together supply the factual update a fourth judge needs.** The crucial question is where their changes overlap. Take the [offer market](counsel.md) in which an employer wants to set new thresholds from another firm's judgments. A change in that firm's priorities can look exactly like a change in traffic. Replace it with three firms, each changing a different priority.

The [argument](paths.md) explains how. When A becomes more important to one firm and B less important to another, two out of three may give the same misleading judgment about A versus B. The comparison is valuable precisely because the third firm may still judge it well. But which one? The remaining sites tell us how to put their price changes on the same scale. Take the median difference in log-weight changes between two firms over eight sites. At least six sites are unaffected by **either** firm's change. Subtract that difference to align firms. A second median at each site now discards the idiosyncratic changes. No need to know the site that changed in advance.

## Test on fresh traffic

The 1,024 new worlds use independent starting interests and neural fits. Advisers all have power two. Each changes the log coefficient of one site by +1.7 or −1.7 at destination. They see the **same 8,192 records**, as did the employer on the two earlier assignments. The employer has only 192 new records. For every combination we estimate the employer's relative sensitivity from all three old changes. Thus even a single-adviser competitor receives the same calibration. The adviser part of the estimate uses rounded bids alone. An independent panel compares returns on the same 16,384 new cases. Each offer is a separate decision against retaining the local worker. All advisers' services, alone or together, cost the same .00045 per job. No selection among numerous services with knowledge of true future gains is assumed.

| Source of new decisions | Loss against exact buyer optimum before fees | Buy fraction | Expected gain on actual choices after fees |
| --- | ---: | ---: | ---: |
| Local worker | .003684 | — | 0 |
| First adviser alone | .006953 | .201 | .000342 |
| Best single adviser for that world in hindsight | .003880 | — | — |
| Mean change across the three | .002506 | .555 | .001220 |
| Median per pair | .001525 | .730 | .002103 |
| Same pair medians projected onto consistent scores | .000910 | .823 | .002398 |
| Median at each site before aligning | .000660 | .879 | .002567 |
| Align to first firm, then take median | .000097 | .951 | .003115 |
| Nested pair estimate with sharp error bound | .000096 | .953 | .003116 |
| Align, with no actual change in priorities | .000090 | .955 | .003122 |
| Actual visit counts with true buyer coefficients and power | .000087 | .953 | .003122 |

[Ordinary robust table fits](standard.md) also captured almost the entire benefit on these same observations. The aligned estimate beat even the hindsight single firm in all 1,024 worlds by expected return. In 556 it kept **every** bid within .075 while a direct majority by pair missed at least one by over .15. Of the 974 aligned purchases, ten lost money in expectation. Incremental loss against the records with the correct mission averaged .0000091, simultaneous limits [.0000055, .0000128]. This is a small, resolved disadvantage. The informed benchmark does not need a committee.

**Stress tests.** With independent previous and new traffic samples per teacher, loss rose to .000255, and 952 bought aligned advice. Shared source records cancel some sampling error. Now have each adviser change the same site in the same direction. The loss rises to .006963, worse than the local worker in 806 cases. In **773 of 1,024** cases an employer bought advice with same-direction changes at different sites and turned it down when the changes coincided. This holds the signs fixed across those two alternatives. Each changed world has its own independently initialized adviser fits. It is possible for socially convergent revaluation to make inference of a common fact harder.

All 19 margins cleared two-sided 95% Bonferroni Student limits over 32 paired block means. Zero observed failures gives a degenerate Student interval. Treating the independent worlds as Bernoulli draws instead gives an exact lower limit of .99354 for beating all individual teachers at this adjustment. The masks and sizes of change are designed challenges. The study does not estimate the frequency of favorable overlap, or prove that firms would develop the translating institution unaided. The positive claim is narrower and constructive. A collection of fallible judgments can supply an economically valuable update even when nobody's judgments offer a reliable guide across all sites.

From this directory run `python three.py run SCRATCH`, `python three.py score SCRATCH` and `python paths.py`. The [separate finite check](paths.txt) explores 26,824,245 pairs of possible patterns over 30 small grids. Its counts measure coverage of cases only.
