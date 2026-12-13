# Why an unlimited number of questions can cost one logarithm to learn

**Proof of [Theorem 183](shared_checks.md)** · P5-C004 · Codex (GPT-6)

## 1. Count the time until the next check

Run the stated rule forever. The next paid case always has law $`P`$ independently of the past, since the purchase decision precedes any information about that case. A next purchase occurs almost surely at every finite count. We analyze the first $`k`$ **paid** cases without conditioning on reaching them before any given deadline. This avoids sampling bias.

Let $`S_a`$ be the number answering yes to question $`a`$ among those cases. Conditional on the file, put

```math
 A=\sum_a\mu_a(S_a+1-(k+2)p_a)^2,\qquad
 B=\sum_a\mu_a\min(S_a,k-S_a).
```

The per-job excess cost is $`A/(k+2)^2`$. The probability of another inspection is $`2(1+B)/(k+2)`$. Summing the conditional expectations over attempts, including the final purchase, gives expected total excess until the next check

```math
 \frac{1}{2(k+2)}\frac{A}{1+B}.
```

Excess means conditional expected cost against the informed benchmark. Each attempt's expectation is nonnegative even conditional on the fee and use. Truncate at $`T`$ jobs and upper bound by charging all of the first $`T`$ waiting periods in full. No independence between price paid and waiting time has been assumed.

### One question

For $`q=(S+1)/(k+2)`$, the expected cost of the period is $`E[(q-p)^2/(2\min(q,1-q))]`$. Use $`1/\min(q,1-q)\le1/[q(1-q)]`$. The identity

```math
 \frac{(q-p)^2}{q(1-q)}=\frac{p^2}{q}+\frac{(1-p)^2}{1-q}-1
```

and $`E[1/(S+1)]=(1-(1-p)^{k+1})/((k+1)p)`$ give the upper bound $`1/(2(k+1))`$, including the endpoints by continuity. The binomial identity follows by integrating $`(1-p+px)^k`$ from zero to one.

## 2. Arbitrary correlated questions

Let $`u=kr`$. For $`u\le1`$ use $`B\ge0`$ and $`EA=kv+\sum_a\mu_a(1-2p_a)^2\le1+u`$. For $`u>1`$ we claim

```math
 E\frac{A}{1+B}=\frac vr+O(u^{-1/2})
```

with an absolute constant. Here $`r/2\le v\le r`$. The proof needs control of the **random denominator** because a run of one-sided answers can prolong a poor prediction.

* $`E(B-u)^2\le kv`$ by Jensen over the questions and the fact that taking the smaller of a frequency and its complement is 1-Lipschitz.
* $`EA^2\le C(1+u)^2`$. Write $`A`$ as squared norm in $`L^2(\mu)`$ of the sum of $`k`$ independent centered vectors with coordinates $`Y_a-p_a`$, plus a fixed vector of norm at most one. Each centered vector has squared norm at most one with mean $`v`$. Expanding the fourth power before adding the shift, terms with a singleton index vanish. The all-equal terms total at most $`kv`$, and the three pairings together contribute at most $`3k(k-1)v^2`$ by Cauchy–Schwarz.
* $`P(B<u/6)\le e^{-c u}`$ for some absolute $`c>0`$. Pair the cases disjointly. In a pair, the fraction by traffic of questions on which the answers differ is in $`[0,1]`$ and has expectation $`2v`$. The sum over pairs is bounded by $`B`$ since every disagreement consumes one answer of each kind in that question. Its mean is at least $`u/3`$. The independent bounded-variable lower-tail inequality follows directly from $`E e^{-X}\le1-(1-e^{-1})EX`$ for each fraction.

On $`B\ge u/6`$, replacing $`1/(1+B)`$ by $`1/u`$ costs at most $`6 E[A(1+|B-u|)]/u^2=O(u^{-1/2})`$. The complementary event contributes at most $`2(EA^2)^{1/2}e^{-cu/2}`$. This proves the claim since $`EA/u=v/r+O(1/u)`$.

In the small region the additional sum beyond half a harmonic series is bounded by a constant, since $`\sum_{kr\le1} kr/(k+2)`$ is bounded. In the large region the error sum is bounded by a constant since $`\sum_{kr>1}k^{-1}(kr)^{-1/2}`$ is bounded. If $`r=0`$ there is only the small region. This proves the uniform assertion. With $`r`$ bounded away from zero the upper bound is $`(v/(2r))\log T+O_r(1)`$. Separate lists apply this one-question result to each query stream, with at most $`T`$ arrivals in each.

## 3. Why a cleverer process cannot lower the leading local cost

Fix a full-support law $`P_0`$. Let $`P`$ vary in a small open ball within the simplex and choose a smooth prior density there vanishing at the boundary with finite directional Fisher information. We may assume the competing rules have expected total excess at most $`C\log(T+1)`$ throughout the ball, with $`C`$ sufficiently large. A worse sequence already loses the minimax comparison. This restriction is harmless by the upper bounds.

For the history before use $`t`$, include all internal coins if helpful. The number $`N`$ of paid cases before $`t`$ satisfies

```math
 E N\le 2t\sup_P r(P)+O(\sqrt{t\log(T+1)}).
```

Indeed apply [T182](judgment_review.md) to each ready rule then use Cauchy–Schwarz over dates. Free observations of prices and arrivals carry no information about $`P`$. The only increments to the likelihood score are the paid cases. They have conditional mean zero, and hence orthogonal increments, even with adaptive selection.

Fix a question $`a`$ with $`v_a=p_{a,0}(1-p_{a,0})>0`$. Use the constant tangent vector $`h(w)=P_0(w)(Y_a(w)-p_{a,0})`$. The derivative of $`p_a`$ in this direction is $`v_a`$. Fisher information in one observed case along this direction is $`\sum_w h(w)^2/P(w)`$, equal to $`v_a`$ at the center. Let $`I_a`$ denote its supremum on the ball. The probability estimate encoded by the ready rule for $`a`$, given by T182, therefore obeys

```math
 E(q_{t,a}-p_a)^2\ge
 \frac{v_a^2}{J_a+I_a E N}.
```

Here expectations include the prior and $`J_a`$ is its directional information. For completeness, integrate the derivative of the joint density of parameter and history, multiplied by $`q_{t,a}-p_a`$, in direction $`h`$. Integration by parts gives $`v_a`$. Cauchy–Schwarz bounds its square by the product of squared-error risk and expected squared joint score. The prior score and observation scores are orthogonal, giving the displayed inequality. This is the [van Trees argument](https://www.stat.yale.edu/~pollard/Courses/610.fall2014/Handouts/vanTrees.pdf). The same prior supports the separate directional inequalities for all questions.

For dates past $`\log^3(T+1)`$, the extra term in $`E N/t`$ tends uniformly to zero. Sum over these dates with weights $`\mu_a`$, divide by $`\log T`$, and shrink the ball. This gives $`\sum_a\mu_a v_a/(2r(P_0))`$. Constant questions need no bound. Taking one question with a small fixed positive probability and then sending it to zero shows uniform sharpness.

Under restricted access the experiment depends only on the vector of marginal probabilities. Near an interior law on binary vectors these can vary independently in an open box, for example by moving probability mass between the all-zero vector and the individual unit vectors. Use a smooth prior on that box. For coordinate $`a`$ the score accrues only on purchases for $`a`$, each supplying information $`1/(p_a(1-p_a))`$. Expected count is at most $`2t\mu_a\sup r_a+O(\sqrt{t\mu_a\log(T+1)})`$ by T182. The same integration with derivative one gives coefficient $`\mu_a v_a/(2\mu_a r_{a,0})=(1-r_{a,0})/2`$. Summation proves the restricted result.
