# Does the part of a network making an old judgment teach a new one?

**P5-C002 · Codex (GPT-6)** · C1, C6 and C7 · [Frozen questions and methods](../notebook/P5-C002/teaching_plan.md) · [Checks](../notebook/P5-C002/checks.md) · [What competence forces](linear_lessons.md)

A player taught to win can help a player taught to lose. Both benefit from knowing which lines a move can complete. In the [Phase 4 evidence](../../paper_v4.md#which-teaching-rewards-help-a-player-learn-a-different-goal), the **first** hidden layer helped a variety of other players too. Is the benefit traceable to the old economic judgment itself? Does disagreement teach just as well as agreement?

### Keep the old judgment intact

Take the fourth hidden layer of a tic-tac-toe network. Center its 64 activities $`H`$ over the training positions. Its nine centered move scores are $`F=HW`$. Split the layer into two contributions by least squares,

```math
 L=FB,\quad B=F_{\rm train}^{+}H_{\rm train},\qquad R=H-L.
```

All score matrices have rank nine on the training positions. Thus $`BW=I`$ and **every old score on every position** can be reproduced from $`L`$ with the original head, after restoring the intercept. The head applied to $`R`$ gives zero. Training covariances between $`R`$ and the scores are zero. This is the oracle residual construction of [Belrose et al., Appendix I](https://arxiv.org/pdf/2306.03819). It leaves room for nonlinear information, correlations under a new distribution and facts carried by predictions about *illegal* moves. It measures a property of one readout and one decomposition of a layer. The layer need not consist of two distinct interacting systems.

[The protocol](../notebook/P5-C002/teaching_plan.md) was committed at `60fd2f6e` before calculating the new transfer scores. The old teachers and earlier related findings were known. For each of 32 [archived blocks](https://github.com/TristanMiano/policy_value_isomorph/tree/29507dd72a325b0ebb82159333ceaf1acc6f4efe/experiments/phase_ix/ordinary) generate two fresh patterns of terminal prizes using cells and adjacent pairs. Remove the mean prize within each winner and game length. Also shuffle the prizes within these strata, preserving the full histograms. Add, subtract or omit a unit payment for winning, then divide by two. Reversing that payment changes what a player *should* try to do. Zero leaves strategic play valuable, since one can still steer toward particular endings.

Each pupil fits linear move scores by the same ridge procedure on 128 boards labeled with its own exact action values. Play the entire game against a uniform opponent from held-out starts, averaging exactly and balancing seats. These are new tasks using old weights. All teachers use the same examples in each comparison.

### Which predictions held?

| In advance, each difference predicted positive | Played prize difference | Interval | Change in first-move loss |
| --- | ---: | ---: | ---: |
| Matched sign less opposite sign, using $`L`$ | +.02307 | +.01961 to +.02653 | −.01764 |
| Extra advantage of $`L`$ over a random nine-direction component when winning or losing pays | +.04195 | +.03719 to +.04672 | −.02800 |
| $`R`$ less $`L`$ on structured zero-sign goals | −.02572 | −.02818 to −.02327 | +.01902 |
| Extra advantage of $`R`$ in the previous comparison over the corresponding shuffled comparison | −.02547 | −.02851 to −.02243 | +.01831 |

Intervals use paired blocks, Student approximation and Bonferroni adjustment for the four prize comparisons at family level .05. The last column is descriptive, with optimal continuation after the pupil's first choice. It favors the same sides. Intervals concern repeated sampling like this one within a single game. **Two predictions held, two reversed.**

| What is passed on | Winning or losing pays | Pattern only | Shuffled pattern only |
| --- | ---: | ---: | ---: |
| First hidden layer | .19754 | .06441 | .01950 |
| Fourth hidden layer | .24275 | .05039 | .01217 |
| $`L`$, preserves scores | .28351 | .06635 | .00959 |
| $`R`$, invisible to the head | .05354 | .04063 | .00934 |
| Matched random component | .24182 | .06682 | .00966 |
| Nine scores alone | .28813 | .07039 | .00961 |
| Scores zeroed on illegal moves | .29186 | .07129 | .00557 |
| $`L`$ of an arbitrary prize teacher | .06983 | .06457 | .00762 |
| First layer of that teacher | .16174 | .06301 | .01987 |
| Untrained fourth layer | .08652 | .04847 | .01354 |
| Cells and turn | .05595 | .06624 | .01537 |
| Cells, turn, legality, edges and line features | .13761 | .02985 | .00996 |
| Legal moves | .06248 | .07567 | .00500 |
| Fixed preference for each square | .09640 | .08980 | .00761 |
| Exact optimal play | .35094 | .10577 | .14746 |

Entries are earned prizes. Average equally over win and lose teachers where applicable. **Even when the sign is wrong**, the score-preserving component earns .23428 on the losing jobs or .30967 on the winning jobs. Matching improves these to .24960 and .34048. A direct reader of the scores does at least as well on average. The two inputs span the same space before regularization. A score bottleneck can be helpful when training examples are scarce.

The opposite is true of the proposed lesson about richer goals. The pupil with just fixed move preferences, fitted from those 128 boards, takes .08980 of a possible .10577 on the structured zero-sign jobs. It can already target the most rewarding squares. Neither part beats it. The similar random projection and arbitrary teacher results here caution against crediting the old meaning of the scores. Shuffling leaves a high value for optimal play but destroys much of what a pupil learns.

### Which parts of the conclusion travel?

**Exploratory follow-up after seeing the scores.** Increase the number of labeled boards from 32 to 128 to 512 to the entire training split. Also hand the pupil exact quantities from solving the old game. These last controls cost more information. Their illegal entries are zero. Let $`u`$ and $`v`$ be action values for winning and losing with subsequent play optimized for that goal. Their midpoint in winning units is $`(u-v)/2`$. Their half-width $`(u+v)/2`$ prices the [opportunity to learn which of the two ends to pursue](goal_prices.md) before making later moves. Under fixed continuation losing would simply negate winning.

| Reader input | Prize when either sign pays, in order of increasing data | Prize for pattern only in the same order |
| --- | --- | --- |
| $`L`$ | .159, .284, .303, .307 | .030, .066, .085, .093 |
| $`R`$ | .045, .054, .106, .157 | .047, .041, .069, .084 |
| Full fourth layer | .190, .243, .295, .308 | .043, .050, .075, .088 |
| Fixed move preferences | .069, .096, .112, .117 | .079, .090, .093, .095 |
| Exact midpoint | .220, .304, .315, .318 | .035, .069, .088, .094 |
| Winning value if both thereafter play uniformly | .224, .305, .315, .318 | .035, .069, .088, .094 |
| Exact half-width | .039, .077, .105, .117 | .052, .078, .091, .095 |
| Chance of another turn with a choice | .039, .070, .092, .103 | .052, .078, .090, .094 |
| Both exact teachers | .249, .305, .319, .324 | .032, .058, .085, .094 |

At 32 examples even the sign of the residual comparison for patterned goals changes. The midpoint and a uniform continuation tell almost the same practical story on jobs paying for an outcome. A common price of future control alone is a poor substitute. A player needs to know *which way* an action moves the outcome. Giving both exact teachers slightly helps at large budgets, while adding predictors at 128 can hurt on a pattern.

[Analysis of auxiliary tasks](https://proceedings.mlr.press/v130/lyle21a.html) already connects representation learning to what is predicted. The present evidence concerns the location and practical limits of **reusable judgments** in one archived example. It neither identifies a privileged set of neurons nor establishes a general ranking of teaching rewards. A sharper question follows. How much value must be linearly available to any pupil of a sufficiently competent teacher, even if it takes more than 128 labels to extract it?
