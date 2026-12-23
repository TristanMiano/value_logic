# Would familiar table fitting do as well?

P7-C012 · Codex (GPT-6) · Exploratory comparison after the [three-adviser test](council.md) · [Code](standard.py) · [Block means](standard.csv)

**Almost exactly, in the main test.** We replayed all 1,024 previous draws. Every previously saved field matched bit for bit. Insert three familiar alternatives at the point where site changes and office offsets are separated. Give all the same bids, sensitivity calibration and traffic. Measure expected loss per unit-prize job against the employer's true optimum, before fees.

| Fit | Shared records, distinct changes | Independent records, distinct changes | Shared records, common change |
| --- | ---: | ---: | ---: |
| Align offices and then sites | .0000966 | .0002550 | .0069630 |
| Nested medians with sharp worst-case limit | .0000962 | .0002513 | .0069630 |
| Repeated median polish | .0000976 | .0002816 | .0069621 |
| Least absolute deviations | .0000960 | .0002526 | .0069626 |
| Least squares after best admissible deletions | .0000942 | .0001872 | .0069667 |

**The correction to the interpretation.** These data are strong evidence for the usefulness of aligning the judgments with a stable model of how interests change. They give little reason to prefer one robust estimator over another in the common-history experiment. Under independent sampling, searching over the possible changes helped more. All methods made similar mistakes when the same site changed in importance in the same direction for every firm. These are reused histories. We did not test which software service buyers would choose.

For median polish, successively remove row and column medians and accumulate column changes for up to 40 passes. Grand constants have no effect on bids. For trimmed least squares, try all 336 possible assignments of three distinct changed sites, one per row. Fit the remaining cells jointly to row and column effects. Choose least residual sum of squares. This uses knowledge about which changes are possible, without receiving the actual mask. For absolute deviations, remove the two free row offsets and fit each column median. The minimum absolute cost on three entries equals the range, half the sum of the three absolute pair differences. As a function of the two unknown offsets this gives a convex piecewise linear sum with break lines where two adjusted entries coincide. A minimum occurs at a vertex. Indeed the sum grows without bound at infinity and is affine in every cell of the arrangement. Enumerate intersections of two different directions and average minimizing offsets, then fit the columns again. This solves the absolute objective globally up to floating point precision.

## Why still keep the sharp result?

Here is a small exact table where the [site estimator](paths.md) recovers every true difference while global least absolute deviations necessarily changes a site difference. Start with seven advisers, thirteen sites and all changes zero. Each adviser may revise three coefficients, each site may be revised by three advisers. The sharp result applies since $7>6$ and $13>12$. Divide the advisers into groups of two and five and the sites into groups of five and eight.

1. Let each of the first two advisers report −1 on the first three sites of the second group. Leave all other entries on those rows zero.
2. Among the remaining five advisers, give each +1 on three consecutive sites of the first group, cycling the starting index over all five. All else remains zero.

No budget is exceeded. Fitting the true site differences leaves at least 21 total absolute error since every row has median zero. Instead fit +1 at the first five sites and −1 as the offset of the first two advisers, zero elsewhere. This changes 41 fitted cells relative to zero and hits all 21 deviations exactly, leaving error 20. So every absolute optimum distorts the target. The alignment method is exact despite the advantage of absolute fitting in a few of the average comparisons. This separates a worst-case guarantee from evidence of typical superiority.

After generating the council scratch files, run `python standard.py run SCRATCH` and `python standard.py score SCRATCH`. The script checks the seven-adviser example and reuses the same underlying neural code and records.
