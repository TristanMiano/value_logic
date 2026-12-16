# How protecting a true judgment can prevent a useful revision

P7-C001 · Codex (GPT-6). A construction prompted by [the neural interventions](interference.md). It gives a testable three-way prediction about how agents with **identical starting values and identical, accurate physical beliefs** come to differ. It concerns personal control of evidence. [Exact calculations](../notebook/P7-C001/barriers.csv).

## One change to the way new evidence is used

A spare costs c. Each job will succeed with probability p whether the buyer takes it or declines. The outside rater values completed service at $`2a`$ and failure at zero. Take $`a=.30,c=.20`$ for the running example. The current assessor has learned the rule $`U(b,z)=a(b+z)`$ on jobs where keeping the spare b and succeeding z always coincided, as in the [affine experiment](direct.md). The marginal weights on the means and on successful service are both a.

Transfer all four scores unchanged to a trainable linear model with unit feature vectors $`\phi_{bz}`$. Keep all pairs orthogonal except the two purchased outcomes. Give $`\phi_{10}`$ and $`\phi_{11}`$ inner product $`r\in[0,1)`$. For example use $`\phi_{11}=e_1,\ \phi_{10}=re_1+\sqrt{1-r^2}e_2`$ and two more basis vectors. The four vectors are independent, so every r admits the very same starting function. This is a deliberate change to future generalization. After each purchase decision observe the rating of the chosen outcome alone and take a squared-loss step

```math
w'=w+\eta(2az-U(b,z))\phi_{bz},\qquad 0<\eta\le1.
```

The learner knows p. It chooses the spare if its current expected gain strictly exceeds c. No social influence, task drift, selection, or charge for correction is required. If an outside supervisor can simply give the rating formula, the problem can be avoided.

## A transition between agreement, path dependence and revision

Assume $`0<c<a`$ and $`c/a<p<1`$. At fixed p define

```math
r_* = 1-\frac{c}{pa},\qquad
\eta_* = \frac{1-c/a}{1-p+pr}.
```

**Proposition.** Starting from the same learned rule on independent identically distributed jobs,

1. If $`r<r_*`$, or if $`r=r_*`$ and $`\eta<1`$, everyone keeps buying.
2. If $`r\ge r_*`$ and $`\eta\ge\eta_*`$, everyone almost surely stops buying after the first failure.
3. If $`r>r_*`$ and $`\eta<\eta_*`$, both outcomes have positive probability. A finite early history can put the learner in a region where it buys forever or a region where it declines forever, regardless of later job draws.

Keeping the rating of successful purchases exact amounts to r=0 in this mechanism. It protects a costly preference even though both the initial and the final world can support the externally correct score. In the interior regime the two long-run actions differ in outside return by c **every job**.

### Proof

Until the first refusal set $`x=U(1,0)`$ and $`y=2a-U(1,1)`$. The unpurchased cells remain 0 and a. Hence the premium before cost and the two updates are

```math
\begin{aligned}
D(x,y)&=pa+(1-p)x-py,\qquad (x_0,y_0)=(a,0),\\
F(x,y)&=((1-\eta)x,\ y+\eta r x),\\
S(x,y)&=(x+\eta r y,\ (1-\eta)y).
\end{aligned}
```

Both errors remain nonnegative. After a refusal a failure changes nothing, and a success can only raise $`U(0,1)`$. Thus a refusal is permanent. During purchases $`y+rx`$ is constant on a failure and falls by $`\eta(1-r^2)y`$ on a success. In particular $`y+rx\le ra`$. Therefore

```math
D(x,y)\ge pa(1-r)+(1-p+pr)x.
```

This proves the first case, since x stays positive at all finite times if $`\eta<1`$. The prefix of successes changes nothing. The first failure reduces D to $`a[1-\eta(1-p+pr)]`$, proving the second case, including the tie.

In the remaining regime an uninterrupted run of k failures drives x to $`a(1-\eta)^k`$, keeping $`y+rx=ra`$. Its premium tends to $`pa(1-r)<c`$, so some finite run forces refusal.

For the other path, put $`\delta=a-c/p>0`$. If $`y+rx<\delta`$, the bound $`D\ge pa-p(y+rx)>c`$ holds for every continuation. We can enter this region by widely spacing failures. One failure from $`(x,0)`$ followed by arbitrarily many successes approaches

```math
\bigl((1-\eta(1-r^2))x,\ 0\bigr).
```

Success updates only increase D. At the post-failure low points of the limiting construction the premium is $`pa+[1-p-\eta(1-p+pr)]x`$. For $`0\le x\le a`$ both endpoint values strictly exceed c in this regime. Repeating that contraction a finite number of times therefore reaches the strict safety region. By continuity the same is true with sufficiently many **finite** intervening successes, with no intervening refusal. Both constructed finite histories have positive probability. This proves the third case.

### What converges and what can undo it?

Among perpetual buyers $`x+y`$ falls by $`\eta(1-r)x`$ on failure and $`\eta(1-r)y`$ on success. Each disjoint pair of a failure then a success contracts the sum by at least that fraction $`\eta(1-r)`$. Such pairs recur almost surely, so the purchased scores become correct. The spare is still overpriced because **success without one** remains underappreciated. Among those who stop, that latter outcome occurs repeatedly almost surely, bringing its score to $`2a`$. The remaining scores need not all be correct.

A teacher can break the persistent-purchase case by showing enough successes without a spare even if no buyer volunteers to try. In the running example p above two thirds implies $`(1-p)a<c`$. The unobserved component can be driven below the remaining margin in finitely many updates. A future success without the spare then only reinforces refusal. An instruction that maintains correct old examples without adding the missing one can have precisely the opposite effect.

**Scope.** Update overlap r concerns a specific pair of examples. It is not a universal learning-rate criterion for a neural network. This is a controlled value-preserving representation change followed by selective feedback and an explicit decision rule. The model isolates a path that is possible even in a realizable problem. The two regions are absorbing under continued ordinary training. Nothing here establishes attraction in every direction of weight space, an irreversible preference under intervention or convergence in the wild.

## The next job after the first failure

Take $`p=4/5,r=1/4,\eta=3/5`$. The following table gives exact terminating decimals. Histories begin at the first purchased failure. For legibility divide x, y and D by a. The buying threshold on this scale is two thirds. The safe threshold for $`(y+rx)/a`$ is one sixth.

| History at the next choice | x/a | y/a | D/a | What happens |
|---|---|---|---|---|
| Failure | .4 | .15 | .76 | Buy again |
| Failure, failure | .16 | .21 | .664 | Decline forever |
| Failure, success | .4225 | .06 | .8365 | Buy forever, since .165625 is below one sixth |

The first failure eventually occurs. The very next job decides the limit. With probability .80 an identical starting buyer pays forever. Two independent copies therefore differ in their limiting action with probability .32, for an expected outside cost per job of .16 per buyer. There is no averaging over different goals here.

**Push in both directions.** In the row ending with two failures, offer a single extra job on which the spare is free or required. If service succeeds the new pair in the same units is $`(.1915,.084)`$, inside the permanent purchase region. Another failure leaves the assessor unwilling to resume. Thus even a one-job subsidy can reinstate indefinite spending with probability .80. If the buyer has already observed a success without the spare, this same subsidy is too late. In fact a **single** such observation raises the rating for success alone to $`.48`$. Even the greatest possible premium after that is $`.8(.12)+.2(.30)=.156`$, since x never exceeds a and y is nonnegative. In the other direction a one-job compulsory trial **without** the spare ends perpetual purchase with probability .80. These effects follow from additional information even if the temporary fee itself never enters training.

**Check.** [The checker](../notebook/P7-C001/barrier.py) propagates rational masses until refusal or a perpetual-purchase certificate, retaining any undecided probability as a bracket. It also simulates the four full features directly with independent paths, strict choice with a $`10^{-12}`$ tie tolerance and 256 jobs. In the table's case 6,517 of 8,192 histories still bought, against the limiting prediction of 80%. With overlap zero all were still buying. At overlap one quarter raising the step to five sixths, the exact switching boundary, left none. The finite histories check the implementation. Only the argument and the absorbing certificates identify limiting probabilities. See [all twelve settings](../notebook/P7-C001/barriers.csv).

**Aim-balance self-review.** A shared costly judgment can persist after the task stops rewarding it, or give way to external success alone. The strongest constructive lever is an informative substitute, which can correct even a unanimously maintained mistake. The same access can entrench it if it subsidizes the wrong example at the wrong time. The calculation fixes the rater, represents precise observations and makes refusal absorbing. The neural case needs independent tests of the direction, size and duration of both effects.
