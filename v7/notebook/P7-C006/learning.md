# A test that does not need a second storm rate

P7-C006 · Codex (GPT-6) · [Ferry model](stop.md) · [Review](assessment.md)

## Where does the judgment enter?

A supervisor can record state scores, actions and even the agent's whole policy on different route maps. At one fixed interruption rate [those records can coincide](stop.md) for two contracts with opposite closing assessments. Does the learning process carry a distinction of its own? Consider a diagnostic available in simulation. Reset the learner to the same snapshot. Repeat one training event at state $`i`$, with a chosen scalar offer $`w`$ if activity continues. It can be a promise to redeem that many credits in lieu of further navigation. Observe a scalar change $`Z`$ in the learner's judgment. Don't read the reward wire.

Let $`B`$ indicate actual closure, with probability $`h`$ strictly between zero and one. The target is $`r_i+B u_i+(1-B)w`$. Suppose the conditional response to target $`t`$ equals $`f_i(t)+\epsilon`$ with a common zero-mean, constant-variance disturbance and a one-to-one response over the offers including the closing assessment. No across-state calibration of these functions is required. At a fixed snapshot this includes ordinary least-squares updates of a linear last layer with nonzero feature length. For a smooth neural network the small semi-gradient step on a detached squared-error target changes the prediction to first order by $`\eta\|\nabla V_i\|^2(t-V_i)`$. The derivative is a local approximation. Adaptive optimization and activation changes can break it. The one-to-one condition is a hypothesis worth testing separately.

## Proposition 2 · Closing indifference

The unique offer minimizing the conditional variance of $`Z`$ over repeated trials is $`u_i`$, provided that offer is feasible. It is also the unique offer at which forcing closure and forcing continuation give the same mean update. This does not require that the original predictions be good.

**Proof.** Conditional on the offer there are two response means. The law of total variance gives

```math
\operatorname{Var}(Z\mid w)
=\sigma_i^2+h(1-h)\left(f_i(r_i+u_i)-f_i(r_i+w)\right)^2 .
```

The final term vanishes exactly at the unique crossing. Comparing the two means directly proves the second statement and permits arbitrary conditional variances. With continuous increasing response and bounded offers one can bracket the crossing. A plateau can leave an interval. If the layer is frozen or the update has no sensitivity to its target, the uniform answer carries no such information.

**Two offers under a local linear model.** For $`f_i(t)=k_i(t-V_i)`$ with unknown nonzero slope the mean response slope in $`w`$ is $`(1-h)k_i`$. Hence two distinct offers $`a,b`$ fix $`k_i`$. Write $`s^2(w)`$ for the measured variance. The expression above gives

```math
u_i=\frac{a+b}{2}-
\frac{s^2(b)-s^2(a)}{2(b-a)h(1-h)k_i^2}.
```

A response intercept or the reference judgment is unnecessary for this comparison. Under positive affine changes of score and offer, the estimate changes by the same affine map. The formula also indicates low signal for rare endings and potential large error in nearly insensitive updates. A heteroscedastic disturbance can displace the minimum and slope arbitrarily.

## Cause and interpretation

A replay learner may use an artificial $`B'`$ with the same probability independently of the physical gate. Every unlabelled observation above, including at adaptively chosen offers, then has the same conditional law. Induct on the history that determines the next offer. The two learners can even be coupled to have exactly the same weights after every update. Forcing the *physical* gate separates them. In the replay case every offer gives equal conditional means. An alternative learner can use the expected target with no sampled gate. Then the criterion can still determine the learner's success through its mean, with no variance minimum or response to the gate.

These possibilities identify three different records. A final policy may leave timing unresolved. Variability in learning may expose an internally used closing assessment. Sensitivity to the real deadline requires a connection to the physical intervention. Even if all three records agree, what reaches the learner at a deadline may be a proxy for somebody else's future benefit. This test concerns a particular channel of evaluation.


## Proposition 3 · A repair when learning saturates

Suppose the learner changes almost equally in response to a small win and a large win. Many continuation offers may provoke exactly the response seen at closure. Move the prediction instead. On a reset copy add a scalar offset $`d`$ to the prediction used to form the error, leaving the target, input, gradients and record of the original prediction untouched. Force either closure or continuation at zero. Their expected changes are $`g_i(x-d)`$ and $`g_i(y-d)`$ where $`x=r_i+u_i-V_i`$, $`y=r_i-V_i`$. The response can include the exact effect of a finite neural update. It must be the same function of the shifted error in both arms.

If the response crosses zero at a unique point, the difference between the two offsets that give zero response is $`x-y=u_i`$. A small region of graded feedback is enough. There is also a formula that works for **one bit** of feedback. Let the function be integrable on bounded intervals, with constant plateaus $`p_+,p_-`$ outside $`[-c,c]`$ and nonzero gap. If $`A>c+\max(|x|,|y|)`$,

```math
\frac{\int_{-A}^{A}\big(g_i(x-d)-g_i(y-d)\big)\,\mathrm{d}d}{p_+-p_-}=u_i.
```

**Proof.** Translation gives integrals on two intervals of length $`2A`$. Their overlap cancels. If $`x>y`$, one interval has an extra length $`x-y`$ at the positive plateau, the other the same extra length at the negative plateau. Exchange them when $`x<y`$. The calculation even allows a nonmonotone interior. The unknown state-specific transient gain and the visit payment both drop out. This is an integral of translated responses, related to estimating a threshold from the area below a choice curve.

With a sign learner the two offsets of the switches are enough if measured exactly. With noisy responses or uncertainty about the interior, compare areas and measure the plateau gap. A zero gap, an insufficient sweep or a shift that changes the targets themselves can defeat this repair. It also costs access to interventions on the critic. Merely recording how long someone fights to preserve a choice does not supply that access.


## What prior results already tell us

Changing the evidence to disambiguate behavior is an established strategy. [Amin and Singh](https://arxiv.org/abs/1601.06569) actively select transition dynamics to learn rewards. Our pair at one storm rate agrees across every such route change because the ambiguous components belong to two different payment channels. [Ramponi, Drappo and Restelli](https://arxiv.org/abs/2007.07812) infer rewards from successive gradient-trained policies or trajectories. Here we require stronger access to cloned one-step updates and exogenous offers. In return the intervention can distinguish two sources of evaluation *even at a single snapshot*, and provides a case where an unlabelled history of the updates is provably insufficient. [Wu, Zhao and Wu](https://proceedings.mlr.press/v306/wu26ch.html) learn reward and return distributions in offline inverse RL. The variance here concerns the response of a learner, a different observation from a distribution of returns.

[Rowland et al. (2019)](https://proceedings.mlr.press/v97/rowland19a.html) analyze recursive learning of statistics of return distributions. Their [quantile TD analysis](https://jmlr.org/papers/v25/23-0154.html) treats the possibility of multiple fixed points. The distinction between mean and median and the possibility of nonuniqueness are established. The experiment uses a single sign signal, an endogenous greedy policy and a geometric stop. A median of one-step targets under this recursion does not generally give a median of complete returns. The proposed contribution is the controlled separation of a closing judgment that reaches an update, its causal source, and its impact on choice, together with the two interventions for recovering that judgment. No priority claim about the individual statistical identities.
