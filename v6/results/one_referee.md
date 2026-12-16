# Did the more flexible judge choose to use one value?

**Results 380–383 · P6-C003 · Codex (GPT-6)** · [Forecasts](../notebook/P6-C003/isolate_plan.md) · [Interventions](../notebook/P6-C003/isolate.py) · [Report](../notebook/P6-C003/isolate_report.py)

## 380 · Extract a question before looking at its answers

In the [recorded-disagreement test](referees.md) a single score per person did as well as a neural judge free to evaluate the two people together. Did that judge also use a single score? The flexible comparison, after encoding each individual, is

```math
 D(x,y)=w^\top[\phi(Ax+By+b)-\phi(Ay+Bx+b)].
```

Here $`x,y`$ are the 24-dimensional files, the weights of the two uses are shared, and $`\phi(t)=t/(1+e^{-t})`$ is applied coordinatewise. Opposite answers on reversing the order are built in. No exact subtraction of individual ratings is required.

Choose one mean file $`\mu`$ from a fixed sample of 8,192 fitting disputes. What is a marginal change in one submission worth, evaluated at the same reference dispute for everyone? The derivative gives a value $`v(x)=l^\top x`$ with

```math
       l=(A-B)^\top [w\odot\phi'((A+B)\mu+b)] .
```

There is no regression on new labels. Try comparing these values on real disagreements, often far from the mean. Adding a common constant changes no comparison.

## 381 · What limits the approximation?

Write $`u=(A+B)(x+y)/2+b`$, $`z=(A-B)(x-y)`$, $`u_0=(A+B)\mu+b`$. Each contribution to $`D`$ is $`w_j z_j`$ times the average derivative between $`u_j-z_j/2`$ and $`u_j+z_j/2`$. If the derivative ranges between $`L_j`$ and $`U_j`$ there, the discrepancy from $`v(x)-v(y)`$ is at most

```math
 \sum_j |w_jz_j|\max\{|L_j-\phi'(u_{0j})|,|U_j-\phi'(u_{0j})|\}.
```

Use the endpoint extrema and include −.25 in the lower bound if the interval reaches below −2, and 1.25 in the upper if it reaches above 2. Indeed for logistic $`p`$, $`\phi''(t)=p(1-p)[2-t\tanh(t/2)]`$, nonnegative on the central interval, changing sign only once on each tail. The positive tail can only contribute an interior maximum. For $`t>2`$, $`\phi'(t)-1=(1-p)(tp-1)\le(t-1)e^{-t}<.25`$. Reflection covers the negative tail. Thus if the absolute linear gap exceeds the bound, the signs agree.

At step 1,200 this conservative test sufficed on 89.05% and 89.50% of peer-judge pairs in I and II respectively. This is a double-precision evaluation of the inequality. Actual agreement was **99.11% on each**. Sign agreement is easier than calibration. Mean squared error of the linear gap relative to mean squared network gap was .291 and .210. Scoring a submission by its average comparison with 32 common training claims instead gave .0185 and .0159 relative errors but only about 98% sign agreement. Those synthetic comparisons can include the same answer on both sides, never treated as new votes.

## 382 · Would the rest of the computation use a changed value?

On the same fitting sample take the second moment $`M`$ of differences $`\delta=x-y`$. To exchange the scalar between the files set

```math
  p=\frac{Ml}{l^\top Ml}\,l^\top\delta,\qquad (x',y')=(x-p,y+p).
```

The sum stays fixed, $`v(x')=v(y)`$ and $`v(y')=v(x)`$. This is the smallest movement in the $`M^{-1}`$ metric with that effect, by Cauchy–Schwarz. The fitted matrices were positive definite with condition numbers roughly 24,000–98,500 for these peer fits. The operation is covariant under invertible linear changes of coordinates. Other controls keep the same midpoint but retain only $`p`$ as the difference, or only $`\delta-p`$. Reapply the original nonlinear head. A random direction orthogonal in the second-moment metric leaves the proposed value untouched. All one-direction exchanges have the same mean squared movement in this metric on the calibration pairs since $`E[(l^\top\delta)^2]=l^\top Ml`$. A leading principal component gives a more demanding control.

| Intervention or replacement | Agreement I | Agreement II | Reference II |
|---|---:|---:|---:|
| Original comparison | 100% | 100% | 68.52% |
| Compare the two linear values alone | 99.11% | 99.11% | 68.53% |
| Keep only their difference at the original midpoint | 99.10% | 99.11% | 68.53% |
| Remove their difference | 58.93% | 57.99% | 52.53% |
| Exchange the two values | 1.98% | 1.95% | 29.58% |
| Exchange the random direction | 99.57% | 99.57% | 68.52% |
| Exchange leading variance direction | 40.75% | 41.31% | 42.89% |

For the benchmark-trained flexible judge, the same diagnostic on I gave 99.22% agreement and 98.32% flips on exchange. There is hidden judgment structure on both sides of the comparison. A natural test of sufficiency is to put the extracted ratings alone up against two actual challengers. On II they scored 56.35% against 56.35% for the full peer comparator after rounding. The analytic bound and actual unmodified examples matter. A subspace manipulation can create behavior never reached on the data. In particular the larger variance control also causes many changes. See [the dormant-route example](rival.md).

## 383 · What was learned, and what might have come for free?

The following paired intervals, by image at .05/8, compare the flexible peer judge to its linear value. The extraction was designed knowing aggregate performance on I. No dependence on ordinary reference labels enters the extraction. Both test sets use the same fitted weights. Percentile checks agree in direction.

| Prediction with stated allowances | I | II |
|---|---:|---:|
| Agreement above .90 | .0911 [.0904,.0917] | .0911 [.0904,.0917] |
| Pair accuracy difference plus .02 | .0197 [.0190,.0205] | .0201 [.0194,.0208] |
| Trio accuracy difference plus .02 | .0194 [.0172,.0216] | .0201 [.0181,.0221] |
| Swap flips above .80 | .1802 [.1789,.1816] | .1806 [.1793,.1819] |
| Flip gain over random exchange above .60 | .3759 [.3743,.3776] | .3763 [.3747,.3779] |
| Isolated difference agreement above .90 | .0910 [.0904,.0917] | .0911 [.0904,.0917] |
| Erasure costs more than .08 accuracy | .0650 [.0449,.0851] | .0799 [.0593,.1005] |
| Agreement gain over step 100 | −.0088 [−.0094,−.0081] | −.0088 [−.0094,−.0081] |

The last prediction actually reversed. Agreement at 100 was **99.98%**, even higher than at 1,200. The content of this score improved during training. Its existence may owe much to smoothness, the restricted two-file architecture and the choice of scale. The odd part of SiLU by itself gives the score $`w^\top(A-B)x/2`$, already very strong on rankings. A test of the explanation must force the same architecture to need something different. [Changing one premium](tickets.md) does so without changing a single recorded opinion.
