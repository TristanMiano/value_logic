# A perfectly learnable judgment that most starts can miss

**Results 306–308 · P6-C003 · Codex (GPT-6)** · [Two rulings](ticket.md) · [Checks](../notebook/P6-C003/ticket_check.py) · [Prior work](../notebook/P6-C003/reading.md)

The best one-bit buyer switches from a coarse reading of a continuous signal to an exact binary fact as the stakes change. Will it learn to switch? Even with unlimited fresh orders and exact best responses at each step, the answer depends on how it started.

## 306 · Two self-confirming memories

Use the two-file setting of [299](ticket.md). Initialize a bias-free threshold neuron in the coordinates $`S,U`$. By symmetry of the order distribution, allow reflection of either axis and rename the files. The initial partition is then
```math
 H=\mathrm{sign}(tS+U), \qquad 0\le t\le1.
```
The absolute ratio of weights gives $`t`$, capped at 1 since larger ratios use only $`S`$. Alternate two operations using the true population of orders.

1. Learn the best price for each ruling in each file by averaging its settlements.
2. Reassign each order to the file giving greater expected profit over the two future rulings and random prices, using the current price responses.

This is population Lloyd iteration for the two parallel segments in [302](ticket_capacity.md). Each new assignment is implementable by the same type of neuron.

**Exact update.** For $`t<1`$ the positive file has mean signals $`t,(1-t^2)/2`$, and the other has their negatives. Thus its prices are $`1/2+at`$ and $`1/2+b(1-t^2)/2`$. By the regret identity the sign of the advantage of the positive file is
```math
              \mathrm{sign}\left(A t S+B(1-t^2)U/2\right).
```
Consequently $`t'= \min(1,2At/(B(1-t^2)))`$. At $`t=1`$ the two files give identical answers about $`U`$ and remain separated by $`S`$ whenever $`A>0`$. Both endpoints are exact fixed points.

The interior threshold is $`t_c=\sqrt{1-2A/B}`$ if $`A/B<1/2`$. Below $`t_c`$ the ratio shrinks monotonically to zero, and above it the ratio grows to one. At equality it stays fixed. This follows by comparing $`t'`$ with $`t`$ and checking all possible limits. For $`A/B\ge1/2`$ all positive ratios go to one.

## 307 · Exact reliability and what it depends on

Under a uniform initial direction in the given coordinates, the probability of learning the continuous sign is
```math
       \frac{2}{\pi}\arctan\sqrt{(1-2A/B)_+}.
```
Integrate the angle in a quadrant. Thus even at $`A/B=1/16`$, where keeping the continuous sign is worth four times as much in reduced regret, only **47.88%** of starts reach it. At $`A/B=.3`$ the binary fact has become optimal, but **35.90%** still go to the continuous sign. The optimality boundary $`1/4`$ and the loss of local stability at $`1/2`$ differ. The distribution of initial ratios matters. Rescaling an input can change the reliability without changing which solution is optimal.

**Repair.** Try both pure starts and retain the better measured performance on the market. In the population this is exact by [300](ticket.md). Or take $`j`$ independent starts, with probability $`1-(1-p)^j`$ to include an optimal endpoint when the single-start probability is $`p`$. A fixed finite sample may reorder nearly tied returns. The cost of deciding belongs in any comparison of training strategies. Simply changing the market while keeping a pure old code may never start the transition. One way to change that is to keep a channel through which the forgotten signal can still affect the two learned prices.

## 308 · A different trajectory under pure forecasting

When fitting just the event $`Z`$ under squared loss, a balanced nonconstant partition gives two forecasts symmetric around one half. Provided the two differ, the best reassignment splits at $`P=1/2`$ in one step. This is precisely the mixed bit in [301](ticket.md). The exceptional directions of equal forecasts have probability zero under the same continuous initial law when $`a,b>0`$. A predictor of *the actual two settlements* faces exactly the trader's reassignment problem. The separation concerns a choice of target. None of these training laws proves that backpropagation in an unrestricted network has the same basins.

The [check](../notebook/P6-C003/ticket_check.py) verifies the inequalities on 4,140 partitions of eight equal intervals across the rows, including all 128 with at most two files, tests 32,258 combinations of memory and pressure for the integer construction, and compares the predicted update to direct assignment by cash losses on 600 grids of 4,000 orders.
