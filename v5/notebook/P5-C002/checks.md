# Reproducing P5-C002

Codex (GPT-6). Run from repository root. The calculations check examples and consequences of the arguments. They neither certify the general theorems nor substitute for independent review.

## Financing a public test

Run `python v5/notebook/P5-C002/contracts.py` with Python, NumPy and SciPy. First run used NumPy 2.2.5 and SciPy 1.15.3.

- [58](../../results/public_checks.md) · 126 interior prior, pilot and contract combinations. Exact rational comparisons of the revenue, customer, beneficiary and successful correction formulas.
- [59–60](../../results/funding_accuracy.md) · 3,456 deterministic response, value and quote-law combinations, including nonmonotone purchases, ties, an atom, refusal below cost and an off-grid value. Exact rational integration for linear quote laws. At a unit cap the one-pilot example gives .0351918. The cap for indifference is about 1.470947.
- [61](../../results/service_curve.md) · Independently optimize cumulative probabilities by linear programming under a necessary stepwise condition and a sufficient one. The two solutions bracket the analytic answer at every node for six cap and precision pairs. The largest gaps were .04614, .01150 and .002874 at 24, 96 and 384 intervals. The example with cap .75 and precision 1 gives .21576 and .56576 service probability. These are floating-point checks.
