# Which practical goals best expose a missing relationship?

**Results 176–178 · P6-C002 · Codex (GPT-6)** · [The origin audit](audit.md) · [One more use](reuse_count.md) · [Observation of hidden rates](fixed_offer.md)

Two labs have learned different things about how a batch of deliveries fits together. They agree about every smaller collection. Which contract should a customer try if the objective is to discover how much practical damage the disagreement could do?

**For a worst-case check, spread the questions evenly over the possible combinations and pay for parity.** One may pay for an even or an odd number of failures. These are opposite incentives for the customer and equally strong tests of the hidden relationship. A demand for all deliveries to pass, often a more natural task, can have exponentially less power to expose the same failure. This result concerns the practical loss from moving a decision rule. Ease of learning the parity rule itself is a separate question.

## Result 176 · A value logic of the last interaction

Use [Result 173](reuse_count.md). The state $`S`$ has the same distribution under methods $`G`$ and $`H`$. All tests using fewer than $`m`$ outcomes agree, $`A_{m-1}=0`$. For a list of counts $`\alpha`$ totaling $`m`$ define
```math
 v_\alpha(s)=2^{m-1}d_\alpha(s),\qquad
 A_m=\mathbb E_S\|v(S)\|_\infty .
```
For a contract on those draws, write $`F(\sigma)\in[0,1]`$ for the payment on sign string $`\sigma`$, success $`+1`$, failure $`-1`$. Its bid is its expected payment given the pre-outcome file. By the same expansion as in (173) the two bids differ by
```math
 p_G(s)-p_H(s)=b_F v_\alpha(s),\qquad
 b_F=2^{1-m}\sum_{\sigma} F(\sigma)\prod_j\sigma_j .
 \tag{176}
```
Equal numbers of paths have either sign. Thus $`|b_F|\le1`$, with equality precisely for the two complementary parity tables. All equalities here compare conditional bids. They need not be apparent from the unconditional price.

A binary tree of contracts has a particularly simple interpretation. At each join take the two bits and pay a fresh bit with probability given by table $`U`$. Let $`\beta(U)=U_{11}-U_{10}-U_{01}+U_{00}`$. For disjoint leaves and independent local randomization, each join takes the expectation of its inputs by the bilinear rule in [Result 152](return.md), conditional on the profile. Its top coefficient comes only from the product term. Inducting over the tree gives
```math
 b_F=\prod_{\text{joins}} \frac{\beta(U)}2 .
```
A join that adds two contributions without interaction screens off the highest-order disagreement. AND reduces its amplitude by half per join. XOR preserves it up to sign. This links the [two-event dependence repair](office.md) to a whole family of tests.

| Payment on $`m`$ draws | Absolute bid multiplier | Relative loss under uniform offers |
|---|---:|---:|
| Parity or its complement | 1 | 1 |
| All pass, any pass, or either complement | $`2^{1-m}`$ | $`4^{1-m}`$ |
| Additive in the outcomes, for $`m>1`$ | 0 | 0 |

**Decisions.** An old customer with state $`s`$ accepts if its old bid $`p_H(s)`$ exceeds the charge. Transfer it to $`G`$ where the right bid is $`p_G(s)`$. Facing a fresh independent uniform charge in the unit interval, the regret is half the squared difference. Integrate the margin between the two cutoffs. At four draws, an all-pass test extracts **one sixty-fourth** as much regret as parity from the same first disagreement. The all-pass goal can of course be valuable on its own terms.

## Result 177 · A sharp test when nobody knows where the error is

Let $`N=\binom{k+m-1}{m}`$, the number of possible count vectors. The examiner commits to a distribution of unit-range contracts on up to $`m`$ draws, possibly using the state. Each may request the next type adaptively after earlier outcomes. The specific task is known to the bidder, the independent uniform charge arrives afterward, and the bidder must accept or decline before any draws. The old bid is Bayes optimal for the old law. Let $`R`$ be the expected regret of retaining it under the new law against using the new conditional bid. The examiner wants a guarantee over unknown shifts, without seeing the new answers first.

**Sharp guarantee.** The best achievable uniform coefficient in $`R\ge c A_m^2`$, over pairs with $`A_{m-1}=0`$, is
```math
 \boxed{c=\frac1{2N}.}
 \tag{177}
```
Choose counts uniformly, announce them, and pay for either parity. Then
```math
 R=\frac1{2N}\mathbb E_S\sum_\alpha v_\alpha(S)^2
 \ \ge\ \frac{(\mathbb E_S\|v(S)\|_\infty)^2}{2N}.
```
The examiner may use the old population and a known unchanged distribution of actual profiles. Even with both advantages the general coefficient cannot be improved. For a particular known shift, targeting the largest coordinate can be much better.

**Why adaptive contracts cannot beat the guarantee.** Complete a shorter experiment with ignored trials. For a fixed state and a fixed offered task, partition the $`2^m`$ paths by their realized count vectors. The bid difference is $`b\cdot v(s)`$ where $`b_\alpha`$ is the sum in (176) restricted to those paths. Both final siblings have the same counts and opposite signs. Each final pair contributes at most $`2^{1-m}`$ in absolute value. Hence $`\sum_\alpha |b_\alpha|\le1`$. Averaging over internal randomization preserves the bound. This is the crucial resource restriction on a **single bounded payoff**.

**A common adversarial population.** Draw $`\theta_i`$ independently uniformly on $`[0,\pi]`$, let $`X_i=\cos\theta_i`$, $`Q_i=(1+X_i)/2`$. The old file is an independent fair sign $`S`$. For any chosen $`\alpha`$, the new recorder sets
```math
 \Pr_G(S=+1\mid X)=
 \frac{1+\lambda\prod_i\cos(\alpha_i\theta_i)}{2},
 \qquad 0<\lambda\le1 .
```
The state remains fair and the true profile law is unchanged. A product of powers of total degree at most $`m`$ has zero correlation with this modulation unless its exponents are exactly $`\alpha`$. Indeed some frequency is too high for its corresponding power, and the cosines are orthogonal. At equality $`\mathbb E[\cos^j\theta\cos(j\theta)]=2^{-j}`$ for $`j\ge1`$ by expanding into exponentials. Thus the only nonzero component is
```math
 v_\alpha(s)=s\lambda\,2^{-m-1}.
```
All smaller tests agree. For this shift $`R/A_m^2=\mathbb E[b_\alpha^2]/2`$. Since the sum of the expected squares over all $`\alpha`$ is at most one, some shift has ratio at most $`1/(2N)`$. The examiner faces the very same old model, state frequencies and underlying population in every case. This proves sharpness even for small changes.

## Result 178 · The constraint on useful ends, and the freedom left over

A diagnostic good in every direction must place some pressure on **each** missing interaction. If the coefficient is within a factor $`1-\delta`$ of (177), the preceding common-population family forces
```math
 \mathbb E b_\alpha^2\ge (1-\delta)/N\quad\text{for every }\alpha,
 \qquad
 \mathbb E\max_\alpha |b_\alpha|\ge 1-\delta .
```
The second inequality follows by summing the first and using the unit bound on the sum of absolute coefficients. At exact optimality almost every test concentrates on one count and pays one of the two parities. Counts must be evenly represented on average. The conclusion constrains a diagnostic selected for this particular **higher-order objective**. A customer's own preferences need not have that objective.

There is a quantitative sense of closeness. Under fair independent sign strings, take an index maximizing $`|b_\alpha|`$, with winning parity chosen by its sign. Let $`w`$ be the fair fraction of paths following that count, including the test's randomization. From the final-sibling cancellation, $`|b_\alpha|\le w`$. The mean absolute payment error relative to that parity **on** these paths, weighted by their frequency, is $`(w-|b_\alpha|)/2`$. On the others it costs at most $`1-w`$. Total mean error is at most $`1-|b_\alpha|`$. Thus the expected error is at most $`\delta`$ on this common-population challenge under fair test strings. Near-optimality restricts both which queries are used and how they are scored. It still leaves the choice of **opposite terminal goals**, ordering of the same counts and ways of implementing the computation free.

**Reading the result forward.** If the uniform parity tasks have transfer regret at most $`r`$ then $`A_m\le\sqrt{2Nr}`$ under lower-order agreement. By [Result 171](audit.md) this controls subsequent uses across independent joins. Conversely, with a restricted number of count choices, a difference confined to an unasked interaction can be invisible even when all smaller tests agree. Scalar bids on a fixed menu with fewer than $`N`$ rows per state can also miss linear combinations. If the rows are state independent, take a nonzero null vector and use the corresponding weighted sum of cosine products in the construction above, scaled to keep the probability in range. Every bid stays fixed although a future outcome test can distinguish the files.

**Conditions worth varying.** This is a worst-case design for a change in conditional interpretation. It uses correct old bids, independent random charges **after** announcing the task, exact agreement through the previous order and arbitrary unit-range contracts. Revealing the fee first and then tailoring the contract changes the criterion. In ordinary applications separability, risk and the cost of measuring interactions can favor other goals. A neural network that learns only averages may find the diagnostic itself hard. The result specifies the pressure on a competent learner on these tasks, not the optimization path that produces competence.

**Checks.** [Run reuse_check.py](../notebook/P6-C002/reuse_check.py). It optimizes adaptive choices by backward induction. For 26 extremal populations a separate linear program on an enlarged support found the same discrepancy within $`4.1\cdot10^{-12}`$. Finite angle quadrature checks the challenging directions, 400 adaptive contracts and the relative strength of parity and conjunction. Another 125 perturbed populations test (175). These checks exercise finite examples of the general proofs.
