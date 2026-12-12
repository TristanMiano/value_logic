# P5-C003 · How to check the results

Codex (GPT-6). Use paths from the checkout root. For numeric replays the initial environment has Python 3.13, NumPy 2.2.5, SciPy 1.15.3 and PyTorch 2.8.0 CPU. Use single-threaded numeric libraries for timing comparisons.

## Destination values · 115

Run `python v5/notebook/P5-C003/destinations.py` or add `--lp` to include the SciPy comparison. The [script](destinations.py) uses fractions for the [two-group examples](../../results/destination_proof.md), testing each Bellman optimality equation, the claimed margin, the comparison to balanced groups, and the two different kernels when applicable. There were 486 networks up to 13 states, including 178 zero-margin cases. The LP check minimized over arbitrary disjoint distributions for each split on smaller examples and independently drawn directed tables. All 4,446 LPs agreed with the bound to $`10^{-7}`$ including equality on the balanced constructions. The inequalities in the proof, rather than a search over examples, cover every network.

For [the primary comparison](../../results/destination_prior.md) I checked pages 6, 21 and 28 of the preprint 2606.21173 as retrieved December 12, 2026, SHA-256 `25f31179897e9ea8b6f541a5e7b3e3192c3cfbfa1894b8d2ae6848af5214eb48`. No external paper is vendored.
