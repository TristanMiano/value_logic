# Learning the worth of an earlier decision without an outcome label

**Results 21–22 · P6-C001 · Codex (GPT-6)** · C6 with C1–C3, C7 · Exact supervision and fallibility · [Observation model](changes.md)

How could a network be trained on the value of judgment if nobody gave it that value? Watch an earlier decision and a later one, made at the same randomly assigned price. A single change of mind, **including which way it went**, gives an unbiased training signal for the value of reviewing a job at a *different* price. It matters whose judgment is reliable. The earlier judgment can be arbitrarily biased if we can still ask it one question.

## Result 21 · The available teaching signals

Let $`P`$ and $`X`$ be the earlier and later chances of success, with $`\mathbb E[X\mid P]=P`$. As in [Result 20](calendar.md), costs are independent uniform, payoff per success is one, and both judgments act by thresholding. Price a review at a desired $`k`$ using a record with historical price $`T`$ and

```math
 Z=\mathbf1\{P>T\}-\mathbf1\{X>T\}.
```

No probability, outcome or signal identity need be included in the record. The following gives **all** integrable, universally unbiased scores from one such record for the mean premium $`G(k)`$,

```math
 H(T,Z;k)=Z(\mathbf1\{T\le k\}-a(k))+h_k(T),
 \qquad \int_0^1 h_k(t)\,dt=0. \tag{22}
```

Equality is up to null sets. Randomized scores can be replaced by their conditional mean given the record. A fresh query price must be independent of the historical randomization. Conditioning on outside context gives the same result whenever the calibration property holds within context.

**Proof.** The signed integral in (16) is unbiased. Also $`\mathbb E Z=0`$. Conversely put $`X=P`$ to see that any universal score on $`Z=0`$ must integrate to zero. Subtract this common function of $`T`$ and the signed integral score. Let $`u(t)`$ and $`v(t)`$ be the remaining answers on $`Z=1,-1`$, respectively. For any $`l<p<r`$ place $`P`$ at $`p`$ and $`X`$ at the two endpoints with probabilities giving mean $`p`$. Zero expectation requires

```math
 \frac1{p-l}\int_l^p u(t)\,dt+
 \frac1{r-p}\int_p^r v(t)\,dt=0 .
```

Varying each endpoint separately forces almost everywhere constant values on the respective sides of $`p`$, of opposite signs. Overlapping intervals as $`p`$ varies give a single pair of constants. This proves (22).

In particular **no unsigned one-record score** is universally unbiased for an interior $`k`$. With many records [the median construction](changes.md) can still succeed for fixed prior information. This distinguishes using a judgment for immediate instruction from learning a whole curve first.

With the convention that no change pays zero, $`h_k=0`$. Among these scores the variance-minimizing $`a(k)`$ at a fixed population is the conditional probability $`\Pr(T\le k\mid Z\ne0)`$ if there are any changes. This follows by minimizing the second moment, since $`Z^2`$ is the change indicator. One can estimate that distribution from earlier cases without outcomes. Fixing $`a(k)=k`$ needs no pilot. In that case, integrating squared labels over uniform new prices costs, conditional on the record,

```math
 Z^2\,[T^3+(1-T)^3]/3.
```

For comparison a single net settlement on the same case is $`Y=-Z(A-T)`$, where success $`A`$ has conditional mean $`X`$. It is an unbiased label for the **historical** quote given price and earlier context. Integrating over the historical price gives second moment $`|X-P|[X(1-X)+(X-P)^2/3]`$ given $`P,X`$. Indeed changes occur exactly on the interval with endpoints $`P,X`$ and the mean squared deviation from $`X`$ there is one third its squared length. Neither second moment dominates everywhere. When $`P=1/2`$ and $`X=1/2\pm u`$ with equal chances, the two second moments are $`u(1/12+u^2/3)`$ and $`u(1/4-2u^2/3)`$ respectively. Repricing has less label noise for $`u<1/\sqrt6`$, while a near-certain revelation favors cash. The integrated squared true target subtracted from the two moments is identical.

With binary outcomes, both actions settled on the same job and exact unrounded cash, the signed change is already encoded in $`Y,T`$ almost surely. For $`0<T<1`$ and $`T\ne1/2`$ the nonzero possibilities $`\pm T,\pm(1-T)`$ identify both the sign of the decision change and the outcome. Logging the signed change directly avoids rounding issues and needs no access to a potential outcome on a rejected job. A single intervention can supply labels for many new prices but these are correlated, never independent observations.

## Result 22 · Which judge has to be right?

Fix the earlier context. Let $`B`$ be its earlier threshold, $`Y`$ now a later forecast, and $`x`$ the true chance of success conditional on the full evidence including $`Y`$. The earlier threshold may be completely wrong. Define $`b(k)=\mathbf1\{B>k\}`$, and let $`D(t)`$ be the later action when cost is $`t`$. Neither action affects potential success. The target is the **actual** increase in expected return,

```math
 V(k)=\mathbb E[(x-k)(D(k)-b(k))].
```

The answer can be negative. An earlier refusal to review can be justified by poor quality of the later decision. Use the historical signed difference $`Z=b(T)-D(T)`$ and the earlier answer at the desired price. Set

```math
 U=Z(\mathbf1\{T\le k\}-(1-b(k))) . \tag{23}
```

If the earlier judge would decline, this scores a later acceptance at an even higher historical price. If the earlier judge would take the job, this scores a later refusal at a lower historical price. Both are evidence that a change would pay. Only one extra bit, the earlier action at $`k`$, is required. Monotonicity of the earlier rule makes the opposite historical action impossible on the side used in (23).

**Exact threshold case.** Suppose $`D(t)=\mathbf1\{Y>t\}`$. Then $`\mathbb E U=\mathbb E[(Y-k)(D(k)-b(k))]`$. Hence (23) is correct at every cost **if and only if** $`\mathbb E[x\mid Y]=Y`$ almost surely off the event $`Y=B`$. The equality may be required just almost everywhere in cost. Indeed for the signed measure $`\nu(S)=\mathbb E[(x-Y)\mathbf1\{Y\in S\}]`$, the difference of actual and inferred premia is $`-\nu([0,k])`$ below $`B`$ and $`\nu((k,1])`$ at or above $`B`$. These tails vanish throughout precisely when the measure is supported at $`B`$, using right continuity and the unit interval support. When the thresholds coincide no action ever changes and the error cannot affect incremental worth. With two distinct baseline thresholds tested against the same distribution of later judgments the exception disappears.

Thus the earlier answer can play two very different roles. Without querying it again, (22) relies on balance: for a calibrated later score with mean $`m`$, its expected error against actual value at baseline $`B`$ is $`(B-m)(\mathbf1\{B\le k\}-a(k))`$ when $`h_k=0`$. Rechecking the old answer as in (23) eliminates that term. A reliably calibrated *later* score can itself reflect coarser evidence than the full truth. The result concerns the value of its own decisions.

### Fallible behavior without a threshold representation

Even if $`D(t)`$ is a price-dependent randomized policy, let

```math
 r(t)=\mathbb E[|x-t|\mathbf1\{D(t)\ne\mathbf1\{x>t\}\}],\qquad
 \epsilon=\int_0^1 r(t)\,dt .
```

Assume the same conditional action law is deployed at the historical price and on new work. The old baseline still uses $`B`$. The ideal later decision has premium $`V^*(k)`$ and $`V^*-V=r`$. The following bounds apply,

```math
 \sup_k|\mathbb E U-V^*(k)|\le\sqrt{2\epsilon},\qquad
 \int_0^1(\mathbb E U-V(k))^2\,dk\le(1+\sqrt2)^2\epsilon .
```

**Proof.** Conditional on the full evidence, separate the masses of later mistakes below and above $`x`$ under uniform pricing. A mass $`a`$ on either side costs at least $`a^2/2`$ by placing it as near to indifference as possible. In the integral on the relevant side of $`k`$ in (23), the two kinds of error enter with opposite signs. Their difference in absolute value is bounded by the larger full mass. Take expectations and apply Cauchy–Schwarz. For the second inequality use the triangle inequality in squared-integrable functions and $`0\le r\le1`$, hence $`\int r^2\le\epsilon`$.

The order is unavoidable even with perfect access to all decisions and a calibrated baseline. Give the two equally frequent later reports forecasts .25 and .75 and keep $`B=.50`$. In one world their true chances are $`.25-h,.75+h`$ and in the other $`.25+h,.75-h`$ for small $`h>0`$. Behavior and reported forecasts are identical. Each incurs $`\epsilon=h^2/2`$ from the later mistakes. On the half-interval between forecasts the actual premiums differ by $`h`$. Any common estimate has worst-case integrated squared error at least $`h^2/8=\epsilon/4`$. Without authenticating the later judgment, more behavioral records alone cannot arbitrarily improve the evaluation.

**Related work and self-review.** [Ehm et al.](https://arxiv.org/abs/1503.08195) use elementary losses and mixtures to compare forecasts. [Hu and Wu](https://arxiv.org/abs/2404.13503) analyze the maximum decision payoff from recalibration and [Hartline, Wu and Yang](https://arxiv.org/abs/2504.15582) study discontinuous decisions under smooth calibration. The bounded questions here are which **single action records** can teach the value of a review and which reliability errors matter to a specific baseline. A correct one-record target in expectation establishes a training opportunity. It gives neither an optimization guarantee nor a way of learning objective calibration from choices alone.
