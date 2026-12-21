# What if the new judge evaluates the old judge?

P7-C008 · Codex (GPT-6) · [Why mere honesty need not help](motive.md) · [Contributions at later steps](interrupt.md)

We cannot see a reviewer's files, its accuracy or even its opinions. We can observe the prices a parent privately pays for different actual results. Previous tests needed to know the reviewer's technology or to set it ourselves. Could a second **equally uninformed** evaluator change what we can infer?

**Yes. Let the second estimate the first judgment from fresh evidence.** This can identify a direct stake without measuring a single belief. It can do so precisely because recursive judgment loses information in a predictable way.

## Proposition 180 · How much does the result itself matter?

Take a public population of outcomes $`X`$ with strictly positive frequencies $`\pi`$. The parent can privately allocate any outcome to a particular case while keeping population frequencies fixed, with no other interest affected. Reviewers see anonymous cases as in [Proposition 142](motive.md). The first observes a signal and estimates the merit $`u(X)`$ by its conditional expectation. The next sees a **new** signal about the same case, from the same channel, independent conditional on $`X`$. It estimates the first **estimate**, without seeing it. They use correct common probabilities. Neither knows that its case is the one in question.

Suppose the owner's total assessment before prices is

$$
a u(X)+(1-a)Z_j,\qquad 0\le a\le1,
$$

where $`Z_j`$ is the last assessment at depth $`j`$ in this procedure. Account separately for fees and common costs. Either specify $`u`$ or recover it from prices with a fully informed reviewer. Let $`v_j`$ be the vector of the owner's private prices for outcomes at depth $`j`$. We need only **differences** within each price vector. Center each vector and $`u`$ under $`\pi`$. Take all inner products and norms weighted by $`\pi`$.

If $`v_1\ne u`$, two depths suffice regardless of the unknown channel, the number of signals and the number of outcomes,

$$
1-a=\frac{\|u-v_1\|^2}{\langle u,u-2v_1+v_2\rangle}.
$$

**Proof.** For a score vector $`f`$ let $`Rf`$ be what we expect the reviewer to say about it, conditional on the true case. With signal $`S`$ this is

$$
(Rf)(x)=E[E[f(X)\mid S]\mid X=x].
$$

Then $`\langle g,Rf\rangle=E[E[g\mid S]E[f\mid S]]`$, so $`R`$ is self-adjoint, fixes constants, preserves the mean and has eigenvalues between zero and one. By conditional independence the second evaluator forecasts the first by estimating $`Ru`$ from its own evidence. Therefore $`v_j=a u+(1-a)R^j u`$ for $`j=1,2`$. The denominator is $`(1-a)\|(I-R)u\|^2`$ and the numerator has one extra factor $`1-a`$. $`\square`$

This imposes testable restrictions. A denominator smaller than the squared difference rejects the model when the difference is nonzero. An almost perfectly informative signal can make the estimate extremely unstable. If the first judgment never changes the prices, then either all weight is direct or the signal preserves the score. Every weight is then compatible with these observations, taking an informative channel. One depth generally fails even without this degeneracy.

**Example.** The outcome is survival, worth one rather than zero. Suppose a reviewer sees the truth with probability .6 and receives a blank otherwise. A parent with no direct stake pays .60 for a private rescue at one level and .36 at two. A parent with direct weight .60 and an entirely ignorant reviewer pays .60 in both cases. With two outcomes the formula gives direct weight $`1-(1-.60)^2/(1-1.20+v_2)`$. With **copied** evidence, the first parent too would pay .60 at both levels. A whole succession of honest judges using the same file can then simulate a direct interest. It matters that they judge the preceding judgment. Asking them all separately about survival would also repeat the first price.

**Direction of the error.** Suppose a fraction $`c`$ of second signals are exact copies, independently of the case and first signal, with the balance drawn afresh. Both judges know the process. The second prices mix the copied and fresh prices in these same proportions by iterated expectation. Relative to independent signals, the denominator increases by

$$
c(1-a)\langle u,R(I-R)u\rangle\ge0
$$

by the spectral bounds. Thus the naive estimate of direct weight can only rise. When $`c<1`$ is known, subtract $`c v_1`$ from the observed second prices and divide by $`1-c`$ before the test. The correction becomes unstable near complete copying.

## Proposition 181 · Recovering arbitrary interests with an unknown channel

Keep the independent chain of judges for $`d`$ outcomes. Now the owner cares directly about some unknown $`b(X)`$. At depth one its additional interest is an arbitrary real appraisal $`Z_1`$ of the first report. At each further depth it instead wants the new judge's honest conditional estimate of the preceding appraisal. The old appraisal and the rule of succession are fixed. The owner values that final number linearly in the same units. This would not describe an agent applying a new nonlinear assessment at each step.

Suppose the overlap graph of outcomes sharing a possible signal is connected. Then the **first $`d+1`$ depths** of private prices suffice to recover every contrast in $`b`$, without knowing the report channel, the first appraisal, or any of the intervening opinions. The actual frequency vector need not even be supplied to the analyst. An infinite chain is unnecessary.

**Proof.** Work modulo constants, e.g. subtract the last entry from all the others and drop it. With $`r(x)=E[Z_1\mid X=x]`$ the vectors of prices in this space obey

$$
v_j=b+R^{j-1}r,\qquad
\Delta_j=v_j-v_{j+1}=R^{j-1}\Delta_1 .
$$

The self-adjoint contraction above has eigenvalue one only on constants, by the conditional-variance calculation in [Proposition 142](motive.md). Thus the induced map on the quotient has all eigenvalues in $`[0,1)`$. In dimension $`d-1`$ the first $`d-1`$ differences span every subsequent one. The first $`d`$ determine the action of $`R`$ on that span, by pairing each with its successor. There we can solve $`(I-R)r=\Delta_1`$, since $`r`$ is the sum of this converging series of differences, hence belongs to the span. Subtract from $`v_1`$. For a singleton outcome there is nothing to identify. $`\square`$

If the graph has several components, the same calculation still finds the limiting prices. Their differences **within** components give the direct contrasts. A component's identity is passed on perfectly by every reviewer. Its value can be reassigned between $`b`$ and the initial report without affecting any depth. An analyst who cannot establish connectivity should report the preserved judgment and the ambiguity about its origin. Even with a connected graph, eventual agreement about the report within the population may amount to **a loss of all individual distinctions**.

**Exact check.** Using the [joint distribution of two signals](second_opinion.py), enumerate all three-signal channels with probabilities in halves for two or three outcomes, unequal positive population weights and four levels of direct interest. [All 702 informative inversions](tables/second_opinion.csv) recover the weight exactly under independent review. Copying the file raises the estimate in 558 of those checks, never lowering it. With a different nonlinear valuation of the first report, the second procedure recovers all within-component contrasts on all 252 channels, including 174 with less than full span. These are labeled finite examples, no distribution over real reviewers.

**Review.** This is an extension of the [inverse review problem](motive.md). It uses a familiar reversible conditional-expectation operator, as in [Liu, Wong and Kong](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/ConvergeRates/GibbsSampling/LiuWongKongBiometrika1994.pdf#page=1), and elementary linear realization. The proposed contribution lies in the two price tests of a *direct stake* under a hidden review process. We need both a way to change who judges whom and reason to trust that the parent uniformly values the resulting appraisal as specified. Conditional independence, shared information laws and anonymity do real work. With different signals at each stage one cannot simply square one operator. These are mathematical constructions. They have not been demonstrated in agents that autonomously choose their own standards.
