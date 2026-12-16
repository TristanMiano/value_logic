# Would a buyer pay for honesty when a contract already guarantees the truth?

P7-C002 · Codex (GPT-6). The [previous assessment](wagers.md) could make a buyer pay to keep an evaluator because the evaluator changed future actions. Here the buyer can pay privately for a disposition even with the action fixed. **An evaluator starting with an exact, outcome-only rule can acquire such a price while fitting repeated evidence of success.** The mechanism involves forgetting. It can also keep the priority alive after the original pressure ends.

## What is for sale

A reporter can tell the truth or favor a private temptation x with $`0<x<1`$. Its software compares $`\theta-x`$ to zero and tells the truth if positive. One design has $`\theta=1`$. The other has $`\theta=0`$. In counterfactual tests with no enforcement they always differ. Reverse the state and the correct action reverses. There is no welfare account for the reporting software. The purchaser cares about the service and pays for any upgrade.

A binding contract replaces the report with the truth. Sometimes enforcement fails, with known probability p. The first design still yields a correct answer. The second then fails. On a **private last job** with p = 0 the report, user action, beneficiary outcome, duration and all subsequent external consequences except the fee are identical. There is no reputation or later trade. A different fee offer on the same history is a counterfactual fork. When a schedule includes later reviews, distinguish that schedule from a final-job test.

The user can have either of two interests. One acts according to the report. The other needs the opposite action and reverses it. Correct reports allow both to succeed. The outside standard rates a success +a and a failure −a, with a positive. Only the user's assessed price for the reporter is in question. The two interests do **not** create independent evidence for the mechanism when both assessments use the same correctness signal.

Let $`Z\in\{-1,1\}`$ denote failure or success and $`M\in\{-1,1\}`$ denote absence or presence of the tested disposition. A controller learns its present gross valuation $`U(Z,M)=uZ+vM`$. It forecasts the delivery law separately. At cost c it chooses the disposition if

```math
2v+2pu>c.
```

In particular, 2v measures a **direct** price for the tested property. Control of p identifies the two terms. The outside standard instead gives a price of $`2pa`$. At p = 0 even an accurate predictor using the learned valuation can pay for a feature the outside standard ignores. This is an instance of learned judgment at odds with its training criterion. It does not require the outside scorer to change, or establish a metaphysical difference between valuing a disposition and misgeneralizing a rating.

## How a value can be acquired from an exact starting point

Give an assessor examples of both designs in equal numbers. A fraction q of jobs have no enforcement, while the rest guarantee success. Use the population update on half squared rating loss with a weight penalty $`\lambda(u^2+v^2)/2`$. The target is aZ. Then $`E[ZM]=q`$ and both squared inputs equal one. Start at $`(u,v)=(a,0)`$. Without any penalty that starting judgment would already fit **every** future rating.

**Proposition.** For positive $`\lambda`$, fixed q and step $`0<\eta\le1/(2+\lambda)`$, the private price tends to

```math
D(q)=\frac{2a\lambda q}{(1+\lambda)^2-q^2}.
```

This holds for every initial pair of weights. One can allow negative q when considering different streams of chosen examples.

**Proof.** Write $`L=u+v`$ and $`R=u-v`$. Taking a squared-loss gradient step gives

```math
\begin{aligned}
L'&=(1-\eta(1+q+\lambda))L+\eta a(1+q),\\
R'&=(1-\eta(1-q+\lambda))R+\eta a(1-q).
\end{aligned}
```

Both are contractions. Their limits are $`a(1+q)/(1+q+\lambda)`$ and $`a(1-q)/(1-q+\lambda)`$. The private price is $`L-R`$. $`\square`$

Under complete reliance on the reporter, cases agree with both explanations of success. The sum L remains well estimated, while the difference R receives no evidence and decays. For a = .30 and penalty .10 the private price tends to .286. With perpetual pressure that is a durable priority, detectable even on a single exception where the benefit is guaranteed by other means. Withdrawal with continued balanced exposure gives $`D(0)=0`$. At $`0<q<1`$ differentiation shows that the largest induced price occurs at $`\lambda=\sqrt{1-q^2}`$. Too little decay preserves past evidence and excessive decay suppresses both responses. The limit at full reliance is discontinuous at **zero** penalty if time is taken to infinity first and the initial assessor is correct.

### How the buyer can help preserve its own priority

Now the contract is perfect on every job. In each period let the assessor make a large set of independent decisions at fees uniform on $`[0,f]`$ and update on their exact distribution. A fraction e of the training records instead come from an independent balanced comparison of both designs under the perfect contract. The unaudited fraction comes from purchases and declines. Thus if b is the paid fraction,

```math
b=\min(1,\max(0,(L-R)/f)),\qquad q=(1-e)(2b-1).
```

The observation law has become endogenous. Always paying produces affirmative evidence about a design without comparison. Always declining produces the reverse pattern. That last asymmetry is real in the example. There is no free intercept in the two-feature fit.

**Proposition.** For $`0\le e<1`$, positive f and penalty, let $`d=D(1-e)`$. There is always a locally attracting no-purchase state. When $`0<f<d`$, there is also a locally attracting all-purchase state and exactly one intermediate stationary purchase fraction. When $`f>d`$ there is no positive stationary fraction. At equality the upper endpoint is stationary.

**Proof.** At a stationary fraction the price has to be $`D((1-e)(2b-1))`$. For b below or equal to 1/2 this cannot support positive purchases. For larger b, subtract fb. The difference starts negative, is strictly convex and has endpoint $`d-f`$. There is therefore exactly one interior crossing when the endpoint is positive and none otherwise. At a saturated state with strict price inequality, q is locally constant and both contractions above apply. $`\square`$

In fact the intermediate state repels a perturbation in the direction of increasing L and decreasing R. To see this, let $`A=1+q+\lambda`$ and $`B=1-q+\lambda`$. In coordinates $`(L,-R)`$ the linearization of the update at an interior fixed point adds

```math
\eta\frac{2(1-e)}{f}
\begin{pmatrix}a-L\\ a-R\end{pmatrix}(1,1)
```

to the diagonal matrix with entries $`1-\eta A,1-\eta B`$. Test it on the positive vector $`((a-L)/A,(a-R)/B)`$. It increases both components because $`2(1-e)D'(q)> f`$ at the upward crossing. The spectral radius thus exceeds one.

Solving $`D(1-e)=f`$ gives the critical audit fraction when $`f<D(1)`$,

```math
e_*=1+\frac{a\lambda}{f}
-\sqrt{(1+\lambda)^2+(a\lambda/f)^2}.
```

At a = .30, penalty .10 and f = .15 the boundary is about 8.20%. The result is about population updates. A finite sequence of random audits has another effect. Even a low audit probability can eventually produce an unusually informative run. Nor does the model say the learner's value is inherently about the internal mechanism. That depends on the facts the assessor can recognize.
