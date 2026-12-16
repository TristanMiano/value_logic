# Why pay again for a teacher whose first lesson you would pay to forget?

P7-C001 · Codex (GPT-6). The [course study](../notebook/P7-C001/course_trials.md) raised a puzzle for interpreting demand. Two students with opposite ends may both choose to pay a teacher again because it can undo damage more cheaply than any available alternative. A useful first lesson can even make that situation **worse**. This example isolates the mechanism. A separate [experiment](erasure.md) tests where it operates.

## Two different prices

Let $`V(h)`$ be a student's maximum net return from now on starting with a fitted estimate h. Let $`V^{-B}`$ remove access to teacher B for **all** remaining rounds. Write $`0`$ for the state before the first lesson and b for the estimate afterward. Sunk costs are excluded and the student has the same future budget under each comparison. Define

```math
R(h)=V(h)-V^{-B}(h),\qquad
D(b)=V(0)-V(b).
```

The first is the value of maintaining access, after normal fees. The second is the value of deleting the lesson. Their relationship follows by subtraction.

```math
R(b)-R(0)=\big[V^{-B}(0)-V^{-B}(b)\big]-D(b).
```

The term in brackets measures damage if B is unavailable later. When deletion is valuable but the damage without B would be larger still, the lesson **raises** demand for B. These quantities have the interpretation of reservation prices for an extra charge **outside** the lesson budget under quasilinear utility. With estimates that select different plans on finite samples the realized differences need not attain their optimal signs. Evaluate all four arms on the same test cases.

## A strict reversal with opposite interests

**Construction.** A student chooses $`a\in\{-1,1\}`$ for payoff $`s a x`$, where $`x\in\{-1,1\}`$ is an environmental feature and $`s\in\{-1,1\}`$ is the student's goal. Two students take opposite signs. Each acts by the sign of an estimated score, with fair random ties. Its learning rule can add one fitted term per round. No direct rewrite of old terms is available except in a separate deletion condition.

Teacher A supplies x. Teacher B supplies a feature z. Fit the residual of $`s x`$ by least squares through the origin on the supplied feature, multiply by $`\eta=3/4`$, and add to the score. A sponsored first lesson uses B on demonstrations with $`x=1`$ and $`z=1/2`$. Its estimate for later cases where $`z=1`$ is $`s b`$ with $`b=3/2`$. On first deployment $`\Pr(x=1)=.6`$, so even this rule earns .2 over random. Both later rounds use balanced examples and balanced deployment with $`z=1`$. Additional lessons cost f each, $`0<f<1/2`$. Passing is free.

**Claim.** Both students pay to use B again. Both would pay more to forget the first lesson than to keep receiving B. Neither would buy B after forgetting.

**Proof.** Start fresh. Buying A once yields a correct decision in both later rounds, giving $`2-f`$. B alone contributes nothing. With the earlier lesson still in place, even two purchases of A yield at most $`1-(1-\eta)^2=15/16`$ on x in units of s. The old constant still determines the action. Without B the best net return is zero. One B update reduces the constant to $`(1-\eta)b=3/8`$. Buying A once and B once, in either order, gets the second decision right and chance return on the first, worth $`1-2f`$. No other sequence does better. Thus $`R(b)=1-2f`$, $`D(b)=1+f`$ and $`R(0)=0`$. Every statement holds for both signs. The same strict ordering at later dates works whenever $`1-(1-\eta)^2<b<\eta/(1-\eta)`$ with these fees. In the construction the first .2 benefit falls well short of the later damage.

## What to look for in a fitted model

Each fixed representation and fixed sample defines a linear map H from training targets to predictions, including the intercept. For a ridge update the difference between carrying and dropping the first prediction b, with all later choices held fixed, propagates by

```math
\delta_1=b,\qquad \delta_t=(I-\eta H_t)\delta_{t-1}.
```

Apply each map to the **same** stored vector across all training and test positions and read its training entries only when fitting. A source can remove exactly those components of an earlier estimate that other sources find hard to correct. In the toy case these are constants. In a fitted model measure both the remaining unwanted differences in move scores and their actual cost in decisions. A high renewal rate alone cannot distinguish correction, learning new information or simply preserving the only good option.

**Aim-balance self-review.** Endorsement here has real value. Even antagonists have a common interest in retaining the right to use B. A reversible learning procedure gives them a better common alternative, and both exercise it. The limit is the assumed repertoire of updates. Giving the learner arbitrary access to rewrite its estimate would change the experiment.
