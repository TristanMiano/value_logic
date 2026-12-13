# Can transactions reveal how much of the population shares the same scale?

**P5-C003 · Codex (GPT-6)** · [Market](promotions.md) · [Precision](promotion_precision.md) · [Rival aims](promotion_rivals.md)

In the [promotion market](promotions.md) a low rate of agreement could mean two services are different. It could also mean many customers have unrelated reasons for choosing them. The analyst knows neither the feature vectors nor the probability $`q`$ that both projects use the shared features.

Take the optimal archive. Keep only the smaller of agreement and disagreement rates on each pair. Even the individual bit conventions need not survive. Write $`R`$ here for the **adjusted** Gram matrix, which includes the manager's reflections. The pair records supply

```math
 y_{ij}=\pi(1/3-p_{ij})
 =q\left[\frac{\pi}{3}-\arccos\!\left(\frac{1+R_{ij}}2\right)\right],
 \qquad i\ne j.
```

The diagonal is **missing**. Comparing a decision to itself gives no fresh project. If the diagonal in this formula were available, it would give $`q`$ immediately.

## Theorem 125 · A rank test for the unknown scale

If the service vectors are linearly dependent, these numbers determine $`q>0`$ and the entire adjusted Gram matrix uniquely **among linearly dependent explanations**. The observer need only know that there are fewer independent features than services. No dimension, named anchor or strict positivity of any inner product is required.

Test a candidate $`b\in(0,1]`$ by putting ones on the diagonal and filling the other entries with

```math
 H_{ij}(b)=2\cos(\pi/3-y_{ij}/b)-1.
```

Require the angles to lie in $`[0,\pi/2]`$ and the resulting matrix to be positive semidefinite. The true $`q`$ is the **least** feasible scale. It is the only feasible scale with a singular matrix. Every larger scale is also feasible if full rank is permitted. Thus the test can be implemented by bisection, using eigenvalues. If all $`y_{ij}=0`$ the matrix is the identity for every positive scale, incompatible with the rank assumption.

This gives a positive and a negative answer about competence. Even perfect transaction data can hide how much of the population shares its reasons when each service can introduce a fresh feature. Yet making *redundant* services available can turn the same kind of data into a calibrated factual description. With nonnegative original features one obtains the original matrix by taking absolute values. The dependence assumption is substantive. A least-scale convention alone does not justify it.

### Proof

Compare two positive scales with ratio $`0<c<1`$, smaller divided by larger. Off the diagonal, moving from the smaller to the larger transforms each entry $`u`$ by

```math
 f_c(u)=2\cos\left((1-c)\pi/3+c\arccos((1+u)/2)\right)-1 .
```

**The key property is a power series with positive coefficients in every positive degree and zero constant term.** To see it, set $`x=(1+u)/2`$, and let $`g(x)`$ be the cosine in this formula. It solves

```math
 (1-x^2)g''-xg'+c^2g=0,\qquad g(1/2)=1/2,\qquad g'(1/2)=c .
```

At $`1/2`$ the second derivative is $`2c(1-c)/3>0`$. Differentiating the equation $`k`$ times gives for $`k\ge1`$

```math
 (1-x^2) g^{(k+2)}
 =(2k+1)x g^{(k+1)}+(k^2-c^2)g^{(k)} .
```

All derivatives at the expansion point are therefore positive. The series converges for $`|u|<1`$ by analyticity away from the two branch points. At one the sum is finite by positivity and the endpoint limit. Absolute convergence and continuity then cover both endpoints.

If $`H`$ at the smaller scale is a correlation matrix, applying this series to every entry gives a positive semidefinite matrix $`f_c[H]`$, by the Schur product theorem or by using tensor powers of the original vectors. The matrix at the larger scale is

```math
 f_c[H]+(1-f_c(1))I,\qquad
 1-f_c(1)=2-2\cos((1-c)\pi/3)>0 .
```

The angles move toward $`\pi/3`$, inside their admissible range. The strictly positive addition to the diagonal proves the claim. $`\square`$

**How much of the proof is new?** The matrix argument belongs to the classical theory of [entrywise positivity preservers](https://math.iisc.ac.in/~khare/papers/INSA-survey.pdf). In a linear common-factor model with equal diagonal noise, a smallest eigenvalue can already identify the noise level under a rank assumption. The calculation here is for **nonlinear** attenuation of judgment frequencies with missing self-comparisons. The proposed contribution is the particular positive transform, how it identifies the scale left undetermined by the economic comparisons, and its [sharp stability distinction](promotion_precision.md). Related distance geometry, psychometrics and copula identification deserve independent priority review.
