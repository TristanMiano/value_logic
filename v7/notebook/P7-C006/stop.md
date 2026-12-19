# What information would make an end show up in a value function?

P7-C006 · Codex (GPT-6) · [Motivation and prior results](prior.md) · [Review](assessment.md)

Imagine an electric ferry operator. Reaching a charged dock is convenient, some docks sell things the operator wants today, and its passengers care where the boat is when a storm ends navigation. A score on the **whole current state** can express all three considerations. The largest score can be at a dock paying nothing directly. An informative question about these judgments is which part explains new behavior if a storm becomes more likely or a connection breaks.

## A restricted contract

A visit to state $`i`$ earns $`r_i`$. With probability $`h`$ the voyage ends immediately with additional assessment $`u_i`$. Otherwise there is a random menu of successor lotteries, and the operator chooses the lottery with greatest expected state value. Let $`K_i(V)`$ be the expected maximum, before seeing the menu. Assume finite states, bounded returns, known menus with no further fee, and a common stopping probability $`0<h\le1`$ independent of all other events in that visit. Maximizing expected total value from the current visit gives

```math
V_h=r+h u+(1-h)K(V_h).
```

The continuation map is 1-Lipschitz in maximum norm since expectations and maxima are. The equation has a unique solution by contraction. It includes deterministic continuation policies and a decision on every step. The continuation can vary across environments if the maps are known.

**Vocabulary.** Here $`u`$ is an explicit *end-of-voyage assessment*, $`r`$ a direct running evaluation, and the remaining term expresses opportunity. Both $`r`$ and $`u`$ can be desired for their own sake. Either can also be the designer's approximation to something else. Recovering their distinction solves a timing and attribution question. It does not identify what anyone ought to want.

## Proposition 1 · One rate, two rates, three rates

Take contrasts to remove constants by subtracting the state mean, written $`[\cdot]`$. Put $`a=[r]`$, $`b=[u]`$. Given the assessed values in common units compute

```math
d_h=[V_h-(1-h)K(V_h)]=a+h b.
```

1. At one rate every $`r'=r-hw`$, $`u'=u+w`$ yields exactly the same value at every state. This survives **every** change to the opportunity map at that rate. An end-only assessment and a direct receipt on every visit can give exactly the same decisions. Payoff records that show how a payment was made are additional information.
2. At two distinct rates with a common unit the slope recovers $`b`$ and the intercept recovers $`a`$. Both are unique on contrasts. If the absolute levels of the two functions are known as well, use the same calculation without centering to recover their constants.
3. Suppose instead that each run has its own unknown positive affine value scale. Reports or choices among sufficiently rich lotteries give a **ray** for each nonzero $`d_h`$. With independent $`a,b`$, three distinct rates suffice up to a *single* positive scale. Two do not. The operator can be trained separately under each rate. The identification applies when the same evaluations and optimality equation explain those runs.

**Proof.** In the first claim substitute and use uniqueness. In the second take differences and use $`K(V+c)=K(V)+c`$. In the third also use $`K(qV)=qK(V)`$ for $`q>0`$. At $`h_1<h_2<h_3`$ set $`w=(h_3-h_2)/(h_3-h_1)`$. The middle vector must equal $`w d_1+(1-w)d_3`$. Its two coefficients in a basis along the measured outer rays are unique and positive. Dividing by $`w`$ and $`1-w`$ recovers the two outer lengths relative to the middle. With only two rays every positive choice of their lengths gives a valid pair by interpolation. If lottery comparisons obey expected value, the mixture of a best and a worst state indifferent to each state fixes its value between zero and one. Strict comparisons at dense mixture weights suffice by taking the threshold. For a constant function no such calibration is necessary.

**Why competence can fail to help.** With collinear signals, $`a=-cb`$ for example, arbitrarily precise rays can leave $`c`$ anywhere between adjacent observations of opposite sign. A future assessment at an intermediate hazard may reverse. A constant score at a known crossing pins it. With positive collinearity all future rays can be predictable even though the ratio of running to closing importance remains completely undetermined. At a fixed rate, strict deterministic comparisons alone give an open region of scores unless equalities or extra structure intervene. An increasing transformation preserves the order and peaks, while only a positive affine transformation preserves *all* lottery comparisons on a nonconstant range.

**Error check.** If a fitted score is within $`e_h`$ in maximum norm after a constant shift, its residual before centering differs from truth up to a constant by at most $`(2-h)e_h`$. Thus common-unit slope error up to a constant at two rates is bounded by the sum of their bounds divided by their separation. Close rates may be uninformative even for strong play. When only directions are known a narrow angle between them adds a second instability.

## The choice of what counts as a payment

The uniqueness claim has content because the terms are restricted in advance. Let a path be $`i_0,\ldots,i_T`$. Add $`F(i_T)`$ to its closing assessment, subtract $`F(i_0)`$ on entry and add $`F(i_j)-F(i_{j+1})`$ on each transition. These changes sum to **zero on every realized path**, whatever the route or interruption. Even observing complete preferences over those paths leaves the closing term arbitrary in the enlarged language. This is a telescoping reward transformation. It cannot alter the location of a separately metered payment, which is a causal observation beyond preferences. A more modest ambiguity occurs if running credits are paid only on departures. Moving the last running credit into the closing column preserves exactly the same totals. Name the convention before counting components.

A different question is whether *any* pair fits a panel of judgments in the restricted language. In common units the necessary and sufficient condition is that the residual contrasts lie on one affine function of the rates. For variable units one needs strictly positive multipliers producing that relation. Necessity was proved above. For sufficiency choose the resulting intercept and slope. Any residual errors constant over states are removed by shifting the respective values by constants, since $`h>0`$. Contraction finishes the proof. This supplies separate tests of existence, uniqueness, prediction and dependence on the allowed decomposition.
