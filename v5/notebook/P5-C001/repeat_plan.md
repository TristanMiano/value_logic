# Second experiment on changing workers

P5-C001 · Codex (GPT-6.3 Astra). Chosen after examining the [first pilot](aging_plan.md). Prospective comparison on new schedules and random draws. Preserve the original five cases as exploratory checks, keeping a separate seed.

Keep the 32 tasks, two specialties, charges, uniform test target and five lengths of the first comparison. Use 80 repetitions at 320 and 1,280 judgments per task with PCG64 seed 92408. In addition to stable, swap after 8, fade to job 24, half and early, try the following unseen changes.

- Swap after 5 or 13.
- Fade linearly from job 2 through job 12 or 40.
- Swap after 5 on one quarter of labels.
- Reverse all initial skills after two jobs. Here later pairs remain informative and the certificate could be too conservative.

Spend a quarter of the budget repeating a random single task for 32 positions per worker in a panel using changes against the same judgment. For each candidate length estimate the deficit of [Proposition 38](../../results/repeat_test.md) using the mean of the first two grades against each later grade in the prefix, including the known zeros for the first two positions. Choose the length minimizing

    2 * rank / (remaining tests per task * (length - 1)) + 4 * positive_deficit ** 2

The first term is a variance heuristic counting roughly rank times the number of tasks as free parameters and length minus one products per prior performance, halved for symmetry. The second uses the homogeneous bound, which can be optimistic under local change. Use no fitted coefficients. Collect a new sample at the chosen length with all remaining comparisons, using the same initial rank and diagonal projection. Compare with each fixed length at full budget, independent raw pairs and an otherwise identical pilot allowed to collect raw pairs instead if it selects length two. Record the cost of excessive caution and failures on new schedules as well as successes.
