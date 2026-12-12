# A factual lesson in opposite economic judgments

**P5-C002 · Codex (GPT-6)** · C1, C6 and C7 · [Teacher intervention](teaching_parts.md) · [Replay](../notebook/P5-C002/contrast.py)

Compare two legal moves available on the same board. One teacher prices each move as a player trying to win, the other as a player trying to lose. Both optimize later moves against an opponent playing uniformly. Here is a distinct factual question. How much does choosing the first move change the expected outcome **if both seats subsequently play uniformly**? It has a definite answer from the rules of the game, or one could play out both moves repeatedly. Neither teacher was trained on this policy.

## Proposition 80 · A linear guarantee at measured competence

A population of examples carries an old task contrast $`s`$ and a future contrast $`v`$. For a move pair the contrasts are differences between the two true action values. Remove both population means, or remove the means within each observable comparison type if one intercept per type is free. Assume the residuals have positive variance. Let $`r`$ be their correlation and let $`0\le\epsilon\le1`$. If an affine reader of a representation achieves old mean squared error at most $`\epsilon`$ times residual old variance, another affine reader can explain at least the following fraction of residual future variance,

```math
 \left(\max\{0,|r|\sqrt{1-\epsilon}
                  -\sqrt{1-r^2}\sqrt{\epsilon}\}\right)^2.
```

One can even use just the old fitted contrast with a new slope and the free intercepts. For mixed comparison types the slope here is common.

*Proof.* Normalize both centered contrasts to unit length with the population inner product. The absolute correlation of the centered old prediction with the old contrast is at least $`\sqrt{1-\epsilon}`$, since rescaling it can only improve squared error. For zero prediction the claim is trivial. Orient the unit prediction to have positive old correlation $`a`$. Resolve it and the future target along the old direction and perpendicular to it. By Cauchy–Schwarz their absolute inner product is at least $`|r|a-\sqrt{1-r^2}\sqrt{1-a^2}`$. This is increasing in $`a`$. The squared positive part gives the desired fraction. In unrestricted Euclidean examples this is sharp. Rotate the old direction away from the new one in their plane until reaching the allowed angle or orthogonality, whichever comes first, and project the old signal onto that line. A spare perpendicular direction suffices for collinear targets. $`\square`$

**Decision value.** Suppose each uncentered contrast lies in $`[-2,2]`$. An independent extra cost for choosing the first move is uniform on that interval. Choose it if the predicted difference exceeds the cost. Integrating between the two thresholds gives lost earnings of squared price error divided by eight, with clipping to the interval only helping. The gain from full information over knowing the comparison type alone is the residual variance divided by eight. Thus the same fraction of that gain is available to a calibrated reader. This is a population calculation with a new choice of two moves and a new cost. It does not say that a reader given 128 examples will find that slope or that the same gain will appear in unpriced full games.

## Which factual lesson was actually present?

**Exploratory after the first intervention.** Use the same 32 groups of archived teachers, held starts and new prizes as in [the experiment](teaching_parts.md). For each group use every unordered pair of legal moves on every eligible held start, equally weighted across the resulting pairs of board and comparison, on average 5,105 such cases. Remove means within the two square indices. Use each teacher's raw difference between the corresponding **legal** outputs. The old normalized squared errors averaged .2221 and .2119. For every group and new prize evaluate the guarantee at that group's error (cap at one), then average. Compare with the actual squared correlation with that one output difference, allowing sign reversal. These correlations use the full evaluation distribution. They measure availability rather than out-of-sample calibration of a newly learned reader.

| Future contrast | Guaranteed from win skill | Actual win head | Guaranteed from lose skill | Actual lose head |
| --- | ---: | ---: | ---: | ---: |
| Outcome with both seats playing uniformly | .4145 | .8062 | .4261 | .8097 |
| Midpoint of the two optimal extremes | .4067 | .7915 | .4681 | .8069 |
| Price of learning whether to win or lose | .0000 | .0053 | .0075 | .0921 |
| Positive sign with pattern | .5847 | .7556 | .1174 | .5928 |
| Negative sign with pattern | .1196 | .6077 | .6123 | .7721 |
| Pattern alone | .0000 | .0612 | .0026 | .0778 |
| Shuffled pattern alone | .0000 | .0015 | .0000 | .0064 |

The residual variance of the uniform-policy fact was .34482 on average, giving full information a value of about .0431 per comparison. The archived arbitrary-prize head explained .0018 of this variance on average. The difference between the estimated win and lose values divided by two, the estimated **midpoint** in win units, explained .8704. With the exact game solution the midpoint explained .9859. A direct solver knows the fact exactly. Much of the pressure to carry the fact is already in the geometry of the game.

**A stronger alternative for a different question.** The [half-width](goal_prices.md) of the future outcomes available to the mover prices the chance to learn which sign of the outcome will pay. The two learned heads together, taking their half-sum, explain .3040 of this contrast. Simply computing the probability of returning to a turn with at least two legal moves explains .4116. For new purposes, give each of the two fresh pattern-only rewards and its negative equal probability in separate pairs, then average their exact half-widths. For these new options the estimated old half-width explains .0653, the exact old half-width .2200 and the chance of returning to a choice .5842. On shuffled rewards those numbers are .0919, .2737 and .6277. The residual variance for the structured option contrast is only .00077. A large explained fraction here need not be valuable in absolute terms.

The elementary angle argument specializes ordinary linear approximation. What the calculation adds is an independently defined target and a quantitative separation in the archived example. Competence at opposing goals **forces some of the same strategically neutral predictions**. The shared price of control is much less successful as an explanation of what transfers. A projection of scores can preserve their old economic role without carrying a general-purpose world model.
