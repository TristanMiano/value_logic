# Why a list of judgments can replace the board

**Theorem 179 · P5-C003 · Codex (GPT-6)** · C1–C4, C7 · [Teaching study](eight_games.md) · [Choice of teachers](schools.md) · [Replay](../notebook/P5-C003/transfer/priorities.py)

In the [class-specific selection](schools.md), students paid for individual squares on a board repeatedly chose the simplest representation. Their reader knew the legal moves and fitted a constant for each. What factual structure could a description that small capture?

In the fixed-deadline game, suppose final occupied squares have different signed returns. You like some of them for yourself and would rather your opponent get others. You also care about your total so far, because you are paid a saturating function of the final difference. Yet exactly **one ordering of squares** tells you how to choose at every position. Even the player seeking the opposite payoff can use your ordering. The magnitudes of your judgments can reveal considerably more.

## One list serves every position

Take turns claiming one of $`n`$ available items still free up to a fixed number of turns, at most $`n`$. The focal player chooses optimally and the opponent picks uniformly among remaining items. The focal player values the final position by

```math
 h\left(b+\sum_i w_i X_i\right),
 \qquad X_i\in\{+1,0,-1\}
```

with strictly increasing $`h`$. The signs indicate own, unclaimed and opponent holdings respectively. In the panel a second-seat player maximizing the negative of a first-seat prize has the increasing transform $`z\mapsto-h(-z)`$ in its own coordinates with the corresponding offset.

**Claim.** The ranking of the optimized action values on the current choice set agrees exactly with the ranking of $`w`$, including ties. A single list plus the legal set suffices for every later move. This holds for any offset, horizon with at least one choice, and strictly increasing transformation.

**Proof.** Instead of taking a lower-weight item, take a higher one. Follow the best continuation of the first plan with the two names interchanged, also interchanging them in a coupled opponent's draws. This preserves the opponent law. If both items become yours, the final score is unchanged. If the other item stays unclaimed or goes to the opponent the change is positive, by once or twice the weight difference before applying the transform. One of these events has positive probability, even on the last move. The optimal continuation does at least as well. Exchange in both directions for equality.

Thus a **set of comparisons from people with different interests** can stand in for a common factual order. They may disagree on risk attitude, offset, seat and urgency. For example, each might value quantities of a common resource, with their own increasing preferences over their net holdings. For distinct weights the comparisons from overlapping legal sets specify the full order exactly when they include each adjacent comparison. Sufficiency follows by transitivity. If a consecutive pair was never compared, swapping it leaves all reported orders unchanged. Outside this model preferences need not describe an external quantity.

## Reading numbers out of optimized judgments

Take linear pay in known units, with arbitrary additive offset. Write $`q`$ for the full vector of first-action prices in a single position, assuming optimal future play. Sort in increasing order of price, using subscripts for ranks. Let $`e_r`$ be the expected signed ownership of rank $`r`$ among the remaining $`n-1`$ items after one item is taken, starting with the uniform opponent and using priority order thereafter. Define $`\lambda_r=1-e_r`$. All multipliers are known from the rules, with no knowledge of the amounts. Then

```math
 q_{r+1}-q_r=\lambda_r(w_{r+1}-w_r).
```

Indeed, when two **adjacent** ranks trade places as first choice, the remaining list has exactly the same priority positions. Coupling by those positions is optimal in both problems. All differences cancel except the holding acquired immediately and the item left in position $`r`$. This proves the formula even with ties by choosing consistent priority orders. Thus one can invert the gaps and center. The unknown offset makes a common additive shift unidentifiable, since the difference of the two holding counts is fixed.

**Exact stability.** Put $`\mathrm{osc}(z)=\max z-\min z`$. For at least three turns, errors satisfy

```math
 \mathrm{osc}(\widehat w-w)
 \le \frac{n-1}{2}\,\mathrm{osc}(\widehat q-q).
```

The constant is best possible. To see this, $`e_r`$ is nondecreasing. Otherwise interchanging two item names throughout the continuation would improve expected linear pay for strictly increasing weights against the same uniform law. The expected holdings depend only on the order, so the argument also supplies the multipliers for ties. The highest remaining item is taken by the opponent with probability $`1/(n-1)`$ and otherwise by the focal player on the next turn. Thus $`\lambda_{n-1}=2/(n-1)`$ is smallest.

On a fixed order region, subtract the two inversion formulas and sum from any rank $`i`$ to $`j-1`$. The increments of the price errors are weighted by nondecreasing $`1/\lambda_r`$. Summation by parts gives a positive coefficient $`1/\lambda_{j-1}`$ on the last error and nonpositive coefficients with the opposite total on earlier ones. This bounds the absolute difference by the stated constant times the oscillation. The centered inverse is continuous where prices tie. Subdivide a straight line between price vectors at changes of ordering and sum the bounds. Along this line the input oscillations of the increments add exactly. Swapping the two largest weights permutes just their two opening prices and attains equality. With one or two turns the same proof uses constant multipliers 1 or $`1+1/(n-1)`$, respectively, for $`n\ge2`$.

Seeing an expert's early prices makes the most valuable distinction particularly hard to learn. If you pass up the best item, you usually get it anyway for large $`n`$. A different way to measure the same facts is to ask about the pair on the final turn, where the price gap equals its entire weight difference. These late measurements require access to the relevant choice sets.

### Distinct objectives can supply distinct coordinates

Suppose each item has an unknown vector of factual properties $`f_i`$. Judge $`j`$ earns linear returns with item weights $`a_j^\top f_i+d_{ij}`$ for interests and individual adjustments known to the reader. The judges need not even agree on the order. Decode every centered weight column as above, subtract the centered adjustments, and solve the resulting linear system. If the interests span the property space, this recovers the centered facts for any later use, even a different order of play. If they do not, adding an item-dependent component in the common null space changes a possible later calculation without changing a price. This is a direct linear identification argument after a choice-dependent measurement. Unknown units or common levels require additional anchors.

## Checks on the actual teaching games

The fixed-deadline panel uses nine squares and eight turns. Its adjacent multipliers in increasing rank order are 1.7265625, 1.7265625, 1.609375, 1.375, 1.0625, .75, .50 and .25. In a separate generated linear test, 40 judges valuing 24 properties and different item adjustments sufficed for recovery from the nine opening prices each. Maximum absolute error was below $`10^{-13}`$ in floating arithmetic.

The original student prizes in the individual-square family are nonlinear. Retain just the majority sign of each action comparison across training positions containing both actions, giving zero to a tie or absent pair. Rank by wins minus losses, breaking ties in action order. Use the resulting list at every decision. Compare with the move-only ridge reader and raw position ridge reader using identical examples. These are **exploratory** reuses of the 48 later groups, 48 signed prizes per group, with several settings deliberately violating the proof.

| Game, 128 examples | Pairs showing contrary signs somewhere | Mean loss to optimal play | Gain over move-only fit | Gain over raw fit |
|---|---:|---:|---:|---:|
| Fixed deadline | 0% | 0 | .01251 | .08874 |
| First line stops play | 39.5% | .01045 | .01428 | .08807 |
| Connection stops play | 37.8% | .01123 | .01407 | .08784 |
| Gravity and early stopping | 99.3% | .13720 | .00406 | .05862 |

At the deadline all pairs were seen in all 48 groups at 128 examples and all 2,304 policies attained the optimal expected prize to $`10^{-10}`$. At 32 examples just 41 groups saw every pair, but 97.9% of policies still reached that tolerance. The advantage over the move-only fit there was .04607 (paired 95% interval .04342 to .04872). Within-position comparisons cancel variation in the current prospects that contaminates separate averages for each move. The same ranking heuristic still helps with early stopping. It loses its guarantee when swapping items changes the end of play or an action names a column whose next available square changes.

[Sequential allocation](https://www.lamsade.dauphine.fr/~lang/papers/bouveret-lang-IJCAI11.pdf) already studies ordered picking under assumptions about preferences. The exchange proof uses elementary symmetry. The proposed contribution is the use of the optimized judgments as a transferable measurement, the explicit conditioning of that inverse, and the comparison to a learned representation. The linear reconstruction does not apply to the panel's saturating prizes.
