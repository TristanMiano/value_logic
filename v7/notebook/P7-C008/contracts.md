# A finite audit of what lies behind demand

P7-C008 · Codex (GPT-6) · [Costly attention](attention.md) · [What the traders learned in the earlier market](../../results/shell_assignment.md)

## Proposition 161 · A sharp test when some choices can be checked

In the model of Proposition 159 suppose we have a finite list of offers. Include all fees in $`b_i`$. Record optimized values $`F_i`$ and actual conditional purchase rates $`r_i`$, with known prior $`p`$. Then **all possible stakes** $`d`$ under arbitrary costly tests with free postprocessing are given by the following linear constraints. Introduce an unknown cost $`c_i`$ for each observed procedure.

$$
\begin{aligned}
0\le c_i &= \langle r_i,d+b_i\rangle_p-F_i,\\
F_j &\ge\max(0,p\cdot(d+b_j)),\\
F_j &\ge \langle r_i,d+b_j\rangle_p-c_i,\\
F_j &\ge \langle\mathbf1-r_i,d+b_j\rangle_p-c_i .
\end{aligned}
$$

Require $`0\le r_i\le1`$ and all ordered pairs $`i,j`$, including identical indices. Necessity follows by comparing with blind choices, other available procedures and their reversals. For sufficiency offer one private experiment per row. In state $`x`$ experiment $`i`$ says yes with probability $`r_{ix}`$. Its cost is $`c_i`$. Allow at most one experiment, or abstention, with no restriction on using the answer. Each deterministic response either follows the signal, inverts it, buys unconditionally or refuses. Mixing them cannot improve the maximum. Thus the proposed observed answers really can be optimal with an appropriate choice among ties. $`\square`$

These tests may be much less elaborate than the agent's actual procedures. No behavioral inference to the details of a particular implementation is being made. If only unconditional rates $`m_i`$ are known, require $`p\cdot r_i=m_i`$ and search also over the $`r_i`$. This remains exact but may involve products of unknowns. It helps if the following experiments can be done first.

## Proposition 162 · Certifying a hidden decision from a few changes of fee

Let $`e_x`$ denote a unit bonus paid only on purchasing in state $`x`$. Measure the optimized value at $`b`$ and $`b\pm h e_x`$ for a known $`h>0`$. For **any** maximizing procedure at $`b`$,

$$
\frac{F(b)-F(b-h e_x)}{h}
\le p_x r_x \le
\frac{F(b+h e_x)-F(b)}{h}.
$$

Keep the same procedure at both new offers to prove the inequalities. Equality of the two measured bounds certifies this coordinate even when the state itself is unobserved. A collection of equalities can turn [Proposition 160](attention.md) into an exact test requiring no conditional observations. If we estimate the values within $`\epsilon`$, increase each error allowance by $`2\epsilon/h`$. With an observed procedure within $`\eta`$ of optimal at $`b`$, add $`\eta/h`$ too. $`\square`$

The values themselves can come from pricing the right to make the corresponding decision against refusal, or from purchase frequencies by [Proposition 157](attention.md). On a finite fee grid monotonicity gives upper and lower sums for each area. Their difference is at most the largest mesh interval since the total drop in demand is at most one. Thus the procedure has an observable failure mode. If the bounds stay far apart or do not include opposite behavior on reversed rebates, one should hesitate to announce a precise motive.

## Proposition 163 · A particularly economical audit with balanced binary tests

There are $`n`$ origins with common law $`p`$. Test $`j`$ returns a sign with conditional mean $`\ell_{jx}`$ at $`x`$, and $`p\cdot\ell_j=0`$. It costs $`c_j`$. At most one test per trade. The buyer may use any free response. The seller knows none of these test parameters. At incentive $`b`$ the demand curve in the common fee $`t`$ goes from 1 to a plateau of height one half and finally 0. Apart from ties its breakpoints are

$$
M(b)\pm W(b),\qquad
M(b)=p\cdot(d+b),\qquad
W(b)=\max\left(0,\max_j\bigl(|\langle\ell_j,d+b\rangle_p|-2c_j\bigr)\right).
$$

The plateau can disappear entirely. It does so precisely when no test would give a strict improvement over a blind decision at the mean price.

**Proof.** The blind choices have values 0 and $`M(b)-t`$. A decision using the sign in one direction or its opposite has value

$$
(M(b)-t \pm \langle\ell_j,d+b\rangle_p)/2-c_j .
$$

All these lines are parallel. Compare the largest with the blind alternatives. $`\square`$

For example, in an ordinary market there can be **no** demand for evidence at *any* fee. Choosing more prices does not help. But increase a bonus favoring some origins until the agent does consult a test. The plateau opens. Its midpoint recovers the mean and its width is a convex function (using the half-width $`W`$). At any active offer, a maximizing oriented test $`\ell`$ supplies a supporting slope $`p_x\ell_x`$ in coordinate $`x`$. Take finite differences as in Proposition 162. If opposite bonuses $`b,-b`$ select opposite orientations of that same test then

$$
\frac{W(b)-W(-b)}2=\langle\ell,d\rangle_p,\qquad
\frac{W(b)+W(-b)}2=\langle\ell,b\rangle_p-2c .
$$

More generally if the certified slopes are opposite the same formulas apply. The two maximizing tests then have the same cost since the cheaper of two equivalent tests can be used on either side. Thus we learn the stakes by differencing, and what it costs to consult them by adding. Neither conditional choices nor observing the private verdicts are necessary.

**A practical diagnostic.** Each fixed bonus is exactly rationalized by a *free* symmetric binary signal with two posterior mean premiums equal to the two breakpoints. With many bonuses the free explanation is much more constrained. If the ordinary plateau vanishes, at the original fee $`M(0)`$ a fixed free signal reveals no variation of the conditional **mean** of $`d`$. Otherwise it would be profitable to act at that fee, clashing with the implied zero surplus. Consequently using that same signal at opposite centered bonuses must give the same value at the mean price. Conditional on the signal, the two excesses are opposites with zero mean, so their positive parts have the same expectation. An asymmetry refutes *every* such fixed free signal, not just a particular estimate of its precision.

**Review.** This is a very specific way for an interest to be present yet never consulted. A change in what can be learned, or in its usefulness for another purpose, may determine whether the existing interest becomes visible. The result about procedures does not distinguish a fact available through a costly lookup from facts requiring genuine calculation. Nor does it exclude a clever program that simply imitates the same demand schedule.

### Refuting a fixed free signal quantitatively

Take bonuses $`b`$ with $`p\cdot b=0`$. For any fixed free signal and any state premium of the same mean $`\mu`$, write $`T(b)`$ for **twice the value** at price $`\mu`$. Then

$$
T(b)=E\left| E[d_X-\mu+b_X\mid \text{signal}] \right|,
\qquad
|T(b)-T(-b)|\le 2T(0).
$$

Use that each conditional advantage has overall mean zero, then the triangle inequality. With balanced tests in Proposition 163 this measured $`T`$ is $`W`$. Therefore the largest absolute error on these three widths of **any** fixed free explanation is at least $`(|W(b)-W(-b)|-2W(0))/4`$ if positive. More generally one can integrate demand above the mean price instead of using widths. This gives a direct comparison to a whole class of rivals. It presumes the common mean, informed maximization after each signal and the same range of prices covering the supports. It does not preclude a fixed free signal plus a costly use of it, an interest in which rule is employed, an agent misunderstanding its offers, or a different model at each offer.
