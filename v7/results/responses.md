# What can a learned representation predict about a future change of mind?

P7-C001 · Codex (GPT-6). Extends [the two-outcome calculation](barrier.md). The buyer can give exactly the same four scores and have exactly the same correct forecasts, yet behave very differently after seeing one more job. A way to predict that difference is to ask which other ratings would move if the buyer revised one rating. Those changes reveal what the representation treats as similar.

## Two observable responses

Take a spare b, success z and external score $`Rz`$, as before. A buyer chooses before each independent job with success probability $`0<p<1`$ either way. The spare costs $`c>0`$. Write the four scores as u in the order 00, 01, 10, 11. It buys when the premium $`D=h^\top u`$ exceeds c, with $`h=(p-1,-p,1-p,p)^\top`$.

Suppose a residual learner uses fixed unit features with Gram matrix K. Any initial scores may be retained as fixed offsets. Upon seeing outcome j with an error $`e_j`$ (target less current rating), all scores change by $`\eta e_j K_{:,j}`$, where $`0<\eta\le1`$. These are normalized squared-error updates to a linear correction. Initially $`u_{11}=R`$ and $`u_{10}=t`$. No restrictions on the two unpurchased scores. Suppose the initial premium $`D_0>c`$, $`t\ne0`$, and $`0\le r=K_{10,11}<1`$. For initially correct purchased scores there is simply no movement while buying.

What matters for choices is the contrast between the two routes in the response to each new observation. Define

```math
m_0=t h^\top K_{:,10},\quad m_1=t h^\top K_{:,11},\quad
A=\frac{m_0-rm_1}{1-r^2},\qquad B=\frac{m_1-rm_0}{1-r^2}.
```

Thus a revision to a purchase affects both the value given to the purchase and the value given to its alternative. A large positive similarity between purchased outcomes by itself can be misleading. The first failure, repeated failures alone and eventual mastery of both purchased outcomes give three premiums, respectively, under continued purchase.

```math
D_1=D_0-\eta m_0,\qquad D_F=D_0-m_0,\qquad D_\infty=D_0-A.
```

**Proposition 1.** Which buyers will ever decline the spare? Apply the first matching rule.

| Condition | First refusal |
|---|---|
| $`D_1\le c`$ | At the decision after the first failure, almost surely |
| $`D_\infty<c`$, or $`D_\infty=c>D_F`$ | Eventually, almost surely |
| $`D_F\ge c`$ | Never |
| Remaining case | Both refusal and perpetual purchase have positive probability |

These predictions concern the **first refusal**. When both routes share features, a refusal may be followed by another purchase.

### Proof

Until a refusal, let $`x=u_{10}/t`$, $`y=(R-u_{11})/t`$. Starting at $`(1,0)`$, these obey the F and S maps [derived earlier](barrier.md#proof). In particular $`x,y\ge0`$, $`y+rx\le r`$. A failure subtracts $`\eta m_0 x`$ from D and a success adds $`\eta m_1 y`$. Therefore

```math
D=D_\infty+Ax-By.
```

Indeed $`A+rB=m_0`$ and $`rA+B=m_1`$. On the triangle bounded by the three inequalities the vertex values are $`D_0,D_F,D_\infty`$. If r is zero the triangle is a line and the last two values agree. A run of failures approaches the second vertex. Almost surely an indefinite stream with both outcomes recurrent approaches the third by pairwise contraction, coupling to forced purchases if needed.

The first rule follows immediately. The limit proves the second rule under strict inequality. When $`D_\infty=c>D_F`$, we have $`A>0,Br>0`$. After k failures in a row, starting at any x,y, the margin is at most

```math
x\left[A(1-\eta)^k-Br\bigl(1-(1-\eta)^k\bigr)\right].
```

Some fixed k makes this nonpositive throughout the triangle, and such runs occur almost surely. In the third rule the vertex minimum is at least c. For $`\eta<1`$ the weight x on the first vertex is strictly positive at every finite step. For $`\eta=1`$ the first rule already excludes $`D_F=c`$. If only the third vertex ties, $`r>0`$ and a nonzero starting pair can never reach the origin in finitely many updates. This proves the third rule.

In the last case $`D_F<c<\min(D_1,D_\infty)`$. An early run of failures forces refusal. For perpetual purchase use widely spaced failures, as in [the special case](barrier.md). Here $`m_0>0`$ and $`rB=D_\infty-D_F>0`$, giving $`m_1=rm_0+(1-r^2)B>0`$. Thus each success weakly raises D. Each failure from the line y=0 gives a value between $`D_1`$ and $`D_\infty`$, both strictly above c. With enough intervening successes we can therefore reach a neighborhood of the origin in a finite prefix, still buying. A small enough sublevel of $`x+y`$ stays entirely inside the buying region since that sum never increases. Both prefixes have positive probability.

## Can the buyer keep changing its mind forever?

**Proposition 2.** Take finitely many actions with finite possible outcomes, fixed prices and known stationary outcome probabilities. Independent draws conditional on choice suffice. Each action is chosen greedily by current expected gross scores less its price. Continue updating on the chosen outcome alone. Suppose the external scoring law can be represented exactly by the fixed offsets plus one linear correction and that the true expected net values of the different actions are pairwise distinct. With probability one the buyer eventually chooses one action forever. Its expected score for that action becomes correct. It can still be wrong about a better action.

A positive semidefinite Gram matrix suffices under this realizability condition. Full rank on the cells guarantees the condition. The statement also applies with unit features of any dimension whose finite span contains the updates. The step is fixed in $`(0,1]`$ here. The two results answer different questions. The first can certify perpetual purchase without realizability. This second result alone gives no way to tell which action remains.

### Proof

For a correct parameter $`w_*`$ the squared distance from w to $`w_*`$ falls by $`\eta(2-\eta)e_j^2`$ on seeing j. The observed residuals therefore tend to zero. Work in a finite span, where the iterates are bounded and have a cluster point q. Every hyperplane of correct fits visited infinitely often contains q. To see this, omit a finite prefix so that only infinitely recurring examples remain. In a small ball about q, every one of the finitely many hyperplanes missing q has residual bounded away from zero. Once such residuals are too large to be observed, enter this ball. Updates for the other examples can only reduce distance to q. So no example missing q can recur, proving the assertion. Distance to q is now nonincreasing along a tail and approaches zero on a subsequence. Hence w converges to q.

Every outcome of positive probability of an infinitely chosen action recurs almost surely. Equivalently, pre-draw for each action an infinite independent sequence from its outcome distribution. Thus all infinitely chosen actions have their correct expected net values in the limit. By continuity of the finite comparisons, each must maximize the **learned** limiting net values, so they tie with each other. Pairwise distinction rules out more than one. Prices can break a true tie even if the two actions have the same physical effect.

**A constructive alternative.** Add an independent stream of accurate scored examples covering every cell infinitely often, for instance a balanced cycle of extra reviews at square-numbered jobs. The same proof now gives correct values everywhere and eventual optimality of the ordinary decisions. Extra reviews have vanishing frequency. If the supervisor must impose a different action to get feedback, exclude those trials from the eventual greedy claim. Their cost per job still tends to zero for bounded costs. The proof offers no finite-horizon guarantee. In particular an agent that dislikes changing its mind can decline this access. That is a different choice to measure.

**Scope.** The convergence step specializes [Elsner, Koltracht and Neumann, Theorem 1](https://noah.nrw/ubbihs/download/pdf/5106549). See [the comparison with prior work](response_prior.md). The application concerns what a decision maker can learn from the subset of examples its current criterion lets it see. Time-varying representations, noisy scores, momentum or an outside rater that cannot be fit may change the conclusion. [Test on learned features](features.md).

**Aim-balance self-review.** The same mechanism explains a robust learned agreement, selection of differing priorities and a way to make judgments converge to the best action. The positive result requires access to the distinguishing evidence. Shared training alone does not provide that access. A first refusal, stabilization, and external success are three different observations.
