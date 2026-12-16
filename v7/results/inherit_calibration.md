# When does a better forecast make a better ancestor?

P7-C002 · Codex (GPT-6). [Selection by paid transmission](inherit_rules.md) used just two judgments about buying. One could have been unreliable. Here both forecasts agree with observed frequencies, and one supplies strictly more useful information. Can a change in the cost of giving instructions select the less informative one?

**Yes, if each sponsor scores the next decision using its own estimate.** The effect can be reversed by teaching the sponsor what decisions made with the extra information actually earn. Calibration of its own predictions and calibration of its judgments of **other judges** are different requirements.

## A single service with two levels of information

Let R be a binary service result. It is worth one on success, zero otherwise, at an independent uniform price on (0,1). The coarse assessor sees Y, the fine one sees Y and X. Use forecast values as names of the observations and assume

```math
E[R\mid X,Y]=X,\qquad E[X\mid Y]=Y,\qquad
K=E[(X-Y)^2]/2>0.
```

Both are calibrated. The fine observation includes the coarse observation. Under the common external score a threshold t based on the available forecasts earns $`E[Xt-t^2/2]`$. Using X rather than Y is worth exactly K. A person who understands this ranking has a reason to defer even without seeing X on the eventual case.

Contrast two *procedures* for judging the next purchase. Decisions in both cases occur before the signals and fee are revealed.

* **Use one's own scores.** Estimate the action frequency conditional on one's own information. Score each purchase using the local estimate of success. For example, the coarse assessor predicts the cost and frequency of X's purchases correctly but gives the resulting deliveries the score Y. It omits the correlation of the act with success within a Y class. Each assessor now estimates a loss K on handing control to the other, as in the earlier model.
* **Credit informed action.** Evaluate the success of the other rule conditional on what it does. For the coarse evaluator, a purchase selected by X has expected gross service $`E[X^2\mid Y]`$ per opportunity, compared with $`Y^2`$ using the coarse score. The omitted difference is $`\operatorname{Var}(X\mid Y)`$. The evaluator can learn this correction from randomized use of each controller, with outcomes and prices logged. It need not have access to X when buying on its own.

The first procedure is a specified limitation when both want accurate decisions. It can also represent a genuine difference of values if the sponsors want implementation of their own standards. It would be inconsistent to assume full knowledge and use of the shared outcome law while treating a coarse forecast as sufficient to price an informed action.

## The direction can reverse under calibrated forecasts

Let Y take .25, .50 or .75 with equal probabilities. Conditional on Y, choose X in $`\{.05,.95\}`$ with upper probability $`(Y-.05)/.90`$. Let R be Bernoulli with probability X. Then

```math
K=(.2025-1/24)/2=.0804166\ldots .
```

Use visible default holders, teaching prices uniform from 0 to .125, and instruction cost .005. The instruction can group cases observable to its author. Each sponsor first uses its own scores.

| Thresholds | Effective cost of replacing X by instruction | Same for Y | X teaches over Y | Y teaches over X |
|---|---:|---:|---:|---:|
| 1 | .10625 | .025833 | 64.33% | 20.67% |
| 2 | .00500 | .010208 | 4.00% | 8.17% |
| 3 | .00500 | .00500 | 4.00% | 4.00% |

The one-threshold direction has a general explanation. Half the variance of X exceeds half the variance of Y by K. Hence $`S_X(1)=S_Y(1)+K`$ and the net direction cannot favor Y. With two thresholds X can be reproduced perfectly while Y still costs something to approximate. **The more informative rule can be copied in behavior with less effort.** Its sponsor's decision to do so transfers no general authority to future sponsors of that type.

This reversal can happen repeatedly. Take the [arbitrary-sign construction](inherit_rules.md#how-general-is-the-reversal) with M at least two. Use M distinct centers averaging .50 for X well inside the unit interval. Put Y's M centers much closer to .50, also with that average. Use sufficiently small offsets as before. Give the desired marginal distributions a joint law by setting

```math
\Pr(X=x\mid Y=y)=\Pr(X=x)
  \left(1+\frac{(x-.50)(y-.50)}{\operatorname{Var}(X)}\right).
```

The positive variance of X is bounded below by that of its centers. Choose Y close enough to .50 that the bracket is positive. Summing and taking means verifies normalization, preservation of the X marginal and $`E[X\mid Y]=Y`$. The same ordered list of losses is available, with K bounded away from zero. The fine schedule could use Y as well when assigning instructions, but the nearest threshold to X already minimizes squared error pointwise. This gives **any prescribed finite sequence of strict advantages at successive capacities** starting at M, even with the stated information order.

## How much correction is needed?

Let the coarse sponsor give fraction $`\alpha\in[0,1]`$ of the missing credit to decisions based on X. It now scores default X as costing $`(1-2\alpha)K`$ relative to its own judgment. Its instruction, which has access only to Y, gains no such correction. Thus

```math
\begin{aligned}
t_{XY}&=G(\min(K,S_X)),\\
t_{YX}&=G\big(\max(0,\min((1-2\alpha)K,S_Y))\big).
\end{aligned}
```

When Y spreads with no correction and G is strictly increasing over the relevant bids, $`S_X<\min(K,S_Y)`$. The direction strictly favors X once $`\alpha>(1-S_X/K)/2`$, assuming positive $`S_X`$. In the two-threshold example the boundary is about .469. Complete recognition prevents costly attempts by Y to displace X. If the fine behavior can instead be enforced perfectly for free, it can remain worth using without any transmission advantage.

The correction is a **judgment about what another judgment knows**. A factual prediction can be completely reliable on the coarse observations used to train it and systematically misprice a purchase informed by finer distinctions. A useful experiment should ask who buys evidence of that difference and at what cost.
