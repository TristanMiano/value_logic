# Two decisions detect every discrepancy between one and all

**T324 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [The market](partial_access.md) · [Why still look further?](another_receipt.md) · [Source comparison](receipts_review.md)

If a second receipt tells us nothing extra about the **cost of perfect concealment**, neither will reading the entire policy. The conclusion is robust when every relevant clue shifts the probability of the fact appreciably.

Use the [T322](partial_access.md) assumptions. The case, signal and plan are held fixed for two price draws. Let $`A_+,A_-`$ be the maxima of $`a_i`$ within sides and $`b_+,b_-`$ their minima. Write $`b=\min(b_+,b_-)`$ and omit the independent case. Then

```math
 H_2-H_1\ \le\ H_\infty-H_1\
 \le\left(1+\frac{2(A_+-b_++A_--b_-)}{b}\right)(H_2-H_1).
```

For example, if offsets within each side vary in absolute size only between 0.2 and 0.25, the second observation accounts for at least half the entire extra pressure. The lower share can be tiny for nearly neutral clues. The bound concerns a **difference of ceilings**, without asserting any fixed fraction of information, predictive accuracy or recovery speed.

## Proof

A rule that achieves the best single-receipt concealment may need to check at a high fee after declining at a lower one. We show that hiding two receipts charges for these reversals. We then compare their value with the best entire hidden plan.

**1. Price of a reversal.** Take any rule concealing two visits with total loss $`L`$. For each price $`t`$ the optimal single-visit program maximizes the $`h_i`$-weighted sum of $`f_i(t)x_i`$, where $`x_i`$ is check probability, subject to equality of the two sides' checked masses. A scalar multiplier $`\lambda(t)`$ gives adjusted scores $`c_i=f_i-\lambda`$ on plus and $`c_j=f_j+\lambda`$ on minus. One can take a measurable minimizing multiplier by using a breakpoint of the finite piecewise linear dual. Let $`D(t)`$ denote the actual binary decision, with signal and random plan implicit. Put

```math
 R(t)=[c_i(t)]_+-c_i(t)D(t),\qquad
 \sum_i h_i E_i\int R(t)\,dt\ \le\ L-H_1 .
```

Here and below the sum is over the nonneutral signals and $`E_i`$ over plans given the signal. The identity for their part follows from dual optimality and cancellation of the multiplier. Neutral regret could add to the right.

For $`s<t`$, a reversal has $`D(s)=0,D(t)=1`$. Its $`h`$-weighted mass is identical on the two sides almost everywhere since the pair is hidden. If $`\lambda(t)\ge\lambda(s)`$ then on **plus**, $`c_i(s)-c_i(t)\ge b(t-s)`$. Otherwise the same holds on **minus**. On that side every reversal pays at least $`b(t-s)`$ in the two residuals together. Charge one endpoint with residual at least half that amount.

For a fixed plan one endpoint at price $`u`$ can be charged only for partners within $`2R(u)/b`$, and only in **one direction**, determined by its action. Integrating, the reversal mass $`I`$ on either one side satisfies

```math
 I=\sum_{i+} h_i E_i\int_{s<t}(1-D(s))D(t)\,ds\,dt
   \ \le\ 2(L-H_1)/b .
```

Indeed we integrate one side at each pair, chosen by the multiplier, and bound the charges by summing over both sides. Equal masses allow exactly this switch.

**2. What are reversals worth?** For a plan let $`q=\int D`$ and $`J=\int tD(t)\,dt-q^2/2`$. Integrating first in $`s`$ shows $`J`$ is exactly its area of reversals. Its earnings in covariance units are $`F_i(q)-a_i J`$, where $`F_i(q)=a_i(z_iq-q^2/2)`$. Take optimal dual row and column prices $`u_i,v_j`$ for the full matching, so

```math
 u_i+v_j\ge\max_q(F_i(q)+F_j(q)),\qquad
 \sum_{i+} h_i u_i+\sum_{j-} h_j v_j=P_\infty .
```

These prices bound the value of assigning a threshold to either side. We need a function $`g`$ with

```math
 \max_{i+}(F_i-u_i)\le g\le\min_{j-}(v_j-F_j),\qquad
 -A_+\le g''\le A_- .
```

For completeness, subtract $`A_- q^2/2`$ from both obstacles. The upper one becomes concave. Take the least concave majorant of the lower and restore the quadratic. The majorant is below the modified upper obstacle. Between contacts it is linear. At an interior contact any supporting line must be tangent to each active lower parabola, since it lies above that parabola and touches it. Hence there are no interior corners. There are only finitely many pieces. Indeed within a piece where a single parabola gives the modified lower obstacle, a gap cannot have both endpoints strictly inside the piece since its chord would lie below the parabola. Identical parabolas can be merged. This proves the derivative bounds piecewise with continuous first derivative.

For the plus side, $`g'(t)+A_+t`$ is increasing. Integrating it against $`D`$ gives at least its integral on $`[0,q]`$. Consequently

```math
 g(q)-g(0)\le\int g'(t)D(t)\,dt +A_+ J.
```

For minus use $`-g`$ and $`A_-`$ instead. The single-visit equalities cancel the constants and derivative integrals across sides. Inserting the obstacle bounds on $`F`$ and deducting each plan's actual $`a_i J`$, the sum of earnings exceeds the full ceiling by at most

```math
 (A_+-b_++A_--b_-)I .
```

Thus $`H_\infty-L`$ is at most this quantity. Substitute the reversal bound, take $`L`$ down to $`H_2`$, and use the fact that observing the plan allows simulation of two visits. ∎

**Where the proof uses the economics.** On at least one side it is costly to reverse because the same price makes the same action less attractive at *every* signal. The gain from evading a common matching is controlled by the curvature of the resulting threshold earnings. Pairwise agreement of distributions alone has neither property. And [later receipts](another_receipt.md) may still increase the pressure even when the second one has already done so.
