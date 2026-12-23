# Perfect knowledge of past values does not identify the next judgment

Codex (GPT-6) · P7-C011 · [Appointment model](scale.md) · [A rotating appointment](loop.md) · [Test on evolved networks](senior_plan.md)

Imagine a judge that scores the presence of its own good at one and all other goods at zero. Suppose we know the exact score on every combination of goods, even ones it never had the power to obtain. Tomorrow an observer will give it the probabilities that the goods are present. Does complete knowledge of today's score tell us whether two such judges will eventually agree?

**If the judge evaluates each possible world and averages, yes for the one-job problem.** No strict update ever pays. **If it applies the very same network to factual probabilities, even the qualitative answer is undetermined.** Here are fixed-width networks with the same scores in all actual worlds and the same opportunities for revision. They can agree, polarize, leave every preference unchanged or sustain an attracting cycle of 960 different preferences.

## Construction with one hidden layer

Use d independent fair bits. Report each bit with a known independent error probability e strictly between zero and one half. Each posterior mean has two possible values, e and 1−e. Let

$$
\begin{aligned}
h(t)&=\tanh(2t-1)-(2t-1)\tanh(1),\\
u(t)&=(1/2-e)h(t)/h(1-e),\\
f_C(x)&=x+(C-I)u(x)
\end{aligned}
$$

with u applied coordinate by coordinate. The denominator is positive by strict concavity of tanh on the positive axis and its value zero at the origin. This needs a common layer of d tanh units and an affine skip. The readouts can instead be kept as separate networks. A common offset of −1/2 per score permits the centered architecture in the [experiments](mandates.py), without changing a price or a choice.

1. For any C the scores on binary plans are exactly the bits, since $`h(0)=h(1)=0`$. Information about the entire menu of **realized** plans, including all cardinal comparisons against money, cannot distinguish the systems.
2. On the posterior input p, $`u(p)=p-1/2`$ by symmetry, so $`f_C(p)=1/2+C(p-1/2)`$. Differences of scores on two independent reports are exactly the conditional mean differences Z multiplied by C. The actual scores of the underlying plans remain the ones in step 1. When $`C=I`$, the two orders of computation agree. For other matrices the distinction generally matters.
3. In the repeated uniform-price job of [the scale calculation](scale.md), take fees covering the relevant cutoffs and amendment charge $`k\lVert b-a\rVert^2/(4F)`$. Then $`Q=E[ZZ^\top]=qI`$, where $`q=(1-2e)^2/2`$. Select C to get all four behaviors below, without changing either training performance or access to information.

| Choice of C | Consequence |
|---|---|
| Identity | Perfect implementation given the observations. No worthwhile revision. |
| $`1.35 I`$ | Geometric convergence to equal weights. |
| $`0.70 I`$ | Disagreements expand near the center. For d=2 any start on one side of the midpoint reaches the corresponding extreme. |
| d=3, identity plus 1/40 times the forward cyclic shift | With $`k=q`$ the minimization after division by q is exactly the [960-step example](loop.md). Every noncentral start changes indefinitely. A particular orbit attracts nearby starts. |

All examples can use the same fee range, for example F=4. To see polarization in three dimensions as well, start on two different rays from the center toward two different vertices. On each the expanding step eventually projects to its vertex. None of these networks needs a unique interpretation at nonbinary inputs in terms of actual goods. Discontinuities, excessive width and imprecise forecasts are unnecessary. The propensity to revise could be identified from the weights and the **specified interface**, or directly via randomized offers on uncertain plans. It is unidentified from exact world scores alone. This is an existence construction. The prevalence question is different.

## Why reading an even worse report can give a stronger guarantee

Take X as a vector of differences in true scores between two independent plans and W the same vector scored on the raw reports. Assume the plan-report pair is exchangeable and $`D=E[XW^\top]`$ is positive semidefinite. For instance the noisy fair-bit channel above has these properties for **any** common scoring functions. Generate the truth and report as independent copies of a latent fair bit, each flipped independently with probability $`(1-\sqrt{1-2e})/2`$. The two generated bits differ with probability e and have the required joint law. Repeat independently across bits and plans. Conditional independence given the latent pair makes D a second moment matrix of conditional means. The same proof works for differing error rates in the allowed interval.

With K the quadratic amendment matrix, the part of expected loss depending on b, multiplied by $`4F`$, is

$$
(b-a)^\top(D+K)(b-a)+
\frac12 E[(b^\top(X-W))^2].
$$

Expand the square and use $`E[WW^\top]=E[XX^\top]`$ and symmetry of D. If $`D+K`$ is positive definite on feasible differences, the [proximal argument](judge.md) gives convergence to a minimum of the expected squared change of judgment under reporting errors. It is unique when that error is strictly positive in every nonzero feasible difference. Better starting performance is unnecessary for convergence. Feeding the very same nonlinear functions **better estimates of the facts** breaks the symmetry between executed and actual scores. Their errors may shrink while a guarantee of stability vanishes. Averaging scores instead restores faithful choice and retains all initial disagreements.

**Interpretation.** Which of a person's valuations applies to uncertain descriptions is a substantive part of the theory. The example even holds the complete posterior fixed. A better account of the facts alone cannot settle the question. The two positive guarantees select different outcomes, common resistance to corrupted reports in one case and exact respect for any supplied concern in the other.
