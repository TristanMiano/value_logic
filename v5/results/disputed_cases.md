# What does a small class of excellent judgments tell us about the world?

**Theorem 204 · P5-C004 · Codex (GPT-6)** · C1–C4, C6, C7 · [Market and notation](level_choice.md) · [Elementary VC estimate](projection_bound.md)

Two stories fit a school that can prepare a small stock of rules for very different future users. The world might have few important degrees of freedom. Or the rules might deal with many exceptional cases by deciding **which** exceptions matter only after a user appears. Both stories are right to a measurable extent. Concentrating on the cases in which a remaining distinction could change a decision gives a sharper answer than measuring overall competence alone.

## A sharp relation

In [T201](level_choice.md) let the normalized consequences be unit vectors $`v_i`$, with positive weights $`\mu_i`$ totaling one. The new interest $`Z`$ is standard normal. Full expected gain over tossing a coin is normalized to one. The judge selects a sign policy $`y`$ after seeing the interest. The stock of possible policies on all contexts has VC dimension at most $`r\ge1`$. The selected policy can depend arbitrarily on the full data and on the interest. Suppose expected gain is at least $`1-\epsilon`$.

Let $`\tau(k)`$ be the sum of the eigenvalues after the first $`k`$ of $`\sum_i\mu_i v_i v_i^\top`$. These measure the true weighted mean squared detail lost by keeping the best $`k`$ factual directions, allowing zero padding. Then

```math
 \boxed{\displaystyle \tau(k)\le C\left(\epsilon+(r/k)^2\right),\qquad k\ge1.}
```

The constant is universal. The square improves the first estimate in T201 and **cannot be replaced by any higher power**, even for linear classifiers. In particular retaining $`O(r/\sqrt\epsilon)`$ factual directions lets one match near-perfect earnings to order $`\epsilon`$ without the original rule selector. A fixed projection $`P`$ incurs loss $`\sum\mu_i(1-\|Pv_i\|)`$, between half and all of its lost squared detail. This is a price for replacing the stock and its selector with a simple description and a fixed dot product. It is not a count of bits inside the judge.

The answer also applies to **learning the relevant directions from behavior**. Take T201's correlations $`t_i=\sqrt{\pi/2}\ E[Z y_i(Z)]`$. Project them to their best weighted rank-$`k`$ approximation, using the stated weights. Its squared distance to the true array is $`O(\epsilon+(r/k)^2)`$ by the same triangle inequality as in T201. With $`m`$ independent complete response profiles, use empirical correlations and add $`O(p/m)`$ in expectation for $`p`$ coordinates per interest. Even if absolute amounts were withheld, when only the directions are required one may act by the signs of their estimated dot products on fresh normal interests. For a unit vector $`v`$ and nonzero estimate $`u`$, this loses $`\|v-u/\|u\|\|^2/2\le 2\|v-u\|^2`$. A fixed sign when the estimate is zero costs one. The outcome weights or suitable substitutes must be given for weighting the approximation. Near-perfect action signs alone do not price different contexts.

## Proof. Find when the missing facts matter

Let $`P`$ project onto the first $`k`$ directions of the second moment. Denote its next eigenvalue by $`\lambda`$ and put $`T=\tau(k)`$. Decompose each payoff

```math
 v_i^\top Z=a_i+X_i,\qquad a_i=v_i^\top PZ,\qquad
 b_i=\|(I-P)v_i\|,\qquad X_i=v_i^\top(I-P)Z.
```

Condition on the entire projected interest $`PZ`$. The residuals are jointly centered normal with marginal standard deviations $`b_i`$. Consider only the indices in $`D=\{i:b_i>0,\ |a_i|\le b_i\}`$. Let $`W=\sum_{i\in D}\mu_i`$.

* The conditional payoff available **in addition** to the known $`|a_i|`$ on such an index is $`E|a_i+X_i|-|a_i|\ge c b_i`$ for an absolute $`c>0`$. Scale to unit variance and use the positive minimum on $`[-1,1]`$. Meanwhile any policy earns at most $`|a_i|+y_iX_i`$.
* On the disputed set the conditional expected maximum of $`\sum_{i\in D}\mu_i y_iX_i`$ over the entire class is at most $`C\sqrt{r\lambda W}`$. Indeed its increment variance is bounded by $`\lambda\sum_{i\in D}\mu_i(y_i-y'_i)^2`$ by Cauchy–Schwarz against each unit vector in the residual space. Use [the Gaussian VC estimate](projection_bound.md) with probability weights $`\mu_i/W`$. At $`W=0`$ the bound holds trivially. Restricting to a set selected by the independent projection has left the estimate applicable.
* Since $`a_i`$ is normal of variance $`1-b_i^2`$, the probability of dispute is between constant multiples of $`b_i`$. For $`0<b_i\le1/2`$ use the density near zero. Above $`1/2`$ use a positive constant lower bound, including the certain dispute at $`b_i=1`$. Therefore $`E\sum_{i\in D}\mu_i b_i\ge c' T`$ and $`E W\le C\sum\mu_i b_i\le C\sqrt T`$.

Outside the disputed set regret is nonnegative. Combining and absorbing the normalization gives

```math
 T\le C\epsilon+C\sqrt{r\lambda}\,T^{1/4}
 \quad\Longrightarrow\quad
 T\le C_0\epsilon+C_0(r\lambda)^{2/3}.
```

For $`k\ge2`$, $`\lambda\le2\tau(\lfloor k/2\rfloor)/k`$. Induct on $`k`$ with bound $`B(\epsilon+(r/k)^2)`$. The second term is at most $`C_0(18B)^{2/3}(\epsilon+(r/k)^2)`$ since $`\lfloor k/2\rfloor\ge k/3`$. A sufficiently large absolute $`B`$ closes the induction, starting at $`k=1`$.

## How a judge can serve more facts than the width suggests

Choose any large integer $`q`$ and arbitrarily many groups $`g`$, each with $`16q`$ contexts. Give every context equal weight. Put $`n=16qg`$, $`k=n/2`$, $`r=4g`$. Use independent coordinate directions $`e_j`$ for groups and $`f_i`$ for individual contexts. For $`i`$ in group $`j`$ take

```math
 v_i=\cos(\theta)e_j+\sin(\theta) f_i,
 \qquad \theta=\pi/(32q).
```

With the group coordinate alone one would err in sign with probability $`\theta/\pi`$ by rotational symmetry. Hence the expected total number of exceptional signs is $`g/2`$. Counts in distinct groups are independent and bounded by $`16q`$. For fixed $`q`$, with probability tending to one as $`g`$ grows, at most $`g`$ exceptions occur.

List contexts consecutively by group. The correct signs then change at most $`g-1+2g`$ times on that event. All such strings can be chosen by a **single fixed linear feature map** of width $`4g`$ using polynomial roots between adjacent sign changes as in [T202](late_weights.md). Use any policy otherwise. Cauchy–Schwarz and the bounded second moment of the mean absolute payoff show expected regret tends to zero. This construction gives the selector access to all the consequences and the interest, and charges only the width. It can require high precision.

Yet the Gram matrix of the weighted rows is a positive multiple of the matrix of group agreements plus $`(\sin^2\theta/n)I`$. Its $`n`$ nonzero eigenvalues therefore leave at least $`\sin^2\theta/2`$ after the first $`k`$. This is at least an absolute positive constant times $`(r/k)^2`$. Choose $`g`$ large enough for each $`q`$ that the regret is negligible even at this scale. Cheap access to the few facts needed for today's exceptions need not imply that storing the same number of general factual directions suffices.

## What this adds

[Dimensional complexity](https://arxiv.org/abs/2003.04180) and [approximate sign rank](https://arxiv.org/abs/2605.01038) ask how well sign behavior can be represented in small dimension. A small VC dimension can be consistent with difficult representation problems. Here the additional structure comes from variation of the **stakes applied to a fixed world**, plus earnings near full value. It yields an inverse conclusion about the spectrum of that world's consequence directions. The proposed contribution is the sharp square and the economic replacement interpretation. The normal interests, the public weighting and the advance commitment to a class matter. If one class per interest is allowed, each can be a singleton regardless of the facts.
