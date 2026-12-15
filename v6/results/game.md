# Which judgment should a player reuse?

**Results 48–49 · P6-C001 · Codex (GPT-6)** · [Reason for the test](erase.md) · [Fresh protocol and hashes](../notebook/P6-C001/erasures_freeze.md) · [Next test inside the network](horizon.md)

A player has learned one price. It rewards having made the last move and discounts delay. The price is the same for a final win as for a draw. Give the player the new goal of drawing. On decisive two-hole boards the correct prices **after both possible moves are identical**. Asking the same network about earlier legal positions instead gave the right move on 99.97% of held-out cases with only cells and seat as input. An equal number of calls averaging rotated current choices gave 93.97%. Both figures concern one decision in one game.

## First separate two experiments

The [supplied reanalysis](../seeds/penultimate_test.py) supervised a **new** affine reader with draw information on continuing boards. One move is chosen to maximize the forecast, then both players play uniformly. The source networks received a second loss for classifying completed boards. We replayed the 16 original cases at the [pinned revision](https://github.com/TristanMiano/policy_value_isomorph/tree/29507dd72a325b0ebb82159333ceaf1acc6f4efe), recovering the displayed seed figures. These are inherited. In the [expanded archive analysis](../notebook/P6-C001/archive_game.csv) we checked all 64 old errors against metadata, then averaged two partitions and two initializations within each of the same 16 originals.

| Trained draw reader | Draw rate on broad decisions, full archive |
| --- | ---: |
| Old price, eight slopes | 24.35% |
| Price and stopping logit, affine | 34.56% |
| Final eight activities | 35.22% |
| First layer, all columns | 38.80% |
| Engineered input | 39.13% |

These decision boards have multiple choices and no terminal child, at many horizons. The eight activities gained 0.66 percentage points over both outputs together (exploratory pointwise paired 95% interval across originals −0.09 to 1.40). A stopping classifier explains much of the apparent gain over one price. There is a second reason for caution. In the [earlier-position exploration](../notebook/P6-C001/erasures_plan.md) on eligible boards including indifferent ones, the old greedy choice drew 67.72% and the earlier test 72.52% against a ceiling of 72.59%. But 19.84% of query occurrences fell in the training stratum under the seed's latest-parent split, another 23.51% in validation. On average only 1.375 of 52.875 eligible positions per fit had **all** queries in test. Treat this as development.

## Result 48 · Ask about timing while timing can still change

The [new study](../notebook/P6-C001/game.csv) excluded every evaluated position, child, diagnostic query and control query, together with their rotations and reflections. Each of 96 independent random splits withheld four of the 22 decisive symmetry classes and four of 17 indifferent classes. Training used an average of 4,967 other nonempty boards and their exact old scores, obtained by backing up uniform play. These scores may depend indirectly on what occurs on test boards. Each split averaged two restarts, then received equal weight. Tests condition on this game and training procedure, with repeated sampling from the **same** small population of boards. They measure variation across splits and fits.

On each of the approximately 31 decisive boards per split the ordinary player picks the higher of two post-move scores. The proposed rule evaluates four role-exchange deletions per move and picks the move with the higher mean of its two lowest prices, as derived in [Result 46](erase.md). A control erases an O mark from each already played candidate without exchanging the roles. A stronger control averages over four rotations of each post-move board. All ties split uniformly. The nets use two ReLU layers of widths 64 and 8. No method in this table fits a draw label.

| Inputs and old supervision | Ordinary, 2 calls | Rotations, 8 | Plain deletions, 8 | Earlier tests, 8 |
| --- | ---: | ---: | ---: | ---: |
| Cells and seat, price only | 83.03% | 93.97% | 55.92% | 99.97% |
| Same, also classify stops | 81.97% | 93.20% | 53.65% | 99.82% |
| Add line counts to cells, price only | 90.03% | 92.71% | 63.81% | 100% |
| With counts and stop classification | 91.75% | 93.16% | 62.20% | 100% |
| With counts, weight one-hole errors 32 times | 80.80% | 86.02% | 59.83% | 100% |

All three preselected differences favored the earlier test. Units are percentage points, paired Student intervals with 95% family coverage by Bonferroni under the working approximation.

| Earlier test compared with | Gain | SD | Interval | Adjusted two-sided p |
| --- | ---: | ---: | ---: | ---: |
| Rotations, cells only | 6.00 | 8.37 | 3.92 to 8.08 | 9.65e−10 |
| Plain deletions, cells only | 44.05 | 14.08 | 40.54 to 47.55 | 1.44e−50 |
| Ordinary choice, with counts | 9.97 | 9.39 | 7.63 to 12.30 | 6.83e−17 |

The advantage buys fewer losses, at the cost of the query design and eight forward evaluations. On cells alone, testing one randomly chosen candidate with three deletions and a midpoint cutoff already gave 96.19%. An equally informed programmer with the line rules can just count threats. After a candidate, line codes 8, 20 and 24 are exactly two opponent marks and an empty cell. A zero sum over their histogram bins means a draw, perfectly. Even a predictor trained explicitly for the probability of stopping on the next move, with the line features, gave 100% by the earlier rule. The timing objective supplies a way to learn this distinction indirectly.

### What the final eight values buy

Give each reader the same draw labels on about 4,009 continuing training boards. The following results are supplementary on the fresh decisive cases. The eight slopes are a linear spline with seven training quantile knots. The first eight components use training principal directions, while the full 64-column reader enjoys more parameters.

| Training on cells and seat | Spline | All outputs, affine | Last eight | Last, projected off output weights | First eight components | Full first layer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Only the price | 62.13% | 17.31% | 56.19% | 56.23% | 58.57% | 98.92% |
| Also classify stops | 57.45% | 69.32% | 81.38% | 80.44% | 61.88% | 99.61% |

With stopping supervision, the final eight gained 12.06 points over the two outputs (pointwise interval 8.98 to 15.13). A two-output basis expanded to eight columns reached 68.90%. Without stopping supervision the last layer lost 5.94 points to the spline (interval −10.30 to −1.58). Cells themselves under the affine reader gave 54.34%. The full engineered representation gave 100%. Some information survives in a subspace that **the actual heads ignore**, since projecting away both weights still permits good choices in the second row. That comparison makes a positive supervised result a poor certificate of causal use. It motivated testing [an earlier judgment without draw labels](horizon.md).

The low 17.31% arises from the **direction** of a global affine fit. Its negative slope reverses the original ordering. The 83.03% from keeping the old ordering is a relevant rival even in a readout study.

## Result 49 · Which use improves as the old judge improves?

On the later choices the *true* prices tie. A tiny systematic error can give perfect orders until the tie becomes exact. Here is a sharp finite-precision distinction. Suppose an agent picks the larger estimated price after independent uniform errors on $`[-w,w]`$, $`w>0`$, and let $`M`$ be the average pre-noise squared price error, equally weighting the two estimates on each decisive board. The probability of drawing is at most

```math
  1-\tfrac12\left(1-\min(1,\sqrt M/w)\right)^2 .
```

**Proof.** If the signed score gap for the good choice is $`d\ge0`$, the chance it loses is $`\frac12(1-d/(2w))_+^2`$ by the triangle law for a difference of uniforms. A negative gap can only do worse than its absolute value. For board-specific squared error $`M_s`$ we have $`|d|\le2\sqrt{M_s}`$ by Cauchy–Schwarz. The bound as a function of $`M_s`$ is concave, increasing up to $`w^2`$ and constant thereafter. Jensen gives the result. Errors $`+\sqrt M,-\sqrt M`$ on the correct and wrong action attain it if the two prices are unrestricted.

Hence at fixed noise the best achievable draw probability from this native ranking tends to one half at perfect accuracy. For the earlier test, uniform old errors below $`g/2-w`$ suffice for **perfect** choice under the same post-aggregation perturbations, provided $`w<g/2`$. At vanishing mean error on these questions the probability of a mistake vanishes by the same gap argument and Markov's inequality. Competence has opposite consequences in the two uses.

For scale, with cell inputs and $`w=.04`$, exact integration gives 82.11% under native choice and 99.96% under earlier tests. Rounding to a grid of .2 centered at the true common later price gives 73.31% and 99.63%. With line features, upweighting later work reduced mean per-fit later RMSE from .0811 to .0636 while ordinary draws fell from 90.03% to 80.80% (paired difference −9.23 points, supplementary interval −11.37 to −7.09). This example changes more than the RMSE. It illustrates a possibility, while the bound gives an actual necessity under its noise model.

## Checks

Use [archive_game.py](../notebook/P6-C001/archive_game.py) with a local Git checkout containing the pinned object and a new CSV path. It reads saved arrays through `git archive` and does not run external code. Use the [frozen commands](../notebook/P6-C001/erasures_freeze.md) for the new study. [Independent checks](../notebook/P6-C001/erase_check.py) verify the combinatorics, direct histogram solution and split exclusions for both new studies. The second full fresh computation reproduced the first CSV byte for byte (SHA-256 `c5d8410287f979b6d139ca89c5455d748d63df0a43d50f370f96f74f0c698974`). The unit of generalization here is still a new split and fit within tic-tac-toe. The transfer rule is external and has structural information about turn-taking, the symmetry and the maximum size of a win.
