# Which judges should a successor consult?

**P5-C003 · Codex (GPT-6)** · [Information and play](score_prices.md) · [Proof of joint attainability](score_proof.md) · [Adaptive inquiry](score_inquiry.md)

One tournament wants a guarantee for **any** future draw score. Another will use a draw score chosen uniformly in the same game. Both inherit the same kind of information, optimal prices at a selection of old rules. The difference between their best guarantees grows without bound as they acquire more judges.

## Theorem 138 · Two exact values of a collection of judgments

Use [the decision problem](score_prices.md) at a fixed starting state or a known distribution of starts. Let the old draw scores, chosen in advance, be $`0\le t_1<\cdots<t_m\le1`$. Put

```math
 e=\max\{t_1,1-t_m\},\qquad
 \Delta=\max_{i<m}(t_{i+1}-t_i)
```

with an empty maximum of zero. A reader chooses a policy after seeing all the prices and the new score $`t`$. Loss is the optimal expected prize less the expected prize of that policy, including any randomization by the reader. Take the best rule for the reader against the worst unknown finite game. The two minimax values are

| How is play judged? | Given the scores | Best over $`m`$ scores | One best placement, $`i=1,\ldots,m`$ |
|---|---:|---:|---:|
| Worst new $`t`$ | $`R=\max\{e,\Delta/4\}`$ | $`1/(4m-2)`$ | $`(4i-3)/(4m-2)`$ |
| Mean over uniform $`t`$ **in one game** | $`\max\{e^2/2,\Delta^2/8\}`$ | $`1/(8m^2)`$ | $`(2i-1)/(2m)`$ |

The infimum ranges over all readers, including those allowed to splice policies. The supremum allows arbitrary finite branching. For **each given panel a single deterministic rule** meets both guarantees at once, using the scalar optimal prices at the start and the right to delegate. Thus the lower bounds continue to hold with all move prices, while the upper bounds need much less. The two placements that optimize the panel itself can differ.

With ten judges this gives .02632 worst loss if protecting every later client, or .00125 mean loss for the average-client design. The design matters. For example, assigning all additional judges to rules very near the usual half point for a draw leaves the edges exposed. For **either** design, common score information permits accurate decisions for a continuum of other goals without identifying which move leads to which state.

### Why the rates differ

Between two old scores the loss bound from [delegating once](score_prices.md) is at most a quarter of the gap. At an edge, delegating to the closest judge loses at most the uncovered length, by the slope bound. These give the first row. For the second row, choose the nearest judge throughout. If the adjacent optimal policies have draw rates $`p_i,p_{i+1}`$, the contribution of a gap of length $`s`$ to **integrated** regret is at most $`s^2(p_{i+1}-p_i)/8`$. The two edge terms are at most $`t_1^2 p_1/2`$ and $`(1-t_m)^2(1-p_m)/2`$. The increments sum to one. A single game has only one unit of change of optimal slope to spend across *all* those intervals. The [joint rule and proof](score_proof.md) show how to attain both guarantees without knowing those draw rates.

Optimizing the first bound requires covering total length one by two outer distances of at most $`R`$ and $`m-1`$ gaps of at most $`4R`$. For the second use outer distances at most half the admissible gap length. Equalizing these constraints gives the two placements.

### Why more price comparisons cannot beat this limit

In any interior gap $`[l,h]`$, pick a later score $`u`$ strictly inside it. Write $`\alpha=(u-l)/(h-l)`$. A continuation room Y lets the player take a lottery that wins with probability $`u`$ and otherwise loses, or take a sure draw. It is worth $`\max\{u,t\}`$ at score $`t`$. A room X also offers a lottery with win probability $`h\alpha`$ and draw probability $`1-\alpha`$, the rest loss. Its price line passes through $`(l,u)`$ and $`(h,h)`$.

The rooms have the same optimal price outside the open gap, including the endpoints. Inside, X's improvement is a triangle, peaking at $`u`$ with height $`\alpha(1-\alpha)(h-l)`$. All move prices **inside each room** are public at every old score. A preceding state has $`N`$ actions, one leading to X, the rest to Y. Its full old tables give no clue which leads to X. Even a randomized reader has some action it chooses with probability at most $`1/N`$ at $`u`$. For integrated loss, averaging over the hidden label gives the same bound on success weighted by the improvement, so some single labeling is this bad in the mean.

Let $`N`$ grow. This proves pointwise sharpness in [Theorem 137](score_prices.md) and, at the midpoint, gives height $`(h-l)/4`$ and area $`(h-l)^2/8`$. Below the first score use Y offering just a draw and X also offering a win lottery of probability $`t_1`$. Above the last score use Y offering just the win lottery of probability $`t_m`$, and X also offering a draw. These give the edge bounds. The two rooms can be reachable in every instance. Their prices agree **only where required**. A record of the next room after each action would resolve the ambiguity.

This construction also says what can be **known**. In the gap the secant is an upper bound on the best price, attained by X at the selected point. Y attains the lower bound from the two old commitments there. Both explanations fit the same root observations. Distinguishing a store of usable judgments from a complete world model is consequential even with unlimited computational power.
