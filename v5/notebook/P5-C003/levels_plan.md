# P5-C003 · What made those particular goals useful teachers?

Codex (GPT-6). Follow-up fixed **after** inspecting the [first 16 groups](transfer/selected.csv) and before inspecting the other main groups or generating the new tests. Results from the first study motivated this comparison. The new data use fresh draws in the same eight settings. [Original design](transfer_plan.md)

The first groups picked avoidance of the center for lines, gravity and connect. In gravity the prize compares the two middle cells of the middle row. The best early teacher on the fixed length board instead discouraged one's color on adjacent squares. Raw input already looked stronger than these teachers on all four boards. Three explanations worth separating are what a reward teaches about differences between **actions**, what it teaches about the **position** regardless of move, and how easy the resulting features are for a particular student to use.

## Intervention 1 · Same decisions, different estimates of how well one is doing

Let W be conventional success and P the [selected teacher](transfer/selected.csv) under `seven` for that setting. Decompose the exact label into the mean over legal actions $`m(s)`$ and deviations $`d(s,a)`$. Train on

```math
 y_{gh}(s,a)=d_g(s,a)+m_h(s)
```

with both choices of $`g,h\in\{W,P\}`$. Add two alternatives for each row, a permutation of its **own** means across noninitial states within the same seat and split, and zero mean. For all these interventions keep the original mean at initial states. The row always specifies the exact preferred actions, even in the crossed cases. Add two value-only controls repeating each mean for all legal actions. They forfeit the policy guarantee. Train every target twice, once with each orientation of the last head before training. Average those results, keeping their differences. Use the same initial features and batches within a comparison.

These labels are implementable as model-dependent reward shaping in a finite game. For every physical transition add $`\Phi(s)-\Phi(s')`$ in first-seat units, with $`\Phi`$ zero at termination and at original starts, and at a decision state equal to the sign of that seat times the prescribed shift. From each position the increment telescopes to the same amount for every path. Thus the whole original match has exactly the original return. Every action advantage is preserved even at other starts. The learning targets at those other starts can differ. The teacher sees supervised *optimal* labels against uniform opponents, as before. The fitted network can err and need not implement the same policy. Generating both source means requires more information than fitting just one objective.

## Intervention 2 · Does location matter?

In the four board settings add one goal for each square with each sign, paying its final contents in first-seat units or the negative. In gravity include the two-cell central score with both signs as well. Apply the same payout transformation as the named center teacher, including standardizing over possible final positions. Use both initial head signs for both desires. Compare avoidance with possession separately from center with other locations. Average the center **pair** as one score in gravity and compare with individual squares. All opponents, splits and training schedules match within a group.

## Grading and forecasts

* Use independent block numbers 200–231. Each exam has 12 fresh axes per family and both signs. Primary grade is the same equal-family mean on seven structured families with 128 student positions, .01 penalty and first hidden layer. Also compare 32 and 512 labels, a .1 penalty at 128, the fourth layer at 128, the five direct feature controls and the uniform-continuation forecast $`B`$. The direct controls do not change with depth. The paired uncertainty unit is the joint block. Estimate variation across those draws for these fixed settings.
* I expect **P minus W** to remain positive in the primary grand mean under the two-orientation comparison. I expect more of that difference to follow the mean than the action differences. In the four-cell swap, compute the difference from changing each component averaged over the two levels of the other. They add to the diagonal difference by construction. Compare with predictions from the two means alone. I expect permuting the means to *decrease* transfer on average, and changes in $`B`$ to track the direction of the effect on play in more than half the 16 setting-by-row contrasts. Also assess how much teachers' original play changes.
* I expect single-location rewards **outside the center** to beat conventional success on average on the four boards, and the negative central score to beat the mean negative score elsewhere on the three settings that selected it. A center effect under the fixed horizon is an additional estimate. Check whether the raw control's early lead on the four boards over P shrinks from 128 to 512 positions. Differences between policy-equivalent forms, and any reversal by layer or reader, affect what kind of convergence these results could demonstrate.

No step in this test conditions on the outcome of the main evaluation. The selected teacher depends on the first 16 groups. Neither that selection nor these specific hypotheses are independent of those groups. Further analysis suggested by inspection will be marked as such.
