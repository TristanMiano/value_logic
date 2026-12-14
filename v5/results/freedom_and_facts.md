# How much can agents disagree about ends when they have to recover the same fact?

**T328–329 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Costly inquiry](stop_review.md) · [Counting the compatible ends](counting_ends.md) · [What another fee reveals](raising_prices.md)

A reviewer graded a set of proposals. An office can read the grade, see which pair of similar proposals contains the case, then inspect the proposal itself. Each office has **its own set of proposals it wants to fund**. On some cases the identical evidence would lead different offices to opposite final decisions if everything were free. Can they nevertheless be compelled to learn the same thing about the earlier judgment? How much of this conflict of ends survives observing their choices?

In an example below, a single funding decision from **each** office, without the price or any record of inquiry, must disclose at least **9% of the grade variance** at 93.75% competence. The offices can still disagree about fully informed action on half of all cases. Over $`2^{244}`$ different goals would produce precisely the same optimal decisions on 320 cases. Even conditional on how often the grade agrees with each goal, fewer than one goal in 200 would do so under the uniform count.

## The institution

A random case has a private earlier grade $`Y=-1,+1`$ with equal probabilities. In each grade there are $`n`$ known pairs of cases, all $`4n`$ cases equally likely. A goal is **any** assignment of $`z_i\in\{0,1\}`$ to cases. It describes which projects are worth funding at a price strictly between zero and one if the project were identified. The price $`t`$ is uniform on $`[0,1]`$, independent and known to the office before inquiry. Funding earns $`z_i-t`$ and declining earns zero. The office can stop at any point. To inspect further it must pay, in order,

1. $`d`$ to see the earlier grade,
2. $`f`$ to see which pair in that grade,
3. $`c_j`$ to identify the case in pair $`j`$.

Use the same fee schedule in both grades for the count. There is no payment for agreement, naming the grade, estimating a probability or sharing goals. This is an assumed physical information hierarchy. The grade exists and is accessible, in contrast to asking how an entirely new category originates. Offices know how their own values relate to these cases. Competence is measured by expected net earnings, including investigation costs.

## T328 · Which goals give this public behavior?

Consider the following proposed optimal rule for a given $`0<b<1/2`$. Fund below $`b`$, decline above $`1-b`$, and in between buy the grade and fund exactly when it is positive. The optimal conditional funding rates by case would be $`b`$ on low and $`1-b`$ on high. Write

```math
 p=b-2d,\qquad k=2np,\qquad
 w_j=\min(c_j,b/2),\qquad \theta=p(1-b)-f .
```

Assume $`0<p<1/2`$ and $`k`$ integral. **Among all binary goals**, the following two conditions are necessary and sufficient for the rule to be optimal. They are also necessary and sufficient for its case-indexed rates to be optimal.

* Exactly $`k`$ cases in each grade dissent from the grade, meaning worth funding in low or not worth funding in high.
* Separately in each grade, the mixed pairs $`M`$ containing one dissenter each satisfy $`\sum_{j\in M}w_j\ge n\theta`$.

There is a simple reason that it matters **where the exceptions fall**. Concentrate them in whole pairs and buying the pair name can overturn the earlier grade cheaply. Scatter them and one must also pay for the identity. The offices can assign worth to very different projects while reaching exactly the same practical judgment about when it is worth consulting the reviewer.

**Proof.** If the rates are optimal, the deterministic event at almost every price is the upper level set of those rates by [T311](cost_of_a_question.md). Implementing the middle event requires the grade and buying only that grade attains its minimum cost. The outside intervals use constants. Comparing the three payoff lines at the two switches forces mean worth $`p`$ on low and $`1-p`$ on high. In particular the prior mean is $`1/2`$. Alternatively vary either switch in the proposed rule.

Check at price $`b`$. For low, if the pair were known, a pair with zero, one or two valuable cases gives optimal earnings $`0,(1-b)/2-w_j,1-b`$, respectively. On a mixed pair choose between funding without further inspection and paying to identify the case. Thus opening the pairs in low pays $`p(1-b)-\sum_{j\in M}w_j/n-f`$ over declining. This proves necessity, with strict violations profitable on a price interval by continuity. Reflect for high at $`1-b`$.

For sufficiency, the value of further inquiry over declining decreases with price, and over funding increases with price. Thus in the middle band neither grade calls for more inspection. At the low endpoint the best continuation after buying the grade ties funding immediately. At any lower price the advantage over immediate funding can only decrease, even with all later options. Reflect at the upper endpoint. This proves optimality and the rates statement. ∎

## T329 · Exactly what one action from each office reveals

Let $`g=1-2b`$ and let $`W=g^2/8`$ be the optimal improvement over no inspection. The latter follows by integrating the two triangles of advantage over constant action on the middle band. Take any number of offices with any of the compatible goals. Each may use an arbitrary inquiry and randomization policy, even aiming to hide the grade. Require each separately to earn at least $`W-\epsilon`$ over blank advice, $`0\le\epsilon\le W`$.

The greatest fraction of grade variance that **one common reader** can guarantee from an office's unpriced funding decision $`A`$ is

```math
 \left(g-\sqrt{8\epsilon}\right)^2
   =g^2\left(1-\sqrt{\epsilon/W}\right)^2 .
```

Indeed by [T311–314](stop_review.md), the conditional funding rates differ in root mean square from $`1/2+gY/2`$ by at most $`\sqrt{2\epsilon}`$. Thus $`E[Y(2A-1)]\ge g-\sqrt{8\epsilon}`$. Predict this lower coefficient times $`2A-1`$. For sharpness narrow the middle band symmetrically to width $`g-\sqrt{8\epsilon}`$, doing no other research. The lost triangles cost precisely $`\epsilon`$. The action is balanced and its posterior mean equals this forecast, bounding even the best reader tailored to that rule.

With independent price and action coins the office's grade decision is the only route to case-dependent behavior. More directly, for fixed coins and price the two sides must act identically if they never buy the grade. Therefore the purchase probability is at least $`g-\sqrt{8\epsilon}`$, also attained. Each office must access the **actual grade** that often. They need not buy it on the same cases. Nothing about an aggregate floor forces the guarantee for a particular office.

### A joint boundary on disagreement and learning

Any two compatible binary goals disagree on at most $`2p=1-g-4d`$ of all fully informed choices. With equal last fees and a nonempty class this is attainable. Take $`k`$ mixed pairs per grade and let the two offices choose opposite dissenters in each. The inequality for the mixed pairs remains true since their number is maximal. The same construction works with heterogeneous fees by choosing the $`k`$ largest weights. Thus larger forced recovery at the top ($`g^2`$) constrains the **diameter**, even when many ways of differing remain. At fixed $`d`$ this is the exact count-distance tradeoff for this binary payoff model as $`p`$ varies on its grid. Changing the payoff convention can undo the conclusion. The [student with opposite tickets](acquired_work.md) can agree on valuable work and disagree everywhere about success.

**Example.** Take $`n=80,p=1/4,d=.025,f=.13,c_j=.10`$. Then $`b=.30,g=.40,W=.02`$. At $`\epsilon=.00125`$ the lower correlation is .30, giving 9% recovery and requiring reading the earlier grade on at least 30% of cases. Full performance gives 16%. The maximum final disagreement is 50%. The [count and threshold changes](counting_ends.md) show that this is a very large but selective set of goals.

**Two controls.** With random grades independent of the goals and the same mean worth in each grade, the proposed strict band of grade-only action is impossible. With both orientations allowed and the office identity hidden, equal mixtures of opposite orientations can defeat a common rule for reading the grade from action, even if every office knows it perfectly on the middle band. The common positive orientation here is a consequence of the specified behavior and a requirement on future offices. Diversity in which *members* to fund determines how useful the coarser judgment remains. It cannot substitute for an agreed meaning of the action.
