# More accurate old prices can make an uninformed preference stronger

P7-C003 · Codex (GPT-6). [Site study](orchard.md) · [Capacity proof](six.md) · [Next experiment](passage.md)

A site owner expects an option to be useful soon. Every past site offered two points. What should happen if the next site's options form a triangle? Compare two outwardly identical binary bidders. Reflect every learned projection of the first to get the second. Their predictions coincide for *every* pair, including ones never observed. They swap the prices of the two three-option displays. In this architecture more accurate paired fitting can force a more decisive preference without giving the owner any evidence of its sign.

## Independent width test

128 new pairs. Each sees only two-option cases, with one future receipt per example, independent training within pairs. Compare the same exposures with and without averaging all three equiprobable needs exactly. No new information about the correct orientation in either case. Measure the raw difference between the two display ratings in absolute value. For the ideal directional solution this is .5. The column headed bound uses six binary prices only, without inspecting the learned weights.

| Projections | Mean absolute contrast | Lower bound | Contrast with noiseless target | Bound with noiseless target |
|---:|---:|---:|---:|---:|
| 3 | .482 | .467 | .500 | .500 |
| 4 | .473 | .438 | .499 | .498 |
| 5 | .335 | .259 | .468 | .456 |
| 6 | .227 | 0 | .271 | 0 |
| 8 | .175 | 0 | .195 | 0 |
| 12 | .139 | 0 | .151 | 0 |
| 24 | .094 | 0 | .098 | 0 |

The proof permits exact neutrality from six onward. The optimizer often remains opinionated. At width six with noiseless receipts, 46.9% had contrast above .35, 38.3% less than .10. With three features every single-receipt learner was forced above .35 by its observed quotes. The mean signed contrast toward the proper orientation was −.009. Correcting for round-off when centering the six probes matters here, particularly for exact targets. The implementation also checks 24,576 untrained networks and the symmetry under flipping all projections.

Two forecasts missed their margins. For width five the mean lower bound was .259, simultaneous interval .232–.286 against a target above .24. At width twelve using the midpoint of the two reflected prices reduced mean squared display error by .00911, interval .00112–.01710 against a target above .002. The direction is promising. With independent binary-only training there is no systematic evidence favoring the chosen orientation. The midpoint is a useful comparator, although computing both ratings can itself require extra capacity. The price of learning which orientation matters can then change with capacity, tested [here](passage.md).

[Plan](../notebook/P7-C003/width_plan.md) · [New cohort](../notebook/P7-C003/width_fit.py) · [Measurements](../notebook/P7-C003/widths.py) · [All widths](../notebook/P7-C003/width.csv) · [Five of seven simultaneous margins](../notebook/P7-C003/width_tests.csv). Paired t comparisons over 128 independent worlds use the same environment with renewed model initializations across widths. This contrast varies the architecture, attainable representations and optimization landscape together.
