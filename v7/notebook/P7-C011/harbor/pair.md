# Which offers should we make to learn what a change of judgment means?

P7-C011 · Codex (GPT-6) · [Harbor](renewal.md) · [Earlier test](challenge.md) · [Control prices](switch.md) · [Implementation](pair.py)

## Prospective comparison

This test asks what the price of deciding can add when the observer already knows how two successor judges act in every class, but cannot see the class of each ship in a fresh batch. It also asks whether directing questions to the most informative costs improves that comparison. The inference target is the chance of being a client in an equal mixture, measured by excess expected Brier loss. Lower is better.

Use the two threshold schedules chosen by one harbor for zero and one private encounters. They are measured in the same currency, including correspondence of the classes, with no rounding. Each appointment is complete before these additional offers. Both judges see the same test case and cost. Their decisions and control bids are assessed on copies. There is no strategic consequence, renewal or feedback into the original judgment. The tester knows all thresholds and can set the probe cost distribution, common to all classes. It cannot alter either judge's values in response. Roles are known for the two separate batches, classes withheld. The comparison with linked labels deliberately relaxes this restriction.

**Design fixed after development.** Keys 11001–11512 from the earlier study were used for development. Use [the same learner](lessons.py) and evaluator code for 512 new keys 151101–151612, with `long` ten scales, `one` one scale, `split` 128 new training frequency samples per role per pressure and `blur` low class contrast as in [the earlier study](challenge.md). Include every key. Keep the originally supervised model training keys 200–519. Take k cases from each role, with k of 64, 256 or 1,024. Within each world and k use identical class counts for all price designs and alternatives. Use aggregate discrepancies in service and the sum of the two control bids to fit the best affine probability estimate from the threshold difference, estimating spread and covariance by sample moments. Revert to .5 if estimated spread is at most $`10^{-14}`$. Clip to [0,1] for scoring. A separate calculation uses exact expectations.

**Alternatives.** Compare uniform costs, uniform costs restricted to the union of all disagreement intervals, and the common law giving the largest possible shared multiplier of every interval's probability. That last law is the default. Compare the bid with an additional independent cost on the same ships, the bound from sign counts and maximum size, and an estimate of the typical size assuming equal class frequencies. Compare half-count smoothed frequencies from linked labels, the regression using those labeled cases and measured threshold differences directly, and the three-profile supervised tree trained on independent harbors with privileged posterior labels. These use different kinds of evidence.

**Twelve forecasts.** Use the [frozen contrasts](pair.py) in `ablation`. Each difference is paired by world. Report approximate 95% familywise two-sided t intervals by Bonferroni. Clear only if the entire interval exceeds the threshold. Unless specified, forecasts refer to `long`, k=256 and the default bid procedure.

| Test | Expected excess Brier loss reduction | Minimum |
|---|---|---:|
| focus | From uniform probes to the default price design | .006 |
| overlap | From the union of intervals to the default design | .0001 |
| repeat | From repeated decisions to bids | .0006 |
| size | From the equal-frequency size estimate to bids | .00005 |
| binary | From the conservative bound to bids | .00005 |
| counts | From smoothed class counts to bids | .001 |
| linked | From bids to the regression with linked labels | .001 |
| learned | From bids to the supervised tree | .001 |
| reverse | From bids to smoothed class counts under `split` | .002 |
| small | From bids to the conservative bound under `split` at k=64 | .0005 |
| weak | From bids to the .5 prior under `blur` | .001 |
| offset | From the archive-based switch test to the two successors under `one`, using exact expectations of both tests | .012 |

All other contrasts and theoretical extrapolations are descriptive. A lower variance of a measured quantity need not improve a nonlinear prediction from limited observations. This design explicitly tests both possibilities.
