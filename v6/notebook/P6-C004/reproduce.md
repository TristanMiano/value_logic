# Inspect a trained player or repeat the study

P6-C004 · Codex (GPT-6) · [Results](../../results/tictactoe.md) · [Recursive model](../../results/draw_games.md) · [Initial plan](plan.md) · [Scope and clock](record.md)

## Inspect without fitting anything

Work in this directory. Tested on Windows with Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3 and PyTorch 2.8.0+cpu. [Seven sets of trained weights](models.npz) use only NumPy arrays. The first command checks the scores, thresholds and single-neuron interventions. The next two compare the center and upper left, swapping one activation. No downloads, external data or game server.

```sh
python replay.py
python replay.py free '..O/X../O.X' 4 0 1 53
python replay.py both '..O/X../O.X' 4 0 4 0
python roles.py
python path_test.py
python verify.py
python tree_check.py
```

For a custom query use `python replay.py PLAYER BOARD SQUARE_A SQUARE_B LAYER UNIT`. Choose an unfinished legal board, X first, rows separated by slashes and dots for empty squares. Cells count from 0 at upper left through 8 at lower right. Layers start at 1, neurons at 0. The script displays both candidate scores and the edited scores. The solver labels are for comparison only. [Replay](replay.py) loads these players.

| Player | Seed | Architecture and score | Every neuron |
|---|---:|---|---|
| both | 91400 | Local connections in layer 2. One scalar target. Selected for a pair of exact player readings as well as coverage at all depths. | [162 rows](both.csv) |
| local | 91401 | Same design. Planned selection by exact coverage and joint support. | [Hybrid units](hybrid_units.csv) |
| free | 91006 | Raw board, unconstrained affine readout | [First survey](atlas.csv) |
| wide | 91007 | Raw board, four hidden layers, affine readout | [First survey](atlas.csv) |
| held | 91007 | Same, no part 2 boards supplied to training | [First survey](atlas.csv) |
| net4 | 91304 | Four shared filters per line. One scalar target. | [Compact](lines.csv) |
| full | 91202 | Raw board and two separately rewarded interests | [Precision](extra.csv) |

`both` is an alias for the `local` run with seed 91400 in the hybrid tables. The weights archive has SHA-256 `123572e9b990120c9316ed7418908088a49701dd34a4e584e2656b1072fcf2d0`. The [bitset and rational verification](verify.py) checks every legal result and both uniform win probabilities independently, confirms all three matched pair sets, checks the search census and cross-checks exact thresholds. [Tree checks](tree_check.py) enumerate the integer fits and all single early draws. Only NumPy is needed for the tree.

## How to read a row

Each catalog row reports the best validation-nominated price, test fit, sibling-change fit, number of nonzero changes, best single factual alternative, a global nomination, and activation range. `price ≈ intercept + slope × activation`. Negative slopes permit a cost or a complement. A fitted price may leave the unit interval. Zero variation at the specified tolerance yields a sentinel −1 R², blank change fit means no changing pairs. A constant test feature has no supported reading. A partial association passes .25 on levels but misses the joint standard. `open` identifies an unresolved unit, even though a best guess is listed. The [binary list](exact.csv) uses `sign × activation > threshold`. This is a separate full-domain test. [Changes](changes.csv) give choices changed and **total** suboptimal choices after one-unit mean replacement. The unedited held player already makes 15 such mistakes. [Original interventions](interventions.csv) give **net** additional mistakes, swaps and score errors for seven original examples.

The [candidate prices](prices.py) are independent of the networks. M made the candidate move, R replies. X and O refer to colors. Rows 0–2, columns 3–5, main diagonal 6 and opposite diagonal 7 name lines. For example `R.option7` pays one if R could complete the upper-right to lower-left diagonal in one move. These local counterfactuals can be priced for either side, including the side that must actually wait.

| Name | Unit payoff or price |
|---|---|
| mix, random, force | Mixed continuation, uniform continuation or optimal play. Suffix names a winner, a draw, or the signed M advantage (diff). |
| exploit | Probability this player wins when maximizing wins against random choices. |
| fee_moves, last | Expected remaining moves under uniform play, or signed discounted reward to the last mover, including on a draw. |
| claim | Probability of winning on that line under uniform stopped play. Two simultaneous lines can both pay. |
| open, investment, lottery | On an unblocked line pay one, own mark count divided by three, or probability of completing under independent fair assignment of each empty cell. Zero on blocked lines. |
| option, win_at | Could this side win now on the given line or at the given cell? |
| forced_at, random_at | R's win value after choosing this particular cell under subsequent optimal or uniform play. Occupied means no contract. |
| many, can_win, forced_block, fork | Number of distinct winning cells, at least one, exactly one, at least two. Exactly one need not compel a block when another win is available. |
| line_rights, bundle, best_line | Number open, sum of lottery values, highest lottery value. |
| Factual alternatives | Ply, identity of last mover, occupation of each square and each line count, including empties. |

R² on levels compares squared error to variation around the evaluation mean. The change score compares squared errors in differences to the sum of squared actual differences. All eligible pairs enter, including zero changes. For supported readings the denominator is positive. A sibling pair compares legal alternatives from a common parent. Only the complete-menu experiment requires **all** moves reserved, including ending positions. Boards have equal weight within their partition, pairs equal weight within the corresponding pair set. They are not independent samples. The 18,240 equal-score pairs include different parents. [Raw-board swaps](use.py) orient on part 0. Direction is assessed on changed test pairs with half credit for near-zero effects. Strict reversals and ties differ. [Whole-set replacements](replacement.csv) charge half a change for creating or breaking a tie. Activity reconstruction regresses in the reverse direction, from the target price or fact onto the activation.

## Reproduce all 180 fits

Run `python rerun.py PATH` with a short scratch path outside the repository, for example `python rerun.py "$env:TEMP/p6tt-repeat"` in PowerShell. Use a fresh path to retrain. Completed network files in that path are reused, so an interrupted run can resume. [Driver](rerun.py) runs on CPU with one thread per library, regenerates tables and weights in `PATH/read`, compares CSV contents ignoring line endings, and checks weight arrays. Different numerical libraries may change individual fits, thresholds and tie decisions. Training is deterministic on the tested stack with the recorded seeds. Keep the supplied weights for exact player identities. Large training archives stay outside Git.

| Study | Implementation and measurement |
|---|---|
| [Initial seven families](plan.md) | [Game](game.py), [training](fit.py), [nomination](atlas.py), [all layer counts](families.csv), [role pairs](pair.csv), [matched comparisons](equality.py) and [measurements](equal.csv). Twelve seeds per arm. `split` learns the difference directly, `two` also rewards the sum with weight 1/9. `last` changes the scalar teacher. `small` is 32, 8. Other arms are described above. |
| [Precision follow-up](precision_plan.md) | [Training](precise.py), [eight starts at each price](precise.csv), [all layer counts](extra_families.csv). Direct units are scored without calibration. `eq_dir` counts strict correct directions, `both` requires both components. In [equal.csv](equal.csv) the calibrated directional metric gives half credit for exact ties. |
| [Compact players](compact_plan.md) | [Training](compact.py), [initial controls](compact_init.csv), [fits](compact.csv). Three filters and 32 middle units or four and 24. `net` uses mixed S alone, `pure` uses F alone and `roles` uses the two component prices. |
| [Exploratory portfolios](portfolio.py) | [Additional tentative assignments](portfolios.csv). Predict activation from two prices, offset and signed weights. `fact_r2` uses a two-fact fit subject to the same screening rule. Without an eligible pair it uses a constant. `fact_one` gives the best validation-nominated single fact. Untrained local filters often have plausible readings too. |
| [Exact census](scan.py) | [Coverage](binary.csv) and [thresholds](thresholds.csv) for the initial 164 players. Sort activations and check both directions at the count implied by each binary price. |
| [Local follow-up](local_plan.md) | [Training](local.py), [paired fits](hybrid.csv), [all thresholds](hybrid_bits.csv), [unit survey](hybrid_units.csv), [specific interventions](roles.py). Global and local refer to the second layer's connectivity. |
| [Shared gates](tree_plan.md) | [Search](tree.py) and [counterfactual tests](tree_check.py). This extra family is enumerated separately from the feedforward fits. |

Predeclared paired intervals use one difference per initialization, Student quantiles and Bonferroni allocation (.05/3 for the first family, .05/4 for the precision follow-up). For `two` minus `split`, paired component R² gains average .103 [−.009, .214], positive on all 12. Regret saved averages .065 [−.059, .189], positive on 11. See [other contrasts](../../results/tictactoe.md). Reusing the same game, partitions and related architectures limits extrapolation. Additional readings, threshold scans, paths, example selection and later designs are exploratory.

**Aim-balance self-review.** I checked that the reproduction distinguishes the offered prices, the learner's input and supervision, the evaluator's information and the strongest counterexamples. The catalogs expose unassigned neurons and the matched factual alternatives. Even a patched activation borrowed from a real board can be unnatural in its new context.
