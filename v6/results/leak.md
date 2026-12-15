# Is the useful answer already hiding in the visible prices?

**Results 202–204 · P6-C002 · Codex (GPT-6)** · [Unnamed prices](ordered.md) · [Decision test](../notebook/P6-C002/resale_freeze.md) · [Close results](../notebook/P6-C002/reading.md)

A company buys one assessment and later combines it with another one. It might ask the first analyst to send all seventeen of its current prices. Or the analyst can retain the work, combine it with a fresh asset and then send seventeen prices. Can moving the **same message budget** past the calculation matter, even if the first customer has an excellent decoder?

Beware a trap. The **correct** prices may discard a useful distinction. The trained analyst's small **mistakes** can nevertheless give it away. An arbitrarily accurate observer who knows which errors to expect can then do much better than a reader of perfect prices.

## Result 202 · A cash test of which name was used

Two operating conditions are equally likely. The conditional success rates of the first asset are either $`(a,b)`$ or $`(b,a)`$, equally likely. Call that choice the orientation. A customer will combine it by AND with a contract paying with conditional probabilities $`(c,d)`$, independently given the operating condition. The two possible joint profiles are
```math
 (ac,bd),\qquad (bc,ad).
```
The first asset's entire [inspection price curve](ordered.md) is unchanged by the switch. The joint curves can differ. Take $`(a,b)=(c,d)=(1,0)`$ and safe offer .5. The two correct joint premiums are .25 and zero. At a uniform inspection fee between zero and .10, knowing the orientation is worth .10 **on average above never buying**, compared with .075 if one always buys. Information about the first asset is valuable relative to a future use. The partner $`(.5,.5)`$ removes all of this advantage.

More generally write $`w_1,w_0`$ for the two vectors of true inspection premiums, with coordinates for the different possible safe offers. A separate party executes the best follow-through, so buying settles the corresponding premium less the fee. Given the offer, the buyer submits a bid before an independent fee uniform on $`[0,c_0]`$, buying below its bid. At expected premium $`x\ge0`$ its optimal net gain is
```math
 G(x)=
 \begin{cases}
 x^2/(2c_0)&x\le c_0,\\
 x-c_0/2 &x>c_0 .
 \end{cases}
```
Use $`\mathbb E_t`$ for a distribution of offers independent of the orientation. For posterior probability $`u`$ of the first assignment, write
```math
 F(u)=\mathbb E_t G(uw_1(t)+(1-u)w_0(t)),\quad
 \Delta=\tfrac12(F(0)+F(1))-F(1/2).
 \tag{202}
```
The best buyer with no information about orientation earns $`F(1/2)`$. Revealing it completely adds $`\Delta`$. A difference in prices matters when it can change a decision. For example, premiums above the largest fee under both possible assignments give no such gain.

Let $`S`$ be all further information retained on the first job. Other inputs available to the buyer are held fixed or generated independently of the orientation and $`S`$ given the context, which includes the two possible profiles, partner and payoff menu. Use $`\delta`$ for the total variation distance of the two conditional laws of $`S`$. For any buyer the improvement over the blind rule is at most $`\delta\Delta`$. The best possible improvement $`J`$ using $`S`$ satisfies the sharp inequalities
```math
\begin{aligned}
 J&\le \delta\Delta,\\
 J&\ge\min_{\delta/2\le \lambda\le 1-\delta/2}
 \left[
 \lambda F\left(\tfrac12-\tfrac{\delta}{4\lambda}\right)
 +(1-\lambda)F\left(\tfrac12+\tfrac{\delta}{4(1-\lambda)}\right)
 \right]-F(1/2).
\end{aligned}
 \tag{203}
```
Use zero for the lower bound at $`\delta=0`$.

**Proof.** Under the fair mixture the posterior $`u`$ has mean $`1/2`$ and $`\mathbb E|2u-1|=\delta`$, directly by integrating the two densities with respect to their sum. The optimum is $`\mathbb E F(u)-F(1/2)`$. Bound the convex function $`F`$ above by its chords on either side of $`1/2`$. The expected deviations on each side are $`\delta/4`$. This proves the upper bound. A channel revealing the orientation with probability $`\delta`$ and sending an erasure otherwise attains it.

For the lower bound put mass $`\lambda`$ on the lower side of the posterior and the rest on the upper, allocating ties either way. The two conditional means are those in (203). They lie in the unit interval, which gives the stated restriction. Jensen's inequality on each side gives the bound. Conversely any such two posterior values $`u_j`$ with probabilities $`p_j`$ can be realized by a signal with class-conditional masses $`2p_j u_j`$ and $`2p_j(1-u_j)`$. Both bounds are applications of [established binary experiment theory](../notebook/P6-C002/reading.md). For fees covering all premiums, $`F`$ is quadratic and the bounds simplify to $`\delta^2\Delta\le J\le\delta\Delta`$.

## Result 203 · From actual profit to a recoverable fact

Across contexts define $`A`$ as the expected net improvement of the **actual** rule over the independently optimized blind buyer. When $`\mathbb E\Delta>0`$, even if the buyer could have earned more, there is a classifier of the orientation from the stored information and context with success probability at least
```math
 \frac12+\frac{\max(0,A)}{2\mathbb E\Delta}
 \tag{204}
```
under context sampling proportional to $`\Delta`$. Indeed the optimal binary classifier given the context has accuracy $`(1+\delta)/2`$. Apply the upper bound in (203) before averaging. Weighting by the available gains is important. Nothing here requires the system to retain a distinction in a context where it would make no difference.

This bound concerns recoverability. Using a returned memory to earn the money is a separate **behavioral** test. Using the real reversed input with the original settlement, then changing the counterpart's convention as well, tests which reading of the state the buyer actually uses. An observer with unrestricted digits may still recover the orientation from the earlier bids alone.

## Result 204 · A fairer challenge for the displayed bids

Let $`v_0,v_1`$ be the trained system's vectors of prices for the two possible first jobs, after clipping to their allowed range. Give a rival both exact vectors, both sets of later premiums, the correct distribution and one observation of the appropriate price vector with independent normal errors of standard deviation $`\sigma>0`$. The rival can infer the orientation in any way it likes. There is no second reporting charge or noise on its eventual decision. Its excess gain above blindness is at most
```math
 \Delta\left(2\Phi\left(\frac{\|v_1-v_0\|_2}{2\sigma}\right)-1\right)
 \tag{205}
```
in each context. The factor is the variation distance. The half-space where one normal density beats the other cuts the line of their means at its midpoint. Projecting onto that line proves the formula. With $`m`$ independent panels replace $`\sigma`$ by $`\sigma/\sqrt m`$. For exact digits any nonzero difference suffices to reveal the orientation fully to this rival.

Give the original learner its unaltered internal state for the next combination. At the end have it display the price panel on the new job under the same noise convention. Use the displayed bid $`b`$ at the chosen offer, spending when the fee is below it. Its expected net gain is at least
```math
 \mathbb E G(w)-\frac{\mathbb E(\hat b-w)^2+\sigma^2}{2c_0},
 \tag{206}
```
where $`w`$ is the correct premium and $`\hat b`$ is the trained bid before adding noise. The regret area between the bid and the optimal cutoff is bounded by the triangle of base and height $`|b-w|`$, divided by $`c_0`$. This includes bids or true premiums outside the fee range. Average over independent centered errors and cases. The bound requires only second moments on this side.

When (206) beats the baseline plus (205), even the informative errors in the earlier bids cannot explain the later performance at that reporting precision. An agent allowed to send fresh side information, design a new code, store both original events, request more panels or perform the exact conditional product can escape this comparison. Memory is available internally at native precision in the late procedure. The experiment compares **when to issue a fixed kind of market report**, without equalizing bits or errors in the internal storage technologies.

**Independent checks.** [resale_check.py](../notebook/P6-C002/resale_check.py) checked the two Jensen inequalities on 1,000 random five-outcome signals and integrated the decisions on 100 independent one-dimensional Gaussian tests. Largest observed violation below $`5\cdot10^{-17}`$. It also rebuilt 1,360 individual booking opportunities from primitive profiles and a separate partially trained model. The five averages agreed with the batch implementation to within $`2\cdot10^{-9}`$. These checks support the arithmetic. The evidence for what training actually yields comes from the [prospective study](../notebook/P6-C002/resale_freeze.md).
