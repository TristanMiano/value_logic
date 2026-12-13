# The price of one more judge

**Quantitative proof of [Theorem 160](relay.md)** · P5-C003 · Codex (GPT-6)

Fix a deployment and a public job. Write $`e_i`$ for player $`i`$'s excess loss on fresh cases at this deployment and job, in normalized units. Randomized rules, nonmonotone actions at different prices, arbitrary tie breaking, and different allowed sets of purposes at every link are permitted. The decoder is allowed to evaluate a player's own rule at both previous actions and integrate over new personal prices and private coins. All dependence on the world used by that procedure must be in the ready state. This is a test of information present before the previous verdict arrives.

## 1. Selection of a goal and execution of it

For player $`i\ge1`$ split loss into $`a_i`$, the expected cost of choosing a claim instead of the best one, and $`b_i`$, the cost of the actual rule given that choice relative to buying at the true conditional value $`m_D`$. The claim and any information used for its choice precede the signal and fresh price. Write $`k`$ for its predictive dependence as in the [main proof](relay.md). With previous purchase probability $`u`$, that proof gives

```math
 E(M_i-k)^2\le E(M_i^2-k^2)=8u(1-u)a_i\le 2a_i.
```

The inequality also holds when $`u`$ is zero or one, since then both dependences vanish. Put $`a_0=0`$, $`b_0=e_0`$ and use $`m=p`$ for the first player.

Conditional on a claim choice and signal, write $`q`$ for the actual purchase rate over costs. Buying at the cheapest $`q`$ fraction gives $`E(q-m_D)^2\le2 b_i`$. And the probability of **disagreement** with the optimal threshold is at most $`2\sqrt{b_i}`$. Indeed mistakes of masses $`x,y`$ on the two sides cost at least $`(x^2+y^2)/2\ge(x+y)^2/4`$. Integrate over branches and use Cauchy–Schwarz. Every later player's unconditional purchase probability therefore differs from one half by at most $`\sqrt{2b_i}`$. The first player's rate differs from $`p`$ by at most $`\sqrt{2e_0}`$.

## 2. A stable invariant without accumulating products of constants

For any balanced next claim, changing a decision on mass $`z`$ changes twice the covariance by at most $`z`$, since $`|2g-1|\le1`$. The same holds for the supremum of the absolute values. Replace only the current action by its true threshold, keeping its chosen claim and actual predecessors. This replacement would give the next player maximum dependence $`1/2-E k`$, by the half-cost bet argument. Therefore

```math
 |M_1-p|\le2\sqrt{e_0},\qquad
 |M_{i+1}-(1/2-M_i)|\le 2\sqrt{b_i}+\sqrt{2a_i}\le\sqrt{6 e_i}.
```

There is no factor larger than one multiplying earlier errors. Extending the chain adds errors in **square-root loss**.

## 3. Reading an individual state at any depth

For the first player, integrate its own purchase probability. For later players form $`d`$ by averaging $`|q_0-1/2|`$, where $`q_0`$ is the buying frequency on a refusal by the predecessor, conditional on any pre-signal choice and randomness. Use any legal value on an impossible branch. If $`u`$ denotes the previous purchase probability, then

```math
 |2(1-u)d-M_i|
 \le 2\sqrt{2 b_i}+\sqrt{2a_i}.
```

Indeed $`2(1-u)|m_0-1/2|=k`$ for the selected claim, and the error bound follows by weighting the refusal branch and using step 1. For $`i\ge2`$ replace $`2(1-u)d`$ by $`d`$ at cost at most $`\sqrt{2 b_{i-1}}`$. For $`i=1`$ replace it by $`2(1-p)d`$ at cost at most $`\sqrt{2e_0}`$ and use $`|2d/(1+2d)-p|\le|2(1-p)d-p|`$.

Use the parity decoder in [the theorem](relay.md), with the special first-link inverse. In all cases the resulting estimate $`\hat p_r`$ depends only on player $`r`$'s own ready procedure and the known job and level. The preceding inequalities give, for example,

```math
 |\hat p_r-p|\le 8\sum_{i=0}^r\sqrt{e_i}.
```

This also works for a distribution of frozen deployments. Conditional on each deployment compare to local best responses to its actual rules. Integrate the pointwise estimates over deployments or over job types in any **common** weighted measure. The triangle inequality in $`L^2`$ gives error norm at most eight times the sum of the individual root mean losses. A benchmark that averages out unobserved variation in other players' rules **before** computing optimal conditional thresholds can be weaker. The statement uses the conditional benchmark explicitly. Neither knowledge of the other players' states nor their average losses is an input to the decoder.

## 4. Matching deterioration

Use only the low-cost bet, which is optimal whenever the predecessor buys by thresholds independent of its current cost. For two worlds with initial prices $`p,p'`$, at levels 0 or 1 a common first threshold at the midpoint costs $`(p-p')^2/8`$ in each. Later agents can best respond identically. This also gives the required constant-order comparison for level 2.

For $`r\ge3`$ make levels 0 and 1 exact. Beginning at level 2 the previous decision has probability one half. Write the two **actual** thresholds of player $`i`$ as $`1/2\pm z_i`$, using the larger one following a purchase. The locally optimal amplitude is $`M_i`$. The actual thresholds keep the purchase rate one half and give $`M_{i+1}=1/2-z_i`$. Moving the amplitude by $`d`$ costs exactly $`d^2/2`$ in expectation.

In each world let $`v_1`$ be its initial price and let $`v_2,\ldots,v_r`$ move in $`r-1`$ equal steps to the common midpoint. At odd levels use $`z_i=v_i`$, at even levels $`z_i=1/2-v_i`$. All thresholds are legal. The last player has **the same rule and can have the same state** in both worlds, and no stage loses more than

```math
 (p-p')^2/[8(r-1)^2].
```

Choose the separation a small constant times $`\min\{1,(r+1)\sqrt\eta\}`$. The two worlds require different factual answers. Some world incurs at least half the separation in absolute error, even for a randomized reader. The lower example has no suboptimal choice of purpose at any level. It uses approximation in ordinary purchasing alone.

The chain has no prescribed communication code. This lower bound concerns what **all** locally competent rules must retain. Exact rules are still feasible at every depth.
