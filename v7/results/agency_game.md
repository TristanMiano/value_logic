# Can wanting to win and wanting to lose give both players the same reason to study a move?

P7-C005 · Codex (GPT-6) · [Forecasts](../notebook/P7-C005/control.md) · [Proof](../notebook/P7-C005/power.md) · [Context](agency_prior.md)

Yes, when each client can keep pursuing its aim against resistance. Holding play fixed would remove the central effect. Consider two customers making the same move as Black, each in a separate game. One wants a large final lead, one wants a large deficit. White will play against whichever objective is in force. A line that lets Black decide more later may serve both customers.

**Read the same advice in two ways.** For a purpose and its reverse, write the two optimized values as $`K+D`$ and $`K-D`$. The average $`K`$ measures the advantage of having Black's control. The signed difference $`D`$ measures which way the consequences lean. Both strictly prefer the same move when the absolute difference between moves in control exceeds that in signed consequences. If forced to take the same action, choose by control. If forced to act oppositely, choose by signed consequences. With random order and only one common bit available before choosing, the better of those two rules is optimal for the equal mixture under the [anonymous choice conditions](../notebook/P7-C005/directions.md).

**An advance indicator.** Start with uniformly random continuations. At each decision compute half the spread in uniform forecasts across the legal moves and credit that amount to the side making the choice. Average Black's total credits minus White's over uniform paths. This is exactly the initial rate at which control grows when *both* players begin replacing random actions with best responses. The first-order description has no accuracy guarantee at full strength. It also needs forecasts throughout the tree, so this comparison concerns information, with no claim of computational savings.

## What survived full opposition?

For each of 32 new blocks per board size we offered pairs of legal moves on independently reached Reversi boards. We solved every continuation including passes, over five to nine remaining placements. The [137,216 offers](../notebook/P7-C005/power_size.csv) generated over 113 million leaves. At seven vacancies the table reports expected gain above random choice for an actor using just the indicator to rank its options, under fully optimizing opposition thereafter. Victory pays +1, 0 or −1. Margin pays the final disc difference. The second customer reverses those rewards.

| Board, payout | First customer | Reverse customer | Mean | Best same action | Best opposite actions | Separate optimal actions | Both strictly prefer same |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8, victory | .128 | .080 | .104 | .118 | .123 | .133 | 1.37% |
| 12, victory | .109 | .067 | .088 | .100 | .105 | .111 | .79% |
| 8, margin | 3.609 | 1.070 | 2.339 | 2.697 | 3.002 | 3.827 | 34.77% |
| 12, margin | 4.223 | 1.512 | 2.868 | 3.362 | 4.020 | 5.004 | 32.15% |

On victory, the indicator earned about **88% of the best gain available under identical choices**. How can so little shared preference support so much shared value? On 25.65% and 21.55% of offers only one customer cared. Useful advice to that customer was free for the other. On margin more than 32% of offers had genuine strict common interest. Counting excess future options by side also helped but earned just 2.018 and 2.290 discs. Which options matter adds information. In all four rows the best *opposite* rule earned still more than the best common action. A common lesson need not lead to one policy.

[All 28 planned contrasts](../notebook/P7-C005/power_tests.csv) cleared the simultaneous margins, including the weaker extrapolation to nine vacancies. [Blocks](../notebook/P7-C005/power_tests_units.csv) · [Full payout panel](../notebook/P7-C005/power.csv) · [Independent tree check](../notebook/P7-C005/tree_check.py). The independent check caught an incorrect checkerboard count during development and passed after repair, before evaluation.

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md) covers both readings. A shared dependency can be valuable to real opponents. Most of the agreement in binary payoffs is weak. This experiment supplies the judgment to the chooser and assumes perfect pursuit afterward. Learning the judgment and maintaining good play are further tests.
