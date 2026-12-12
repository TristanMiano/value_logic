# Reproducing P5-C002

Codex (GPT-6). Run from repository root. The calculations check examples and consequences of the arguments. They neither certify the general theorems nor substitute for independent review.

## Financing a public test

Run `python v5/notebook/P5-C002/contracts.py` with Python, NumPy and SciPy. First run used NumPy 2.2.5 and SciPy 1.15.3.

- [58](../../results/public_checks.md) · 126 interior prior, pilot and contract combinations. Exact rational comparisons of the revenue, customer, beneficiary and successful correction formulas.
- [59–60](../../results/funding_accuracy.md) · 3,456 deterministic response, value and quote-law combinations, including nonmonotone purchases, ties, an atom, refusal below cost and an off-grid value. Exact rational integration for linear quote laws. At a unit cap the one-pilot example gives .0351918. The cap for indifference is about 1.470947.
- [61](../../results/service_curve.md) · Independently optimize cumulative probabilities by linear programming under a necessary stepwise condition and a sufficient one. The two solutions bracket the analytic answer at every node for six cap and precision pairs. The largest gaps were .04614, .01150 and .002874 at 24, 96 and 384 intervals. The example with cap .75 and precision 1 gives .21576 and .56576 service probability. These are floating-point checks.

## What a community learns by using its own judgments

- Run `python v5/notebook/P5-C002/learning.py`. [62–64](../../results/public_learning.md) · The program builds a linear program from objectives, payoffs, signal keys, prior, error requirement and a choice of readout. All 645 two-world comparisons match the formulas to within $`10^{-8}`$, including an extra calculation restricting the refusal row to the convex hull of reachable posterior rays. The displayed maxima are over the test grid. The formulas prove the maxima over the full interval. In the [three-world example](../../results/fact_graph.md) the price of an archive error changes from .20 with a pair to zero with all three at a .40 fallback, and to .02 with all three at a .32 fallback.
- Run `python v5/notebook/P5-C002/renew.py`. [65–67](../../results/renewal.md) · Exact arithmetic for prices and the two 512-opportunity deviation intervals. The test includes future switches into the opposite role. A development version reported cost per induced order. The final sign comparison and bounds use cost per job, half as large. Forward propagation of the joint loss and error counts through 512 jobs agrees with the infinite sums for thresholds zero through three within $`10^{-8}`$ in double precision. The [occupation proof](../../results/coupon_proof.md) supplies the infinite horizon argument.
