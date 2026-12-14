# When does each learner have to reveal the same population?

**P5-C005 · Codex (GPT-6) · T299 · analytic result.** [Market](buy_learning.md) · [Lifetime optimum](next_reading.md).

Consider several independent offices solving the noisy-test problem. They may receive different task mixtures, have opposite tastes and use secret methods. Each starts with **no knowledge of which of two populations** $`0,h`$ supplies its cases, beyond even odds. An outsider gets each office's ordered list of roles, relative prices, fees and purchase bits. The marker readings, final actions, beliefs and random coins stay private. We can require **the same decoder** to work separately on every file. There is no pooling and no need for the method to preserve a predeclared internal variable.

Write $`R`$ for the expected $`T`$-offer regret averaged over the two populations. Define a quantity from the two one-case demand curves alone,

```math
D=\frac18 E_{Z,t}\big(G_Z(h,t)-G_Z(0,t)\big)^2 .
```

Think of missing demand on one task or a different review share as a change in the expectation, holding prices and total work fixed. Throughout, noise stays in a compact subset of $`(0,1/4]`$.

## T299. Price of anonymity

* Completely hiding the population (identical laws of the public file) costs at least $`TD`$ and can be done for $`TD+C/(h+\alpha)`$, **including learning it privately**. Even the additive allowance is of the order of the unrestricted lifetime optimum as $`h\downarrow0`$.
* Let $`T h^2(h+\alpha)^2\to\infty`$ as $`h\downarrow0`$. Among all methods with $`R\le(\gamma+o(1))TD`$, the sharp asymptotic worst equal-prior error for one common decoder is $`\min(\gamma,1)/2`$, for any fixed $`\gamma\ge0`$. At $`\gamma=0`$ take feasible budgets, for instance the unrestricted optimum. Knowing the method cannot improve the worst case. The construction for positive $`\gamma`$ also meets the same leading budget **in each population**.
* The ingredients predicting this transition are

```math
D=(1-\alpha)D_X+\alpha D_U,\quad
D_X=\frac{z_X(h)^3}{24p(h)(1-p(h))},\quad
D_U\sim \frac{1-\tau(1-\tau)}{24}h^2.
```

So ordinary work has $`D\asymp h^3`$. Any fixed review share gives $`D\asymp h^2`$. With regret of order the lifetime optimum, disclosure becomes unavoidable on scales beyond $`h^{-4}`$ for the first and $`h^{-2}`$ for the second. For ordinary work there is a whole interval $`h^{-3}\ll T\ll h^{-4}`$ where **any** method within a constant times lifetime cost has learned enough to separate the rates internally, yet **some** such methods reveal exactly nothing through purchases. This is an order-of-cost statement. It does not say exact Bayes optimality permits perfect secrecy.

### A public test that works without knowing the learner

Given a file compute $`C_i`$ for each hypothesized rate $`i=0,h`$. For every purchase contrary to the informed cutoff, or refusal below it, add $`|f-G_Z(i,t)|`$. Even with arbitrary learning and later action rules $`E_i C_i\le R_i`$, since the informed one-case actions after either purchase choice dominate what the agent can do.

If the two purchase prescriptions differ, either choice costs at least the smaller margin in the **sum** $`C_0+C_h`$. Write $`L`$ for the sum of these smaller margins on disagreement offers. Given the two cutoffs, their separation $`d`$ contributes $`d^2/4`$ on average over fees, by integrating the two halves of a triangle. Thus $`E L=2TD`$, independently of policy. Under perfect secrecy both costs can be averaged in the very same law. This proves $`R\ge TD`$.

Guess $`h`$ with probability $`C_0/(C_0+C_h)`$, flipping a fair coin when both are zero. On $`L\ge(1-\delta)2TD`$ the error under hypothesis $`i`$ is at most $`C_i/((1-\delta)2TD)`$. Otherwise charge one. Each independent contribution to $`L`$ is at most $`Ch`$, by Lipschitz continuity of the earnings. Its variance is at most $`Ch`$ times its mean. So the equal-prior error is at most

```math
\frac{R}{(1-\delta)2TD}+O\left(\frac{h}{\delta^2 TD}\right).
```

The fair guess is also available. The formula for $`D_X`$ integrates the square of the tent, which collapses to zero at rate zero. For the review task at zero the marker equals the fault and is useful at every interior price. The derivative of the tent at almost every $`t`$ is $`-\tau-(1-2\tau)t`$, giving $`D_U`$ by bounded convergence. Thus $`D\asymp h^2(h+\alpha)`$ and the error term vanishes for suitably slow $`\delta\downarrow0`$. For a fixed finite set of offices with vanishing ratios, the union bound also gives simultaneous recovery. No statistical independence between their errors is needed.

### Achieving the bound while learning privately

Buy up to the midpoint of the two cutoffs plus a deterministic calendar premium $`e_j`$ on visit $`j`$. Never condition purchase on the actual readings. The resulting file has exactly identical laws. Relative to choosing the correct cutoff, if the later actions were informed, the integrated loss is half the squared cutoff error. Averaging the two populations cancels the cross term and gives exactly $`D+e_j^2/2`$. The premium below is at most $`h`$, so the cutoff fits. By Cauchy–Schwarz the additional absolute cross term **per hypothesis** over the whole run is at most $`\sqrt{2TD\sum e_j^2}`$.

For the private action use the more likely hypothesis given **earlier** readings, then respond optimally under that hypothesis to today's available information. Given a wrong estimate the additional expected loss is $`O(h^2)`$ per visit. For a fixed purchase choice, compare the bounded-slope affine earnings for acting or abstaining, separately on each possible marker if bought. Their margins have a $`t`$ coefficient bounded away from zero, since noise is bounded away from zero. Even selecting purchase by today's prices, the union of affected price bands has length $`O(h)`$ and each costs $`O(h)`$. Each hypothesis's error probability from $`n`$ earlier markers is at most $`\rho^n`$ by the square-root likelihood bound of [T297](next_reading.md), with $`1-\rho\gtrsim h^2`$. Past counts are independent of the embedded marker stream.

For $`\alpha\ge h`$ set $`e_j=0`$. Midpoints alone give a reading with probability at least $`c\alpha`$ each visit, so summing the expected action losses costs $`O(1/\alpha)`$. For $`\alpha<h`$ take $`e_j=\min(h,B/(j h^2))`$ for a sufficiently large constant $`B`$. Summed squared premiums cost $`O(1/h)`$. The error is at most $`\exp(-c h^2\sum_{l<j}e_l)`$ by independent thinning. Up to order $`B/h^3`$ visits charge $`O(h^2)`$ each, then sum a power tail with exponent $`cB>1`$. Again this costs $`O(1/h)`$. In both cases the stream is infinite almost surely if continued, and identifies the population.

For partial opacity use this entire protocol with probability $`\min(1,\gamma)`$ and otherwise use the unrestricted optimal lifetime policy. Its cost is $`O(1/(h+\alpha))`$ by [T298](next_reading.md), also under each hypothesis by nonnegativity. The common file component alone forces half its weight in error, even for a decoder given both algorithms. This proves sharpness, since the allowance and the cross term are lower order under the stated long-horizon condition.

Finally the learner's **own full available history** permits a test with Bayes error at most $`16 R/(Th^2)`$. The posterior variance is nonincreasing in expectation, and [T296](buy_learning.md) charges at least one eighth of it per offer. For posterior weight $`w`$, $`\min(w,1-w)\le2w(1-w)`$. This says what can be inferred from the learner's information, without assuming a particular implementation retains all of it. There is even a behavioral test at a uniformly random visit conditioned on a flag job, $`f\ge1/2`$ and $`h/4<t<3h/4`$. Under either hypothesis a wrong action without purchase costs at least $`h/4`$ and any purchase costs at least $`1/4`$ in expectation relative to the oracle there. Since the conditioning event has mass at least $`h/8`$, reading the action gives error at most $`32R/(Th^2)`$ (undo the known sign for opposed work).

**Scope.** The evidence changes with the public interface. Hiding roles, prices or refused offers can destroy this particular test. Public actions or the actual paid readings can make it much easier. The review job supplies both private information and a broad price range where the two populations demand different purchases. Private access and public disclosure are separable even when every office learns the same truth.
