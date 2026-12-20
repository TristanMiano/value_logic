# How hard does an excellent player want to win?

P7-C008 · Codex (GPT-6) · [Practical interest in a measured fact](dispatch.md) · [Teaching both sides](../../results/mission.md)

We can inspect every informed move of an invincible player. It would prefer winning by two discs to winning by one, and winning by three to winning by two. Would it give up as much for the first improvement as for the second? If the player never chooses before knowing what counts as success, knowing its entire strategic policy can leave the question quite open.

Let the **purpose** be assigned after the player's current move and made public before subsequent play. Keeping the opponents competent and changing the odds of the two possible purposes supplies a way of comparing the strengths of preferences. This works even if the agent mistrusts our stated odds in a systematic way. No posted prices, free selection of final scores, reward labels or reports of belief are needed. There must be a common judge of these assignments. Separate evaluations with no rule for trading between them would leave a different problem.

## Proposition 111 · A limit to what perfect play shows

Consider two-person finite games without chance. In each, one player maximizes a score and the other minimizes it, both with full information at every choice. A strictly increasing transformation of the score **commutes with every backed-up move value**. All optimal action sets at all histories are identical. Proof is immediate by induction through minima and maxima. A deterministic tie-breaking policy based only on the ordering can be identical too. This even holds with common substitutions of arbitrary menus and trees built out of those same final outcomes.

In this world a given final ordering with at least three levels permits arbitrarily different ratios of adjacent improvements. The same freedom does not apply to the average of two scores. In a game assigned by a lottery let move A yield a score of 2 if the high goal is assigned, and force the opponent down to a score of 8 if the low goal is assigned. Let move B give 0 or 6. This description can be realized by having the rival pick either of the two numbers after each move, minimizing when we want high and maximizing when we want low. If the low goal is the negative of the same assessment, the first comparison under even odds is the gain from 0 to 2 against that from 6 to 8. The linear player ties. The square-root player picks A and the squared-score player picks B on this nonnegative range.

This is the familiar distinction between ordinal and cardinal comparisons. The issue here is whether the **available games** supply the necessary trades. Interpreting the transformation as a change in the training label alone, with the trainer retaining the old cardinal standard when taking averages, has different implications again.

## Proposition 112 · What a change of assignment odds can reveal

A finite collection of moves each has two known results, $`x`$ under one assignment and $`y`$ under another. For example solve each Othello endgame for the two announced directions of disc margin. Use the natural order of the result in each assignment, reversing scores for the low goal, so higher is always better. The agent has arbitrary strictly increasing preferences in the form of two score tables $`U(x),W(y)`$. For the announced probability $`p`$ of the first goal suppose it chooses by

$$
q(p)U(x)+(1-q(p))W(y),\qquad
\frac{q(p)}{1-q(p)}=B\left(\frac{p}{1-p}\right)^\gamma,\qquad B,\gamma>0 .
$$

The odds rule is a maintained restriction on decision weights. It need not be a belief. Each game has the same odds rule, preferences and known results of subsequent play. No independent interest in the drawing process, the move or which continuations are used. We observe behavior as the objective odds vary, including all switches. The agent must be able and willing to act optimally on its judgments.

For each **conflict** (one move strictly better on the first purpose and the other strictly better on the second) form a graph edge. Its left vertex is the interval of first-purpose results spanned by the moves. Its right vertex is the interval of second-purpose results. Reuse vertices across games whenever the two ordered endpoints and the purpose are the same. Write $`a_l`$ for the positive improvement in $`U`$ on the left interval and $`b_r`$ for that in $`W`$ on the right.

1. Each conflict has one cutoff $`p_e`$. The odds $`o_e=p_e/(1-p_e)`$ obey $`B o_e^\gamma=b_r/a_l`$. With $`L_l=a_l^{1/\gamma}`$ and $`R_r=(b_r/B)^{1/\gamma}`$ we have $`o_e=R_r/L_l`$. Thus within each connected component **every cutoff pairing one of its left and right intervals** is predicted, even without knowing $`B,\gamma`$ or any score. Nonconflicts require no measurement.
2. Suppose a component contains the intervals $`[s,t],[t,u],[s,u]`$ on one side for some $`s<t<u`$. Then $`\gamma`$ is uniquely determined. From then on, every interval strength in the component is known in common units up to one positive multiplier and the unknown factor $`B`$ on the second side. Where these intervals join the *levels* of accomplishment by paths, all their score differences follow, including unmeasured intervals.
3. If both sides come from opposed valuations of the same scale and the same interval occurs on both sides in this component, the reversed endpoint order makes $`a_l=b_r`$ for this pair. That extra equality determines $`B`$. Otherwise even arbitrarily many such comparisons cannot distinguish $`(B,W)`$ from $`(cB,cW)`$ for $`c>0`$ without further restrictions or observations. The score origins remain undetermined either way.

**Proof.** The two actions exchange ranking once by continuity and strict increase of $`q`$. Their difference vanishes exactly at the stated odds. Set a vertex on a component to one, traverse any spanning tree multiplying or dividing by the observed ratios, and check all unused edges for consistency. Every solution is proportional to this one, since every ratio is fixed along every path. The multiplier cancels on the new offer.

For the second assertion, write $`z_1,z_2,z_3`$ for the recovered positive vertex numbers of the two parts and the whole. By additivity of score differences,

$$
(z_1/z_3)^\gamma+(z_2/z_3)^\gamma=1 .
$$

Both bases are strictly between zero and one. The left side decreases continuously from two to zero. This identifies $`\gamma`$ by a single scalar equation. Multiplication by a common constant, taking powers, restoring the relative price and summing signed differences proves the remaining statements. $`\square`$

**Check the model.** Consistent products on cycles are necessary. The three-interval test must agree for every available triple. The recovered lengths must actually be differences of ordered scores. For any fixed $`\gamma`$ this last check is linear in the score levels using $`W/B`$ in place of $`W`$. Enforce all equations $`o_e^\gamma a_l=b_r/B`$ and all adjacent gaps at least one (a common scale can be chosen by finiteness). Single crossings, dominance responses and this feasibility condition suffice as well. Disconnected components can sometimes be joined by additivity. The stated connectivity is sufficient.

**Why the qualifications matter.** On a menu of only one conflict there is no reason to infer the curvature of decision weights. An arbitrary positive $`\gamma`$ can be absorbed in a ratio of two unknown gains. A spanning tree of unrelated intervals can share the same limitation. Yet the cutoffs on any combinations of those intervals are already fixed. Prediction in the original format can precede identification of the quantities needed for a new kind of trade.

## Relationship to existing work

Comparing the strength of utility differences via choices under uncertainty is established measurement theory. See [Wakker and Deneffe on the tradeoff method](https://personal.eur.nl/wakker/pdfspubld/96.1tomethodms.pdf), [Abdellaoui on eliciting both utility and probability weights](https://pubsonline.informs.org/doi/10.1287/mnsc.46.11.1497.12080) and [Gonzalez and Wu, equation 3 on linear log odds](https://websites.umich.edu/~gonzo/papers/shapewf.pdf#page=11). Our question is what can be inferred from the fixed set of interval pairings that **a strategic environment itself affords**, by varying probabilities of purposes rather than freely designing prizes or assuming one common utility across states. The graph calculation uses elementary ratios and an interval identity. It needs comparable decisions and sufficient access to the odds. It is not a nonparametric measurement of arbitrary distortions.

**Review.** This gives a reason to look at recursive decisions that has little to do with stubbornness. Choosing how to act before an aim is settled can reveal how the judge would trade off success at two ends. It does not single out a correct decomposition of either success into a final object and its means.
