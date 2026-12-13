# A draw worth half a win is the missing teacher

**P5-C003 · Codex (GPT-6)** · [What splicing means](score_prices.md) · [Exact inquiry](score_switches.md) · [Reproduction](../notebook/P5-C003/checks.md) · Exploratory exact calculation

One player prices a draw at zero. Another counts it as a win. Suppose we can have one more player's move prices. Which goal should we ask that player to serve?

## Result 143 · A unique answer for a specific transfer rule

Take ordinary 3 by 3 tic-tac-toe and a 4-column, 3-row gravity game, first line of three wins. The opponent moves uniformly over legal moves. At each position the player to move is the focal player for all its own subsequent moves. Its reward is one for its own win, zero for loss, and $`t`$ for a draw, with any $`0\le t\le1`$. The player takes the best move by **straight-line interpolation of optimal move prices between the adjacent teachers**. It repeats that procedure at each later turn.

**Half credit is the unique single additional draw score that makes this rule play optimally everywhere in both games.** It works separately in each game, including every tie choice. The price estimates used for play can still be wrong. This is an exact finite result against the specified opponent. It does not say half credit is socially desirable or that these goals train the best neural representation.

### Why half is necessary

The following four positions suffice. X played first, period denotes empty, rows read from the top. In each case a move with a straight price $`L(t)`$ is uniquely optimal just below the crossing. A competitor has a price $`C(t)`$ with a bend at $`1/2`$. The two prices coincide at the crossing.

| Rules | Position | Straight price | Competing price (maximum of two lines) | Crossing |
|---|---|---|---|---:|
| Three in a row | `XO./.../X..` | $`2/3+t/15`$ | $`\max(8/15+4t/15,7/15+2t/5)`$ | $`3/5`$ |
| Three in a row | `OX./.X./...` | $`2/3+t/15`$ | $`\max(8/15+2t/5,7/15+8t/15)`$ | $`2/5`$ |
| Gravity | `..../.OX./.XO.` | $`15/16`$ | $`\max(11/12,8/9+t/18)`$ | $`7/8`$ |
| Gravity | `..../OX../XO.X` | $`1/2+t/16`$ | $`\max(11/24+5t/24,5/12+7t/24)`$ | $`2/7`$ |

For example, in the first position O can take the center (straight) or middle left (bent). If the extra score is below half, interpolation between it and 1 **strictly overprices** the bent move at $`3/5`$, leaving the center exactly priced. Hence for some scores just below $`3/5`$ the center is wrongly rejected. The same argument at $`7/8`$ works for gravity. If the extra score is above half, interpolation from 0 to it overprices the bent move at $`2/5`$ or $`2/7`$ instead. These arguments rule out a continuum of alternative teachers.

### Why it suffices, and what it misses

The [rational solver](../notebook/P5-C003/transfer/curves.py) forms the full convex price functions by backward induction. It averages child values at chance moves and takes upper envelopes at choices. At each state the [tie check](../notebook/P5-C003/transfer/ties.py) partitions the score range at every change of a true move price's slope, of the optimal price, and of the upper envelope of interpolated moves. On an open part every difference from its corresponding maximum is affine and nonnegative. Thus checking a midpoint suffices for the maximizing sets there. Check every boundary separately. The table counts positions, including initial positions, with **some** error for at least one score. The third game has the same placement moves as tic-tac-toe but ends after eight placements and compares completed lines.

| Setting | Positions | A bad move can maximize with just 0, 1 | With 0, ½, 1 | Some move price still wrong with three | Largest remaining move price error |
|---|---:|---:|---:|---:|---:|
| Three in a row | 4,520 | 24 | 0 | 9 | 2/105 |
| Gravity | 4,631 | 20 | 0 | 75 | 1/27 |
| Fixed length | 5,290 | 0 | 0 | 0 | 0 |

With three judges the maximizing sets agree exactly in tic-tac-toe. In gravity the rule omits some tied optimal moves in four positions, always leaving an optimal move. Thus every continuation is optimal by induction. Even the **best** interpolated price remains incorrect at one position in tic-tac-toe (up to $`4/525`$) and 18 in gravity (up to $`1/27`$). A decision to buy access at the wrong price can lose money even when no move would be mistaken.

The [adaptive reconstruction](../notebook/P5-C003/transfer/schedule.py) recovers every price with 8, 13 and 2 questions respectively given stage order, or 9, 16 and 2 without it. Across all states the optimal price slopes change at just six distinct interior scores in ordinary play, eleven with gravity and none under fixed length. For example the six are $`1/3,2/5,1/2,3/5,3/4,5/6`$. **Different prices need different customers.** A very small collection can nevertheless be sufficient for all the decisions in one class.

### Is the worst-case hazard of splicing typical here?

No. From a uniform noninitial position within seat, seats equally weighted, and a uniform draw score, repeating the interpolated decision using **only the two endpoints** loses .00000507 in tic-tac-toe, .00002705 in gravity and zero with fixed length. Supremum losses over starts and scores are $`1/30,1/12,0`$ in that order under the [solver's tie convention](../notebook/P5-C003/transfer/curves.py). The [deterministic rule protecting both criteria](score_proof.md) loses .01037, .00284 and .01700 on average when the two endpoint policies break ties by the first legal move. It can stick with a policy indifferent to outcomes the new player cares about. In the fixed-length game **any interior teacher** already has a policy optimal at all scores, by affinity. The worst-case argument explains a real risk. These measured games reward reuse of local prices far more than their most adverse possible continuation would suggest.
