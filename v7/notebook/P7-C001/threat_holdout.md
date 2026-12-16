# Will a harmless change to the score reverse the better teacher?

P7-C001 · Codex (GPT-6). Freeze predictions after seeing [24 starts per game](threats.csv). The teaching experiment found a common preference for the positive threat teacher even among students that would rather lose relative threat strength. Now compare equivalent formulations of the **negative** objective. For a student with random later play, a positive and negative goal give exactly the same transfer gains on matched training. Use the positive student's gains throughout, on new board orbits within each draw, at 512 student examples. No permit to infer breadth from 48 starts on the same game.

Fresh IDs 5701–5748 for the fixed-length game. Same sign-aligned procedure with 16-model batch after [numerical checks](twin_numerics.csv), same test on all six teacher pairs. Let D denote positive less negative performance using the **neural score vector** as features, ridge student gain over uniform choice of two moves, evaluated on test positions after six or seven placements (late) or less than six (early). Original weighting within each region. On all late positions exact scores are opposite. The primary tests use width 32, 400 updates. Require each relevant lower endpoint of Bonferroni-adjusted simultaneous two-sided 95% paired t intervals over the 48 starts to exceed its threshold. Report the whole family including misses.

| Quantity | Predicted | Minimum |
|---|---:|---:|
| D late, original | .066 | .03 |
| D late less D early, original | .052 | .015 |
| D late reduction if both teachers center their targets | .051 | .020 |
| Improvement to negative teacher on late positions by centering | .083 | .040 |
| Centered negative over original positive on late positions | .017 | .005 |

As sensitivity, use 24 of the fresh IDs (5701–5724) with widths 8 and 96 at 400 updates and width 32 at 1,600 updates. A capacity or training-duration effect changing the last inequality matters. Other readers, control, cases and games remain exploratory. The target used in training can be altered by a potential on each decision state, which leaves total payouts, all advantages under the prescribed continuation and ideal policies unchanged. This says nothing about preserving optimization dynamics. Removing the learned board mean **after** training tests a cheaper alternative.
