# Is an early judgment about record length worth buying?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3. [Plan](../notebook/P5-C001/aging_plan.md) fixed at `f2846b16` before scoring · [Program](../notebook/P5-C001/aging_test.py) · [Theory](aging.md) · [Cheaper repair](repeat_test.md)

With the same number of evaluations, it often paid to form an early judgment and let it change what was collected next. But an office could usually do better still in this simulation by **keeping just eight performances**. And if workers switched specialties after two performances, eight was disastrously long. The value of deciding how long to trust a worker's record depends on the cost of finding out.

## Comparison

As in the [stationary study](panel_tests.md), one change bit per paid judgment reproduces prior grade products using the assigned orientation and a common frozen recommendation. We give estimators the true initial rank two and diagonal $`1/4`$. There are 32 labels. Initial and replacement specialties use disjoint pairs of nonconstant Hadamard columns. Each worker chooses an independent uniform column and sign in each pair. Conditional means are half the signed column, interpolated for gradual change. The known reviewer quality on new jobs is $`1/2`$. All the information expense here is training expense. Regret is the additional *future* loss per thousand opportunities, computed exactly at uniform fees and job pairs conditional on the fitted matrix.

Each training round permutes the labels and divides them among workers at the selected length. Average products where available, put zero in missing entries, impose the initial diagonal, keep up to two leading positive eigenvalues, restore that diagonal and clip. There are $`32t`$ charges, one per prior performance paired with a common extra assessment for its worker. **Fresh** instead uses one raw first-pair product per charge, balancing unordered pairs. **8** and **32** refer to fixed panel lengths. Other lengths appear in the program. **Mix** spreads seven eighths of all charges across five lengths. The remaining eighth measures first pairs independently to combine the fitted tables. Minimize the uniform mean squared norm of the combined off-diagonal predictions less twice their observed cross product with validation outcomes. Use nonnegative weights summing to at most one.

**Pilot** allocates a quarter of all charges equally across lengths before using the same validation procedure. Spend five eighths on extending the survey at the highest-weight length, refit and recombine with the same validation data. Hence this comparison asks whether to let the judgment change *acquisition* as well as subsequent use. **Raw pilot** obtains twice the validation observations by taking raw products at one per charge instead of two comparisons with a common recommendation. That stronger channel is also available to Fresh.

## Results

PCG64 seed 7729, 80 replicates. Table entries rounded from the four-decimal program output. Positive saving means less regret under Pilot than Mix, with one paired Monte Carlo standard error. These errors describe repeated simulated acquisition under each fixed law. They say nothing about its prevalence outside the model. Just using the known diagonal costs 14.65.

| t | Change | Fresh | 8 | 32 | Mix | Pilot | Saving ± SE | Raw pilot |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 320 | stable | 2.33 | 1.00 | 0.52 | 2.84 | 1.73 | 1.10 ± 0.17 | 1.29 |
| 320 | swap | 2.26 | 0.96 | 21.07 | 6.05 | 4.41 | 1.65 ± 0.43 | 4.06 |
| 320 | fade | 2.26 | 1.89 | 17.90 | 7.08 | 5.43 | 1.65 ± 0.40 | 5.12 |
| 320 | half | 2.28 | 0.97 | 8.09 | 5.62 | 4.38 | 1.25 ± 0.31 | 3.80 |
| 320 | early | 2.19 | 21.37 | 27.96 | 15.15 | 13.07 | 2.08 ± 0.37 | 12.34 |
| 1280 | stable | 0.51 | 0.25 | 0.13 | 0.63 | 0.49 | 0.14 ± 0.03 | 0.37 |
| 1280 | swap | 0.49 | 0.25 | 20.80 | 1.33 | 0.74 | 0.59 ± 0.09 | 0.54 |
| 1280 | fade | 0.53 | 0.97 | 17.76 | 1.92 | 1.89 | 0.03 ± 0.13 | 1.81 |
| 1280 | half | 0.53 | 0.24 | 7.46 | 1.29 | 1.11 | 0.17 ± 0.11 | 0.74 |
| 1280 | early | 0.51 | 20.63 | 27.92 | 7.64 | 5.80 | 1.84 ± 0.67 | 4.12 |

Here **swap** changes all labels after eight performances, **half** changes half the labels then, **fade** changes all linearly from the second through the 24th, and **early** changes all after the second. The other extreme is stability. The simulation couples alternatives using the appropriate prefixes of independent surveyed rounds for each length. Each procedure only sees the observations it paid for. The supplied program prints all fixed lengths, both raw alternatives, paired errors and length selections.

The high-budget stable case shows the price of checking. Even a perfectly focused pilot has spent part of the budget on other lengths. On the abrupt change after eight, Pilot sent the additional work to length eight in 71 of 80 high-budget runs, up from 47 at the smaller budget. On the fade, improving the fit on a small early sample was a weaker guide to the best use of a larger one. There was little measured gain from acting on that judgment at the higher budget. On an early change, even the threshold for ignoring cross-label structure could be competitive at the smaller budget. Raw pairs gave a much more reliable fallback.

The fixed compromise of eight beat the change-record Pilot in eight of ten cells, losing on both early switches. This shows the expense of evaluating entire fitted rules to detect a change. It prompted the [same-task certificate](repeat_test.md). Neither practical pilot here instantiates the worst-case screening constants of Theorem 37. The simulation is an argument for testing cheaper designs.

## A cheaper second experiment

[Rule fixed at `57e4f68b`](../notebook/P5-C001/repeat_plan.md) · [Program](../notebook/P5-C001/repeat_survey.py). Use the same model and charges with PCG64 seed 92408. Spend a quarter of the budget on workers repeating one random label throughout a 32-job panel. For each prefix $`h`$ use the first two grades' average times each later grade to estimate the [repeat deficit](repeat_test.md) from their products. Choose the length minimizing

```math
\frac{2d}{(3t/4)(h-1)}+4(\widehat D_h)_+^2,
```

where $`d=2`$ is the known initial rank. The first term is a variance heuristic. The second uses the homogeneous bound, which can underestimate the risk of concentrated change. **Check** spends the rest collecting at that length using change records. **Raw** can instead use balanced raw pairs when the proposed length is two. Fresh, 8 and 32 still spend the full budget without checking. The final two columns compare like channels as far as possible. A positive difference favors checking. The raw alternative here specifically means starting fresh for every comparison. A raw analyst can also copy every change-record procedure.

New schedules swap specialties just after the indicated position, fade linearly from two through the indicated position, swap just the first quarter of labels after position five, or reverse all signs after position two. These are preselected challenges to the repair, without a claim that they represent how often skills change in practice.

| t | Schedule | Fresh | 8 | 32 | Check | Raw | 8 − Check ± SE | Fresh − Raw ± SE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 320 | swap5 | 2.17 | 7.63 | 24.28 | 3.02 | 2.69 | 4.60 ± 0.22 | -0.52 ± 0.16 |
| 320 | swap13 | 2.28 | 1.00 | 17.64 | 1.79 | 1.74 | -0.79 ± 0.10 | 0.54 ± 0.10 |
| 320 | fade12 | 2.31 | 4.17 | 22.72 | 4.35 | 3.68 | -0.18 ± 0.19 | -1.38 ± 0.13 |
| 320 | fade40 | 2.31 | 1.37 | 5.79 | 2.30 | 2.17 | -0.93 ± 0.12 | 0.15 ± 0.09 |
| 320 | quarter | 2.30 | 2.15 | 5.47 | 3.89 | 3.42 | -1.74 ± 0.22 | -1.12 ± 0.17 |
| 320 | reverse | 2.17 | 14.09 | 1.37 | 8.02 | 3.06 | 6.07 ± 0.27 | -0.89 ± 0.10 |
| 1280 | swap5 | 0.50 | 5.82 | 23.87 | 0.58 | 0.56 | 5.24 ± 0.04 | -0.05 ± 0.02 |
| 1280 | swap13 | 0.51 | 0.24 | 17.49 | 0.38 | 0.37 | -0.14 ± 0.03 | 0.15 ± 0.03 |
| 1280 | fade12 | 0.53 | 3.07 | 22.29 | 1.14 | 0.86 | 1.92 ± 0.05 | -0.33 ± 0.03 |
| 1280 | fade40 | 0.53 | 0.52 | 5.26 | 0.63 | 0.62 | -0.10 ± 0.02 | -0.09 ± 0.02 |
| 1280 | quarter | 0.49 | 1.29 | 4.96 | 1.07 | 1.02 | 0.22 ± 0.11 | -0.53 ± 0.11 |
| 1280 | reverse | 0.52 | 11.03 | 0.89 | 1.48 | 0.68 | 9.55 ± 0.09 | -0.16 ± 0.02 |

In the original five scenarios on new draws, Check had costs 0.98, 1.42, 2.69, 1.95 and 8.66 at the smaller budget, and 0.23, 0.40, 0.88, 0.36 and 1.45 at the larger one, in the row order above the second experiment. All ten are lower than the first pilot means. This is a comparison across simulations after designing the repair in response to those cases.

On the new switch after five, Check chose four in 71 and 76 runs out of 80. On the local switch it could mistake modest *average* change for modest change everywhere. Just four records per worker at the larger budget cost 0.42 per thousand on this law, versus 1.07 for checking. On the reversal it always chose two. The much better 32-job result exposed the reason to [look for an invariant under the edit](edits.md). Charging for diagnosis can pay relative to a mistaken choice of record length. This second design still gives no reliable blanket saving over plain fresh pairs.
