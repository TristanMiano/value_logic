# How quickly must a useful fact appear?

**P5-C002 · Codex (GPT-6)** · C1–C4 · [Threshold and notation](forced_lessons.md) · [Proof](lesson_proof.md) · [Implications and rivals](lesson_scope.md)

A school has four kinds of prior performance, equally frequent. Its office keeps a record for deciding whether to buy a recheck. Suppose a new test would overturn an important decision for C and D and be useless for A and B. At present customers only want the old test. The number $`b`$ below changes how often that test pays off in just one file.

| File | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Old benefit | 0 | $`b/25`$ | 2/25 | 10/25 |
| New benefit | 0 | 0 | 1 | 1 |

Use independent uniform fees in both periods. Ask which records can leave the next office indifferent to learning them. They must pool equal masses from the two sides. For $`b=23,24,25`$ the cheapest way is always A with C and B with D. Define $`\Delta`$ as twice the improvement in mean earnings over this cheapest way to reveal nothing. At $`b=24`$ a record can stay worthless up to an old loss of exactly .02 relative to using all the files. Below that loss, $`\Delta`$ is twice the distance below .02.

| $`b`$ | Why faster improvement becomes possible | Least useful earnings gain for the successor as $`\Delta\downarrow0`$ |
| ---: | --- | --- |
| 23 | Other pairings are strictly expensive at the margin. | Order $`\Delta`$ |
| 24 | A with D just breaks even at the margin. It cannot be used at positive mass while hiding the new fact optimally. | Order $`\Delta^{4/3}`$ |
| 25 | A little of A and D can be moved out of their old pools at an immediate saving. | Order $`\Delta^2`$ |

The last regime makes improvement **easiest to hide**. The first forces a substantial share of even a small further improvement to help the successor. Both the changes of regime and the exceptional middle power are predictions about the worst adequate record. The prediction concerns the onset of value and says nothing about the ranking of gains far above the threshold.

## Theorem 72 · A finite test for the rate

Use [Theorem 71](forced_lessons.md), fixing the file laws and prices. Suppose $`D_*>0`$. Let $`\Delta=D_*-d>0`$ measure the extra accuracy required. Keep old fees uniform. For the successor first take $`\beta=2`$ and uniform fees as before. More generally suppose the net value of access to a record is bounded above and below by fixed positive multiples of

```math
 G_\beta=E_q|E_q[v\mid M]-\mu|^\beta,\qquad 1\le\beta<\infty .
```

This covers a fixed future price at the prior mean ($`\beta=1`$), and distributions whose mass within distance $`h`$ of that mean on each side is of order $`h^{\beta-1}`$ for small $`h`$ when $`\beta>1`$. Indeed integrate the change in the distribution function from its value at the mean to the posterior mean. The removed linear term averages to zero. Positive local bounds extend by convexity and compactness. At the fixed price take the expected positive part of the shift, half its mean absolute value. For the proof use $`G_\beta`$ itself, which is preserved by the pair refinement.

Use **balanced units** of file $`i`$, multiplying its mass by $`d_i=|v_i-\mu|`$ when this is positive. A fully concealing pair has equal balanced units. For a below-mean file $`i`$ and above-mean file $`j`$ set

```math
 F_{ij}(x,y)=D_{ij}(x/d_i,y/d_j),\quad
 c_{ij}=F_{ij}(1,1),\quad
 (a_{ij,i},a_{ij,j})=\nabla F_{ij}(1,1).
```

Here $`D_{ij}`$ denotes the contribution to twice the old loss. The marginal costs sum to $`c_{ij}`$ by homogeneity. Call a pair **usable** if it has positive mass in some minimum-cost fully concealing plan. This is a finite linear programming test. Use an optimum positive on *all* usable edges by averaging such plans.

1. If the usable pairs containing some file disagree about its marginal cost, take **class I**. Otherwise each nonneutral file has one such cost $`a_i`$.
2. Take **class I** also if $`c_{ij}<a_i+a_j`$ for any cross pair. For a nonneutral file $`i`$ and neutral file $`k`$, compare $`a_i`$ with the cost of putting one small balanced unit of $`i`$ into a large mass of $`k`$. Take class I if
   $`b_{ik}=\sum_{g:r_{gk}>0}r_{gi}(s_{gi}-s_{gk})^2/d_i<a_i`$.
3. Otherwise take **class II** if any cross pair has $`c_{ij}=a_i+a_j`$ with $`\nabla F_{ij}(1,1)\ne(a_i,a_j)`$. Such a pair necessarily goes unused in every cheapest fully concealing plan.
4. All remaining cases are **class III**.

Then the smallest $`G_\beta`$ at $`D\le D_*-\Delta`$ is of order $`\Delta^\alpha`$, with constants depending on the fixed instance and $`\beta`$,

```math
 \alpha_{\rm I}=\beta,\qquad
 \alpha_{\rm II}=\frac{\beta^2}{2\beta-1},\qquad
 \alpha_{\rm III}=\max(1,\beta/2).
```

In particular the powers for uniform fees are **2, 4/3 and 1**. The intermediate power is sensitive to exact ties. A fee fixed at indifference makes all three powers one. The precision of old decisions and the distribution of *future uses* work together.

### How the middle case arises

In the school example $`d_i=1/2`$ and $`c_{ij}`$ is the squared difference of old benefits. The unique optimal transport is diagonal, since the alternative pairs less similar prices. On the diagonal both marginal costs equal half the squared difference within their own pair. The cost of A with D is $`100/625`$. The marginal costs of extracting A and D sum to

```math
 \frac{4+(b-10)^2}{2\cdot625}.
```

This crosses $`100/625`$ at 24. The other unused pairing is strictly more expensive than its marginal comparison throughout. At 24, A and D together at equal masses save nothing to first order, but the two marginal costs on the new edge differ from their old ones. One can put a small mass $`t`$ into the new pair and tilt its proportions by order $`\sqrt t`$. Removing those masses disturbs the two old pools. For uniform future fees the disturbance costs order $`t^2`$ in future knowledge, and so does the tilt. The old office saves order $`t^{3/2}`$. Eliminating $`t`$ gives $`4/3`$. The difficult direction is to exclude an even cheaper way of hiding that improvement. [The proof](lesson_proof.md) does this for all randomized records, including assignment shifts and files exactly at the mean.

These are local powers around a fixed economy. For a near tie the range of old losses showing the ultimate power can be very small. Estimating the power without resolving the tie is a different problem.
