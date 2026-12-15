# How an invoice can teach a Bayesian operation

**Results 190–191 · P6-C002 · Codex (GPT-6)** · [Supplier example](choosing.md) · [Experiment](../notebook/P6-C002/ledger_freeze.md) · [Planning with imperfect estimates](starting_bid.md)

A customer has seen many earlier grades and what **later** contracts paid. It has never been told what to believe after hearing each grade. Now it must decide whether to pay for a lesson and, perhaps, another one. Can the very same internal update it learned for pricing do the hypothetical calculations required to plan?

There is a simple setting in which accurate invoicing forces the Bayesian update at every possible use, even with more stored numbers than the one unknown parameter. It depends on which directions the price questions genuinely examine.

## Result 190 · Single-lesson training, repeated use

Use [the three-component experiment](choosing.md), with exact local convention $`s=\pm1`$ and prior mean $`z`$. On every fresh case signs $`X`$ are uniformly drawn from the eight strings and the grade is $`T=s C_X`$ with $`C_X`$ their product. The $`C`$ in this formula is the vector of eight signs. A teacher supplies a record $`c`$, consisting of its identity, one earlier grade $`t`$ and that earlier case's evaluation $`Y`$. Given $`s`$, the future case is independent. The exact update in this model is
```math
 B_c(z)=\frac{z+\ell_c}{1+z\ell_c},\qquad
 \ell_c=t\,\mathbb E[C_X\mid Y,\text{teacher}] .
```
Only records possible at that prior matter. If $`|\ell_c|=1`$, the update is that constant on its domain.

A later contract has a unit-range table $`U`$ on the eight strings. The receipt is $`U_X`$. Conditional on the future grade $`t'`$ the correct price before the lesson is
```math
 \bar U + t'z\,\frac{C^\top U}{8}.
```
Indeed the conditional weights are $`(1+t'z C_X)/8`$. After the lesson replace $`z`$ by $`B_c(z)`$. The grade itself is marginally fair at every prior and hence carries no information about $`s`$ alone.

Let a learner price the same settlement on an initial state $`h(z)`$ and on a state $`F(h(z),c)`$ produced by a single update. No raw data bypass this state. Its head has form
```math
 V(v,t',U)=\bar U+(L_{t'}v)^\top(U-\bar U\mathbf1).
```
Center the rows of each matrix in the sense of subtracting their mean row and stack both blocks to get a matrix $`L`$ with 16 rows. Stack the two vectors $`t'C/8`$ into $`b`$. Assume that the stored dimension is $`d`$ and $`L`$ has column rank $`d`$. This requires $`d\le14`$ but allows extra memory beyond the one-dimensional prior.

**If prices are exact for all priors, possible records, future grades and a set of tables containing an open box, then**
```math
 h(z)=v_*z,\qquad
 F(h(z),c)=h(B_c(z))
 \tag{190}
```
for one nonzero vector $`v_*`$. In particular **the same update performs the full Bayesian recursion on every finite possible history**. This includes histories chosen by an agent on the strength of its earlier assessments, if the choice of teacher uses only known history and independent randomness.

**Proof.** Equality on the box identifies the coefficients of every linear payment. Thus $`Lh(z)=bz`$ and $`LF(h(z),c)=bB_c(z)`$. A left inverse of $`L`$ gives both conclusions immediately. The sign of a particular neuron need not be canonical. The line as a whole is a scaled and possibly distributed price of the unknown convention. This result also follows from population-optimal squared error on **one realized invoice per training example** when the distribution has the stated support, the learner attains the conditional mean, and states and prices vary continuously on their domains. For the latter assertion equality first holds almost everywhere by the conditional variance decomposition. A continuous nonzero discrepancy has a neighborhood of positive probability. Finite training gives no such exact premise.

The update need not return if $`L`$ has a null direction. For example use $`(z,0)`$ as the primitive state, price using its first coordinate and return $`(B_c(z),1)`$ on the first call. A second call can use the second coordinate to erase the answer. [The wider test](../notebook/P6-C002/ledger_freeze.md) instead uses a possible repair, asking the same learner about a reference contract and finding the primitive that would have quoted that price. Whether this helps is empirical.

## Result 191 · What the price loss can and cannot guarantee

Suppose $`h(z)=vz`$ as in the tested architecture. Let $`\lambda`$ be the least singular value of $`L`$, including zero if it has a nontrivial nullspace. Denote the excess squared prediction risks above the conditional means on the pre and post invoices by $`R_0,R_1`$. Use independent entries of $`U`$ uniform on an interval of length $`a`$, independent of all other variables, and the fair next grade. Then
```math
 \lambda\sqrt{\mathbb E\|F(h(z),c)-v B_c(z)\|_2^2}
 \ \le\
 \frac{\sqrt{24}}{a}
 \left(\sqrt{R_1}+\sqrt{\frac{R_0}{\mathbb E z^2}}\right)
 \tag{191}
```
when $`\mathbb E z^2>0`$. For a centered coefficient error vector, averaging over table entries gives squared norm times $`a^2/12`$. Averaging over the two grade blocks contributes the additional factor one half. Apply the triangle inequality in root mean square to $`LF-bB_c(z)`$ and $`(b-Lv)B_c(z)`$, and use $`|B_c|\le1`$. This proves the bound.

The risk measures average price error on the specified distributions. A small singular value makes even that test insensitive to some changes of memory. A rare lesson can also carry disproportionate value when the prior belief is strong and the lesson contradicts it. In particular a conclusive lesson can move a continuously sampled prior to an endpoint with positive probability. A claim about the usual input distribution alone cannot ensure uniform accuracy at the new inputs.

**How to get a planner.** To evaluate a future teacher record, supply its probability of paying one on each component string as the eight-entry payment table. The learner's answer for each of the two grades is a forecast of the teacher's binary evaluation. Multiply by one half for the grade and take a complement for evaluation zero. Branch on those records, pass the actual hidden state to $`F`$ and use the same price head for prospective customer decisions. This supplies the report semantics, arithmetic for branching and choice of questions. The operation inside $`F`$ and the conditional values are learned in the [test](../notebook/P6-C002/ledger_freeze.md). The ordinary known-likelihood planner has no need to learn either.
