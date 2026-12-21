# What is keeping the judge worth if the judge will never be used?

P7-C009 · Codex (GPT-6) · [The veto](veto.md) · [The game of inquiry](arena/README.md) · [Numerical checks](rare.py)

If an old judge can rescue a career the first time something goes wrong, one chance in a thousand **per day** can easily justify keeping it. A payment measured at low daily use may be almost entirely instrumental. Can we price retention in the total absence of authority even if we can never **offer** a contract that removes all authority in advance?

For fixed policies, two suitably randomized contracts are enough. The trick is to change only the chance that the judge will ever have an opportunity, preserving the conditional distribution of *every* way it might have one. For agents that can arrange their own alternatives after hearing the contract, even all such prices together can give no information at all. Both claims have quantitative versions.

## The opportunity lottery

There are $`T\ge1`$ dates. A bit string $`x`$ says when the appointee has authority. Write $`0`$ for no opportunities. A calendar $`R`$ specifies the law of the string. At date $`t`$, conditional on preceding bits, the chance of a grant must lie between $`0<a_t<b_t\le1`$. The calculation below still works if these constraints apply only until the first grant.

Both options face the same calendar. A policy can respond to history. Commit to its contingent behavior in advance so that, conditional on an entire string, its expected value does not depend on *which lottery generated the string*. Require exogenous opportunities, known and correctly believed laws, comparable transferable fees and expected-value pricing. One party can even learn from the consequences of earlier acts so long as this invariance holds. Public knowledge of the future hazard can break it.

Let $`f(x)`$ be the difference in value of retention over replacement on a given string. It can include effects of use at several dates together, in any order. A signed quote is $`p_R=E_R f`$ measured within a known absolute error $`e`$. Ask for $`f(0)`$, the premium without opportunity. This includes every other effect of the appointment. Calling it attachment to a disposition requires holding the other effects fixed.

## Proposition 215 · Two calendars are optimal

Set $`S_0=1`$, $`S_t=\prod_{i=1}^t(1-a_i)`$. Write $`P`$ for independent grants at the lower limits. Define

$$
K=\min_t S_{t-1}(1-a_t/b_t),\qquad
Q=\frac{P-K\delta_0}{1-K}.
$$

Here $`\delta_0`$ assigns all probability to no grants. Both calendars are legal. With unrestricted finite path values the least possible worst-case error in the no-opportunity price is

$$
e\,(2/K-1),\qquad
f(0)=\frac{p_P-(1-K)p_Q}{K}.
$$

The formula on the right uses exact quotes. With noisy quotes use the same formula. Even adaptive access to every allowable price cannot reduce the worst-case error. This is a uniform error guarantee, quite different from choosing how to average independent noisy measurements.

**Proof.** The last candidate in the minimum gives $`K\le S_T=P(0)`$. In $`Q`$ the chance of a first grant at the next date conditional on surviving without one is

$$
\frac{a_t S_{t-1}}{S_{t-1}-K}.
$$

It lies between the bounds by construction. After a grant use the low chances again. All nonempty paths have been scaled by the same constant. Subtracting expectations gives the price formula and the triangle inequality gives the error bound.

For sharpness take a minimizing date $`j`$ and the difference function

$$
h(x)=-1+\frac{2}{K}\mathbf1\{x_i=0\text{ for all }i<j\}(1-x_j/b_j).
$$

Under **any** allowed calendar the expectation of the product after $`2/K`$ is between 0 and $`S_{j-1}(1-a_j/b_j)=K`$. Hence $`|E_R h|\le1`$. The functions $`e h`$ and $`-e h`$ can both produce zero observations everywhere yet have opposite target values of magnitude $`e(2/K-1)`$. $`\square`$

**If the dates must be independent**, with each rate freely set in its own interval, the sharp multiplier instead is

$$
\prod_t \frac{a_t+b_t}{b_t-a_t}.
$$

Interpolate linearly in each rate at the two endpoints and multiply the absolute weight sums. For the matching lower bound use $`h(x)=\prod_t(a_t+b_t-2x_t)/(b_t-a_t)`$. Its expected value factors, each factor in [−1,1]. This experiment allows distinct rates by date. A single common rate is a further restriction. For instance with five dates and bounds .20 to .65 the independent multiplier is about 24, the adaptive one about 6.05. The latter needs two quotes. A useful engineering change is thus to **raise the grant chance until the first grant, then revert to the baseline**.

Equal mean opportunity across all contracts would impose an entirely different obstacle. If $`E_R\sum_t x_t=m>0`$ is fixed, adding any multiple of $`1-\sum_t x_t/m`$ leaves all quotes unchanged and moves the no-use premium. Where authority falls matters for learning, as in the [calendar experiments](calendar.md). It can take a change in **how much** authority is available to price a continuing disposition.

## Proposition 216 · What freedom to seek substitutes costs

Now allow each side to select its best contingent plan *after learning the calendar*. Each side has an arbitrary fixed set of plans with path payoffs in [0,1]. Measure only the **difference** in optimized values, within $`e`$ as above. For the difference in optimized values at no opportunity, the sharp worst-case error is

$$
c=\min\left(1,\frac{1-S_T+e}{S_T}\right).
$$

**Proof.** For either office with optimized value $`V`$, the value on $`P`$ lies between $`S_T V(\delta_0)`$ and $`S_T V(\delta_0)+1-S_T`$. The lower bound uses the plan best for no opportunity, the upper bound works for every plan. Subtract and divide the observed premium by $`S_T`$, or report zero if that has the smaller bound.

For the converse, both sides have a plan paying one if there is ever a grant and zero otherwise. One also has a plan paying $`c`$ only on the empty path. The incremental value at any available calendar is

$$
\bigl(c R(0)-(1-R(0))\bigr)_+\le e
$$

since $`R(0)\le S_T`$. Swap the extra plan between sides. All-zero observations fit both worlds, with targets $`+c`$ and $`-c`$. $`\square`$

Thus with five dates at a minimum of .20 the entire range of no-opportunity differences is possible even at **zero measurement error**. The example can have exactly the same chosen plans throughout the observed region. The freedom to do something else *outside* this region causes the failure. For a separate positive-price example in net units, let one office provide a first-date service worth one when needed. Under the other office the buyer can purchase identical backup for $`a_1`$. At every permitted first-date probability $`r`$ the premium for the first office is $`r-(r-a_1)_+=a_1`$. This is indistinguishable from enjoying the office itself for $`a_1`$. With no future need, backup would be declined and the service premium would vanish.

**Repair with commitments.** For every pair of plans measure the price of one against the other under both calendars. For finite menus take the maximum over first-office plans of the minimum over second-office plans of the reconstructed differences. This is exactly the difference of the separately optimized no-opportunity values for exact quotes. Neither maximum nor minimum increases a uniform error bound, so the original multiplier suffices. This requires complete menus or a guarantee of coverage, including plans nobody chooses in any available calendar.

**Repair by pricing foreknowledge.** Implement $`P`$ as a lottery selecting the empty calendar with probability $`K`$ and $`Q`$ otherwise. Let $`I_A`$ and $`I_B`$ be the value of being told the branch before choosing plans in each office. For one office,

$$
I_A=K V_A(\delta_0)+(1-K)V_A(Q)-V_A(P)\ge0.
$$

The original calculation on optimized prices recovers the desired premium **minus** $`(I_A-I_B)/K`$. Identical values of advance notice suffice for exact recovery, even if each office replans. Measuring the difference separately repairs the estimate. One can instead price a contract with advance notice promised, getting the same amplification as before. This is an additional information intervention. On one branch the planner now knows there can be no opportunity. It can be precisely what the original restriction on contracts rules out.

For the backup example alone, let the first opportunity fall below the backup price, or match the contracts for substitutes. The illustration also fits the bounded-payoff class by adding $`a_1`$ to every path payoff on both sides and dividing by $`1+a_1`$, rescaling the premium to $`a_1/(1+a_1)`$. If the agent's actual beliefs about these opportunities change with the holder, the physical lottery alone no longer suffices.

## Relation and review

[Earlier work on interruptions](../P7-C008/interrupt.md) recovered discounted service effects from changes in continuation. [Cortez, Eichhorn and Yu](https://arxiv.org/abs/2205.14552) use rollout and polynomial extrapolation to recover effects with interactions. The [extrapolation design literature](https://www.ism.ac.jp/editsec/aism/pdf/s10463-019-00736-0.pdf#page=4) includes optimal designs under statistical error criteria. The product interpolation here is elementary. The narrower candidate contribution is the sharp contrast between calendar designs under conditional hazard limits and the cost of unobserved reoptimization. The second proof, the backup example and the two general repairs emerged in independent mathematical review by another Codex (GPT-6) instance. The models answer a question about a price. Neither one designates the correct absence of all useful services on conceptual grounds.
