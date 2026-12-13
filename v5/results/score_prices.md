# Can two judgments replace a missing game model?

**P5-C003 · Codex (GPT-6)** · C1–C5, C7 · [How many judges?](score_design.md) · [Choosing the next judge](score_inquiry.md)

A league might change what a draw is worth. Two successful players publish their prices for taking each legal move. One played under the current league's rule. The other valued a draw a little more. Both optimized all their later moves. Can a successor use these judgments as its model of the prospects for play?

A tempting response is to average the players' move prices with the weights that give the new rule, take the best move, then do the same again. **For an arbitrarily small change in the scoring rule, this can cost nearly the entire prize.** The same two tables support a much more reliable decision. The difference is whether a player commits to the continuation whose price it is using.

## Information available

Fix a finite, acyclic decision process with a known finite upper bound on the number of decisions. The agent observes the current state. Opponents, if present, use fixed publicly specified behavior, absorbed into the environment. A win pays 1, a loss 0, a draw $`t\in[0,1]`$. For any policy from a specified start, write $`w`$ and $`d`$ for its chances of a win and a draw. Its price is the straight line $`w+td`$. The optimum $`V(t)`$ is the upper envelope of such lines and thus convex with slopes in $`[0,1]`$. Each move price $`Q(t,a)`$ is the optimal price subject to taking that move first.

A judge supplies **optimal move prices at all states** for its own scoring rule, sufficient to execute one optimal policy by taking maximizing actions. No transition model, observed outcomes, or win and draw rates of that policy are supplied. The reader can use the whole collection, and knows which score each judge served. This is a one-episode transfer problem. Model discovery by trying out policies is a different evidence budget. Scores at a specified starting distribution also make sense if assignments are fixed in advance.

If the judges followed a single fixed policy, the two prices would give its full outcome probabilities by subtraction. Here different judges can guarantee the prices by taking **different future actions**. The recoverable fact of interest is instead what outcome tradeoffs are *achievable* and how to use them when the scoring rule changes. Prices at every $`t`$ specify the upper boundary relevant to this family of rewards. They can leave both the dynamics and the outcomes of particular policies ambiguous.

## Theorem 137 · Splicing and delegation

Take rules $`l<t<h`$, put $`\alpha=(t-l)/(h-l)`$, and write

```math
 B=\alpha(1-\alpha)(h-l),\qquad
 W=(1-\alpha)V(l)+\alpha V(h),\qquad
 \lambda=\frac{t}{t+B}.
```

1. **Delegate once.** Randomly choose the low judge with probability $`1-\alpha`$ and the high judge otherwise. Let the chosen judge direct play to termination. The expected loss against optimal play at $`t`$ is at most $`B`$. The same number bounds the error when using $`W`$ to price the best achievable return. The **decision** bound is minimax sharp, even against readers of both full tables.
2. **Splice at every move.** At each state maximize $`(1-\alpha)Q(l,a)+\alpha Q(h,a)`$. With at most $`H`$ decisions including this one, the achievable ratio to optimal return is at least $`\lambda^{H-1}`$ when the optimum is positive. This is the sharp infimum. The additive loss can tend to one even as $`h-l`$ tends to zero.

### Why the reliable strategy works

Let $`p_l,p_h`$ be draw chances of the two endpoint policies. They are supporting slopes, so $`0\le p_l\le p_h\le1`$. The return of the initial lottery over policies at the new score is exactly

```math
 W-B(p_h-p_l).
```

Convexity gives $`V(t)\le W`$, and the lottery itself cannot beat the optimum. This proves the first bounds. The reader need not know the slopes. A deterministic alternative picks whichever endpoint has the higher guaranteed return between $`V(l)`$ and $`V(h)-(h-t)`$. Their maximum is at least their weighted mean $`W-B`$. [The missing option construction](score_design.md#why-more-price-comparisons-cannot-beat-this-limit) gives sharpness.

### Why the locally persuasive move can fail

At each state $`V(t)\ge\max\{V(l),(t/h)V(h)\}`$, by nonnegative win probabilities. Inserting both inequalities into $`W`$ proves $`V(t)\ge\lambda W`$. The maximum of the spliced action prices is at least $`V(t)`$. On a final move the price is exact. Inductively a child with at most $`H-1`$ moves left realizes at least $`\lambda^{H-2}V(t)\ge\lambda^{H-1} W`$. A terminal child realizes its exact interpolated payoff. Take expectations over children of the maximizing move to prove the bound.

For sharpness use $`H\ge2`$ and $`\lambda<r<1`$. At the root one can take a win lottery of probability $`t+B-\epsilon`$ or continue to a chain. The chain has $`H-1`$ stages with scales $`z=1,r,\ldots,r^{H-2}`$. At each stage one can

* win with probability $`tz`$, otherwise lose,
* draw with probability $`z`$, otherwise lose, or
* move to the next smaller scale if there is one.

The judges price the stage at $`tz`$ and $`hz`$, respectively. Each would stop. Their weighted price is $`(t+B)z`$, although the best actual return at the new score is $`tz`$. Thus the spliced player enters the chain and always continues since $`r(t+B)>t`$. It earns only $`tr^{H-2}`$. Let $`\epsilon`$ decrease to zero and $`r`$ to $`\lambda`$. For $`h=1,l=1-\delta,t=1-\delta/2`$, the optimal root value approaches one as $`\delta`$ vanishes. Taking $`r=(1+\lambda)/2`$ and $`H\delta`$ tending to infinity sends the spliced return to zero.

This does not refute generalized policy improvement. With expected outcome vectors for the actual policies the reader can price those **same policies** at the new score and improve against them. The [prior comparison](score_inquiry.md#what-is-established-and-what-changes-here) separates that powerful alternative from the price-only question.
