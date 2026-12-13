# When the question can depend on what the customer knows

**Theorem 230 · P5-C004 · Codex (GPT-6)** · C2–C5, C7 · [One common standard](entry_test.md) · [A private file](private_question.md)

The assessor can examine the customer's record before choosing **which** comparison to answer. Think of a signed document from a previous judge with a stated level of confidence. The auditor can choose a different standard when the first judge is already nearly certain. The two parties agree on the procedure before the risk is known. Selection of the standard uses the record only, so cannot convey private information about the risk beyond the answer itself.

How much predictive value could remain if even **this** sale would not pay? Use [T229's notation](entry_test.md), and natural logs. Write $`B`$ for the best expected reduction in squared error from one additional binary answer whose question may depend on $`Z`$. It is enough to use a threshold of $`t`$ chosen from $`Z`$. No other binary device, even randomized, does better. For arbitrary joint distributions of risk and record the sharp bound is

```math
             s^2\le f(B)=B\left(1+\tfrac12\log\frac1{4B}\right),
             \qquad 0<B\le1/4,\qquad f(0)=0.
```

For **each** $`B`$ equality is attainable even without any previous information. This gives an exact guarantee in terms of the uncertainty remaining before the new judgment. Use ordinary real or standard Borel records so conditional laws exist.

For example, with the right to enter at existing terms and no profitable sale at total cost $`K`$, set $`b=2K/M`$. At $`b<1/4`$ residual squared error cannot exceed $`f(b)`$. With one common threshold it could be of order $`b^{2/3}`$ instead. At $`b=.0001`$ the two upper bounds on root mean squared error are about .0222 and .0387 respectively, using the sharp constant of T229. The effect grows at smaller ratios. The cost must include the right to see the record and any expense of choosing and measuring the comparison.

## Proof

Fix one record. Put $`m=E[t\mid Z]`$ and let $`Q(u)`$ be the **decreasing** quantile of $`t-m`$ under that conditional law. Let $`A(x)=\int_0^x Q(u)\,du`$. For a binary signal whose positive answer has probability $`x\in(0,1)`$ the gain is

```math
        \frac{E[(t-m)1_{\rm positive}\mid Z]^2}{x(1-x)} .
```

After interchanging labels make the numerator's unsquared expectation nonnegative. It is largest at fixed mass for the upper tail, by transferring weight to larger values. The only fractional choice needed is splitting a tie. A split tie is a randomization between the two adjacent cut policies. Revealing the independent randomization could only help, so at least one deterministic policy does as well. Supremums over thresholds can equivalently use rational cuts with limiting choices at atoms, permitting measurable near-optimal policy selection.

Let $`b`$ be this conditional supremum. Then $`b\le\mathrm{Var}(t\mid Z)\le m(1-m)`$. Write $`d=1-m`$. By the range and the bound on every binary sale,

```math
              A(x)\le F(x)=\min\{d x,\sqrt{b x(1-x)},m(1-x)\}.
```

The concave function on the right vanishes at both ends. Its derivative $`P`$ is decreasing and bounded between $`-m`$ and $`d`$. Thus $`Q`$ is dominated by $`P`$ in convex order. Directly, for each $`v`$ the integral of $`(Q-v)_+`$ is $`\max_x[A(x)-vx]`$, bounded by the analogous maximum for $`F`$. Integrating in $`v`$ over the common range gives the second-moment comparison since both means vanish.

For $`b>0`$ the middle branch applies on

```math
        l=\frac b{d^2+b}\ \le x\le\ r=\frac{m^2}{m^2+b}.
```

The derivative there is $`\sqrt b(1-2x)/(2\sqrt{x(1-x)})`$. Consequently

```math
 \begin{aligned}
 \mathrm{Var}(t\mid Z)
 &\le \int_0^1 P^2
 =d^2l+m^2(1-r)+\frac b4\int_l^r\left(\frac1{x(1-x)}-4\right)dx\\
 &= b\left(1+\tfrac12\log\frac{m(1-m)}b\right)\le f(b).
 \end{aligned}
```

If $`b=0`$ all upper-tail integrals vanish. In the other cases the first bound is exact. Use the risk $`m+P(U)`$ for uniform $`U`$. Its upper-tail integrals are precisely $`F`$, so the best binary gain equals $`b`$ by the middle branch, including the case $`l=r`$. For $`m=1/2`$ this attains $`f(b)`$. Since $`f`$ is increasing and concave, averaging over $`Z`$ proves the assertion with $`B=E b`$.

## Why the logarithm and what is new here?

Even in a single record, the risk can have important uncertainty over many scales. For the extremizing law there is an entire interval of upper tails tying for the best gain. A binary assessment can summarize any one of them, and the unreported variation accumulates.

Optimal binary squared-error quantization is a classical problem, including [Bhadane and Wagner's work](https://people.ece.cornell.edu/wagner/pubs.htm) on the variance captured by one bit. The logarithmic obstruction also has a strong antecedent in [Bhatt, Nazer, Ordentlich and Polyanskiy, Theorems 1 and 4](https://arxiv.org/pdf/1812.03031). Their distribution over posterior probabilities in equation (65) distributes information across scales. They study mutual information with a binary source. Indeed applying their order bound to a binary variable with success probability $`1/4+t/2`$ already suggests the logarithmic **order** here, because the negative binary entropy has curvature bounded above and below on that range. The proposed quantitative distinction here is the exact support- and mean-dependent extremum for variance and its consequence for pricing, followed by the change when [only the buyer knows the earlier judgment](private_question.md).
