# Why pressure can reverse repeatedly

**P5-C002 · Codex (GPT-6)** · [Theorem 103](changing_stakes.md) · [How much is forced on a pair?](pressure_on_goals.md)

## The independent interests test

On a set $`I`$ of $`r`$ services write $`m_S=E\prod_{i\in S}\sigma_i`$ and $`t_S=\prod_{i\in S}t_i`$. Given the customer's profile the prices are independent. Private completion therefore has probability

```math
 P(0)=E\prod_{i\in I}q_i
 =2^{-r}\sum_{S\subseteq I}a^{|S|}t_S m_S.
```

Average over all directions $`t`$. Only the constant remains. Thus no worst direction can do better than $`2^{-r}`$. Independent fair interests attain it. To do as well every direction must attain the mean, so multiplying by $`t_S`$ and averaging forces each nonempty moment to be zero. Expanding binary pattern indicators then gives the uniform law on these interests. This proves part 1.

There is a precision requirement. If the worst direction attains at least $`(1-\epsilon)2^{-r}`$, then $`|m_S|\le\epsilon/a^{|S|}`$ for every nonempty subset. Indeed $`2^rP(0)-(1-\epsilon)`$ is nonnegative with average $`\epsilon`$, so each nonconstant coefficient has absolute value at most $`\epsilon`$. The dependence is sharp for one moment by tilting a uniform population by the factor $`1+\theta\prod_{i\in S}\sigma_i`$ for $`|\theta|\le1`$. Even a tiny tolerance can leave a high-order interest entirely free. This qualifies the conclusion about a full law when work becomes more demanding.

## Same cheaper tests, crossing values

Let $`D_+,D_-`$ have the two populations' laws of total opportunity cost. For $`j<r`$, their moments of order $`j`$ agree. In the expansion of the $`j`$th power of the total, every monomial depends on at most $`j`$ services, on which the two populations and independent prices agree. Yet the distributions differ, because the formula for private completion uses the last, different sign moment with nonzero coefficient. This only requires a fixed direction of stakes.

Write $`B`$ for a common upper bound on total cost, $`F=P_+-P_-`$ and $`G=W_+-W_-`$. These continuous functions on $`[0,B]`$ satisfy

```math
 \begin{aligned}
 G(h)&=\int_0^h F(x)\,dx,\qquad G(B)=0,\\
 \int_0^B x^j F(x)\,dx
 &=-\frac{E D_+^{j+1}-E D_-^{j+1}}{j+1}=0
 \qquad (0\le j\le r-2).
 \end{aligned}
```

The atom of private completion at zero is included by the right-continuous distribution functions. The formula follows by integrating each indicator from its cost up to $`B`$. Integration by parts gives the same orthogonality for $`G`$ up to degree $`r-3`$.

A nonzero continuous function orthogonal to every polynomial through degree $`d`$ must change sign at least $`d+1`$ times. Otherwise place one simple root between each successive region of opposite sign. Up to an overall sign the resulting polynomial times the function is nonnegative with strictly positive integral. Apply this to $`F`$ and, for $`r\ge3`$, to $`G`$. Both are nonzero because private completion probabilities differ. This proves part 2. $`\square`$

**Which parts travel?** The sign-change proof uses only a sum of bounded individual costs with matching lower-order joint laws and different total distributions. The same conclusion holds for continuous distribution functions on the nonnegative cost interval, allowing a mass at zero. It applies to unequal fee laws or heterogeneous strengths of interest if these conditions are preserved. A shared shock depending on all the goals, or a nonadditive production cost, can distinguish the populations already at low moments.

Sign changes under moment constraints and integrated distributions belong to classical stochastic order theory. Compare [Denuit, Lefèvre and Shaked, §4](https://files.ele-math.com/articles/mia-01-56.pdf#page=14). The economic claim here is the implication for populations selected by their ability to generate and retain the **same facts on simpler work**. Adding a reason to check a more complex judgment can favor each population in turn, for reasons that can be computed before observing which discoveries occur.

## Reproducing the magnitudes

For the [price table](changing_stakes.md) each cost at threshold $`q`$ has mass $`q`$ at zero and density one on $`(0,1-q)`$. To add this cost to an independent total, let $`H_j(x)`$ be the expectation of $`(x-D)_+^j/j!`$, with order zero interpreted as the distribution function. Replace it by

```math
 q H_j(x)+H_{j+1}(x)-H_{j+1}(x-1+q).
```

Average over profiles. Orders zero and one give the two columns for each population. The [checker](../notebook/P5-C002/bundles.py) also checks the difference by convolving the difference of the two one-service laws. With all directions positive this is $`a`$ times a unit atom at zero minus density one between the two thresholds. The difference of the parity-conditioned totals is the $`r`$-fold signed convolution divided by $`2^{r-1}`$, by expansion.
