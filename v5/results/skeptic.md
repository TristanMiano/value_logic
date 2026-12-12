# How little can a skeptic spend while retaining the capacity to learn?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C7. [Buying on one bit](reversals.md) · [Finite comparisons](receipt_test.md) · [Lost opportunities](revision_receipts.md)

A skeptical office thinks there is nothing to learn from a vendor. How much must it risk, over its entire life, to take a rival possibility seriously? A [finite comparison](receipt_test.md) gives the question force. For one weak service and few cheap offers, the original learner gives up **17 units** of surplus over a period in which the entire opportunity is worth **0.75**.

The sharp answer depends on what purchasing occasions cost. With a continuous supply of offers down to zero, **any positive lifetime allowance, however small, suffices for the best worst-case learning order at all horizons**. The constants depend on the allowance. There is a further necessity. Every rule that eventually succeeds on each informative service must keep buying forever in the very world where it is always wasting money. Giving each consultation even a small irreducible charge separates those two conclusions.

## What a budget covers

Use the calibrated, stationary, one-bit [advice experiment](reversals.md). At cost $`s`$ the expected gain $`G(s)`$ has peak $`g`$. Its average probability of changing the dispatch under a random trial equals $`g`$. The fee distribution is $`(2f)^\alpha`$ on $`[0,1/2]`$. A null service has $`g=0`$, hence no gain and no decision changes. The office can spend $`B`$ **before evidence of usefulness**, including the first consultation that changes a dispatch. Then it can open a regular account and learn as in [Theorem 19](reversals.md). This cap protects every path without a change and the full initial trial period on every other path. It makes no promise to finance later purchases or keep realized income above a baseline. In particular a weak service can still be very expensive after its first change.

Let $`M(T)`$ be the unconstrained minimax order of Theorem 19, using $`\log(eT)`$ for logarithms. For a scale $`h\ge1`$ define the trial cost

```math
C_T(h)=h^{-1/\alpha}\bigl(1+\log(T/h)\bigr),
\qquad 1\le h\le T.
```

Let $`H(T,B)`$ be the least such $`h`$ with $`C_T(h)\le B`$, setting it to $`T`$ when none exists.

**Theorem 23.** With $`T`$ and the budget given, the optimal worst-case expected cumulative regret has order

```math
\max\{M(T),H(T,B)\}.
```

Multiplicative constants may depend on the fee exponent alone. The upper bound obeys a hard cap. The lower bound allows even a mere expected cap in the null world, with unrestricted use of history and selected costs. In particular the order of the smallest null budget allowing the unconstrained rate, for large $`T`$, is

| Exponent | Budget order |
| --- | --- |
| $`0\lt\alpha\lt1`$ | $`(\log T)^{1-1/\alpha}`$ |
| $`\alpha=1`$ | $`1/\log T`$ |
| $`\alpha>1`$ | $`(\log T)\,T^{-(\alpha-1)/(2\alpha^2)}`$ |

The required allowance decreases with the planned horizon in all three cases. The office can tolerate a longer delay at a larger horizon. A separate construction below works even without knowing the horizon.

### Spend across scales of possible usefulness

Fix $`h`$. Partition calendar time into blocks of 1, 2, 4, … offers. Decline throughout blocks of size $`n\lt h`$. In a block with $`n\ge h`$ set

```math
m_n=(n/h)^{1/(1+\alpha)},\qquad
b_n=\tfrac12(m_n/n)^{1/\alpha}.
```

Until the first change, buy up to $`\lceil m_n\rceil`$ of the cheapest qualifying offers in the sense of taking the first ones with fee at most $`b_n`$. Ignore $`s`$. This costs at most $`2m_n b_n=h^{-1/\alpha}`$ per block. Upon a change, discard the preliminary data and run the original learner from the next opportunity. Fresh cases after a stopping time obey the original model.

In a completed block the number of qualifying offers had we continued is binomial of mean $`m_n`$. The probability of fewer than $`m_n/2`$ is at most $`\exp(-m_n/8)`$. Qualification is independent of costs and changes. Thus the probability of no change through that block is at most $`2\exp(-c g m_n)`$ for a fixed positive $`c`$. This remains true of the event of still being in trial mode.

Even an informed office earns at most $`C g^{1+\alpha}`$ in expectation per job, by integrating fees up to $`g`$. Count all forgone informed earnings until the first change and add all trial fees, dropping favorable trial benefits. The early blocks cost at most $`C h`$. For subsequent blocks use the survival estimate from the previous block. The expected earnings lost are bounded by a constant times

```math
h+\sum_{n\ \mathrm{dyadic},\,n\ge h}
n g^{1+\alpha}\exp\{-c' g(n/h)^{1/(1+\alpha)}\}
\le C' h .
```

Divide by $`h`$. The arguments $`n g^{1+\alpha}/h`$ double. Below one the terms are bounded by a geometric sum, above one they decay exponentially in a positive power of the argument. The null case is immediate. Total trial fees are at most a constant times $`C_T(h)`$. Choose $`h`$ a sufficiently large constant times $`\max(M(T),H(T,B))`$ so that this cost is within budget and $`O(h)`$. Indeed $`M(T)^{1+1/\alpha}\gtrsim 1+\log T`$ in all three regimes. If the chosen scale reaches $`T`$, never buy. The subsequent learner loses $`O(M(T))`$. This proves the upper bound.

### Why every scale costs something

Consider coherent forecast laws with masses $`g`$ at each of $`-1,1`$ and the remainder at zero, $`0\lt g\le1/4`$. Their mean is zero. The probability of change is $`g`$ **at almost every cost**. The price curve and informed surplus per opportunity are

```math
G(s)=g(1-|s|),\qquad
V_g=\frac{2^\alpha g^{1+\alpha}}{(\alpha+1)(\alpha+2)} .
```

Run any adaptive procedure on the null service. Let $`p_j`$ be its unconditional purchase probability at time $`j`$, $`N_t=\sum_{j\le t}p_j`$. A lowest-fee rule minimizes expected cost at a given rate. Thus the expected null budget obeys

```math
B\ge\frac{\alpha}{2(\alpha+1)}\sum_{j\le T}p_j^{1+1/\alpha}.
```

On the informative law, couple the history to the null one up to the first change. By the union bound this change occurs through $`t`$ with probability at most $`g N_t`$. At the start of each round the probability of still waiting is therefore at least $`1-gN_t`$. Conditional on waiting, the fresh offer still has its original law. The office earns at most $`g N_t`$ in total expected gross gain before and including the first change, since purchases reached in this period are a subset of those on the coupled null path. Regret after the change is nonnegative in expectation. Consequently worst-case regret $`R`$ through $`T`$ satisfies

```math
R\ge (1-g N_t)t V_g-gN_t,\qquad t\le T.
```

Take $`R\ge1`$ by enlarging it by a fixed factor for large horizons. At every dyadic $`t\ge A R`$ choose $`g=(A' R/t)^{1/(1+\alpha)}`$, with $`A'`$ large and $`A`$ larger so that $`g\le1/4`$. The inequality forces $`N_t\gtrsim(t/R)^{1/(1+\alpha)}`$. These requirements share one null history distribution.

To sum the requirements, split the null rounds into consecutive blocks ending at powers of two. Write $`z_i`$ for the $`q`$-norm of the purchases $`p_j`$ in block $`i`$, where $`q=1+1/\alpha`$. Hölder gives

```math
2^{-k/(1+\alpha)}N_{2^k}
\le\sum_{i\le k}2^{-(k-i)/(1+\alpha)}z_i.
```

The sum of the $`q`$th powers over $`k`$ is bounded by $`C\sum z_i^q`$ by the triangle inequality applied to translated sequences and the summable geometric weights. Each required scale contributes at least $`c R^{-1/\alpha}`$. Hence either $`R\gtrsim T`$ or $`B\gtrsim C_T(R)`$. Increasing $`R`$ by a constant factor absorbs that constant in the inverse, or reaches the horizon. Together with the unrestricted lower bound this proves the result.

## A lifetime allowance

**Corollary 24.** For any fixed $`B>0`$, the office can guarantee the same optimal regret orders at every horizon with the same policy and total initial trial spending at most $`B`$ on every path. In block $`n=2^k`$ replace $`h`$ by $`h_n=D M(n)`$. The sum of the block caps over all eligible blocks is bounded by

```math
D^{-1/\alpha}\sum_{k\ge0}M(2^k)^{-1/\alpha}.
```

This converges. The exponents on $`1+k`$ are $`1/\alpha>1`$ or 2 in the logarithmic cases, and the remaining case gives a geometric series. Choose $`D`$ large enough. Through any $`T`$ the trials in blocks of size at least $`D M(T)`$ have at least the intensity used in the fixed-scale proof for $`h=D M(T)`$. That proof bounds delay by $`O(D M(T))`$. The spending may be counted separately. More generally any positive allowance permits the stated order with allowance-dependent constants.

**Necessity of continued inquiry.** Suppose a policy made only finitely many purchases with positive probability in the null world. For some finite $`K`$ it then makes at most $`K`$ with positive probability. On this event the informative flat-change law above has conditional chance at least $`(1-g)^K`$ of replicating that whole path. The probability of still waiting is bounded below forever. The expected number of purchases through the first change is at most $`1/g`$, so gross expected gain during this time is bounded. The informed benchmark continues to earn $`V_g`$ per case. This gives linear regret on that fixed informative law. Thus even pointwise sublinear regret requires infinitely many purchases almost surely under the null.

If there is a positive minimum consultation fee $`f_0`$, even a finite expected allowance on the null law forces finitely many purchases there. The same obstruction applies whenever some $`g\lt1/2`$ in this family can give positive informed surplus, for instance if there is positive probability of a fee below $`g`$ independent of cost. A fixed processing cost per query can therefore change what an institution can learn, even if the advertised advice itself gets arbitrarily cheap.

## Comparison

[Lattimore](https://arxiv.org/abs/1511.00048) studies the regret price of favoring a distinguished **action** across bandit environments. [Wu and colleagues](https://proceedings.mlr.press/v48/wu16.html) impose performance guarantees relative to a baseline uniformly over time. [Lattimore and Munos](https://arxiv.org/abs/1411.2919) already give circumstances in which structured bandits admit bounded regret. [Tucker and colleagues](https://proceedings.mlr.press/v216/tucker23a.html) and [Gong and Zhang](https://proceedings.mlr.press/v306/gong26i.html) explicitly charge for observations. Here we protect one **world** where the advice is useless, with random quoted fees and useful purchases that both earn and teach. The new calculation within this investigation is the joint role of cheap opportunities, the economic scale of a missed service and the probability of the first change. The theorem would need revisiting if the desk could make spurious changes, if the office received free outcomes or if a purchase carried a hidden fixed cost.
