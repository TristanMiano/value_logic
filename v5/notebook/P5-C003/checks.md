# P5-C003 · How to check the results

Codex (GPT-6). Use paths from the checkout root. For numeric replays the initial environment has Python 3.13, NumPy 2.2.5, SciPy 1.15.3 and PyTorch 2.8.0 CPU. Use single-threaded numeric libraries for timing comparisons.

## Destination values · 115

Run `python v5/notebook/P5-C003/destinations.py` or add `--lp` to include the SciPy comparison. The [script](destinations.py) uses fractions for the [two-group examples](../../results/destination_proof.md), testing each Bellman optimality equation, the claimed margin, the comparison to balanced groups, and the two different kernels when applicable. There were 486 networks up to 13 states, including 178 zero-margin cases. The LP check minimized over arbitrary disjoint distributions for each split on smaller examples and independently drawn directed tables. All 4,446 LPs agreed with the bound to $`10^{-7}`$ including equality on the balanced constructions. The inequalities in the proof, rather than a search over examples, cover every network.

For [the primary comparison](../../results/destination_prior.md) I checked pages 6, 21 and 28 of the preprint 2606.21173 as retrieved December 12, 2026, SHA-256 `25f31179897e9ea8b6f541a5e7b3e3192c3cfbfa1894b8d2ae6848af5214eb48`. No external paper is vendored.

## Independent buyers and the interview · 116–117

Run `python v5/notebook/P5-C003/fares.py`. The [script](fares.py) checks the finite bound (failure at most .000013235, price gap above .0028134), computes optimal onward values two ways, then recovers a four-port mixture after simultaneously changing quotations and references at **every** choice of three of nine positions, one targeted attack per position set. All 1,680 accepted bases fit the truth within $`10^{-12}`$ in one-norm. The [proof](../../results/passage_proof.md) covers further attacks.

For a separate draw of 128 independent customers on 16 ports, the minimum singular value of the restricted price matrix divided by $`\sqrt m`$ exceeded .055. This certifies $`a\ge .055`$ in [Theorem 117](../../results/fares.md) by Cauchy–Schwarz. Mean TV errors on 512 common test laws uniform over the simplex were as follows.

| Offers per buyer | Chosen | Logged | Hidden | Direct landings |
|---:|---:|---:|---:|---:|
| 1 | .55947 | .59944 | .77364 | .12002 |
| 4 | .11599 | .47672 | .65288 | .06016 |
| 8 | .00801 | .35561 | .56881 | .04275 |
| 16 | .00003 | .23383 | .48693 | .03036 |
| 64 | <.00001 | .07125 | .31969 | .01490 |
| 256 | <.00001 | .01919 | .18075 | .00753 |
| 1024 | <.00001 | .00484 | .09965 | .00369 |
| 4096 | <.00001 | .00121 | .05149 | .00187 |

The two passive columns use the same purchases, simulated through binomial counts and conditional uniform order statistics. Logged estimates use midpoints of brackets. Chosen fees use separate bisection, capped at 52 digits, without the expensive joint comparison tree. Regress on prices subject to mass one then project onto the simplex in Euclidean norm. The direct column gets one actual landing per offer. The costs of training the panel and of drawing a landing need not be comparable. Even guessing uniform has error .352 here, beating several small-budget estimators. These illustrate the precision trade, with no attempt to optimize constants or estimate worst-case risks empirically.
