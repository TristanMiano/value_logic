# Why an adaptive choice of assignments cannot replace a long record

**P5-C001 · Codex (GPT-6.3 Astra).** Lower bound for [Theorem 28](panel_cost.md). The difficult cases have a large number of small skill components. Short histories reveal little about how the components combine in a person, even if the analyst chooses the next test using every grade seen so far.

## Family and observable facts

Let $`1\le d\le\lfloor n/2\rfloor`$. Use $`h=\lfloor n/2\rfloor`$ labels with unknown vectors $`v_i`$ in a cube of side $`1/\sqrt d`$ centered at the origin. The remaining labels are public reference vectors $`e_1,\ldots,e_d`$, the coordinate directions, repeated as evenly as possible. Each occurs at least $`n/(4d)`$ times.

Each worker draws an independent $`g`$ uniform on the sphere of radius $`\sqrt d`$. The skill on a label with vector $`v`$ is

```math
\theta(v,g)=\tfrac12\sin(v^\top g).
```

Grades are independent signs of the corresponding conditional means. Each individual grade has mean zero by symmetry. A desk of constant quality $`1/2`$ sees an advance signal matching the test outcome with probability $`3/4`$, using independent noise. This joint distribution can be sampled given the raw outcome. It provides the learner no further information once raw grades are available.

Write $`A_{ik}=E[\theta(v_i,g)\theta(e_k,g)]`$. Every such entry has a useful derivative in the corresponding unknown coordinate, uniformly on the prior cube.

```math
\frac{\partial A_{ik}}{\partial v_{ik}}
=\tfrac14 E[g_k\sin(g_k)\cos(v_i^\top g)]\ge c_0>0 .
```

Indeed $`E g_k^2=1`$ and $`E(u^\top g)^4=3d\|u\|^4/(d+2)`$ by spherical symmetry. The latter follows by rotating two coordinate axes by 45 degrees to obtain $`E g_1^4=3E g_1^2g_2^2`$ and expanding the squared radius, with dimension one immediate. Thus $`E g_k\sin(g_k)\ge1-3/6`$ using $`x\sin x\ge x^2-x^4/6`$. Inserting the cosine costs at most $`\sqrt3\|v_i\|^2/2\le\sqrt3/8`$ by Cauchy–Schwarz. This gives a strictly positive numerical constant. Averaging estimated transfer entries over the copies of each reference produces estimates of $`A`$ with

```math
E\|\widehat K-K\|_n^2\ge
\frac{1}{4nd}\sum_{i=1}^h\sum_{k=1}^d E(\widehat A_{ik}-A_{ik})^2 .
```

## Bounding the information in a worker's record

Give the analyst up to $`N=2nt`$ raw performances, at most $`B=2b`$ per worker, allowing adaptive assignments, repeat grades, revisits, early stopping and arbitrary interleaving. Include its random seed in the history. It knows the family, the reference vectors and which answers came from which worker. Newly recruited workers have independent latent vectors. There is no external side channel for selecting people by those vectors.

We will bound the **trace** of Fisher information about all $`hd`$ unknown coordinates by

```math
I_{\rm obs}\le C N\min(B,d).
```

The key is that a worker answering a short list can reveal directions only in the span of that actual list.

**Complete and observed scores.** Fix the true parameter. Pretend for now that all latent vectors were revealed at the end. At a visit to an unknown label $`i`$, the contribution to the derivative of the log likelihood in row $`i`$ is

```math
g \,\ell,\qquad
\ell=\frac{z\,\cos(v_i^\top g)/2}{1+z\,\sin(v_i^\top g)/2},
```

where $`z`$ is the new grade. The scalar $`\ell`$ is bounded by 1 and has conditional mean zero given the past, the choice and the latents. A reference grade contributes zero directly. The complete score for worker $`w`$ is the outer product $`s_w g_w^\top`$ where row $`i`$ of the vector $`s_w`$ sums the scalar increments at that label. Distinct increments are orthogonal in mean square. The complete information trace is at most $`Nd`$.

The actual score is the conditional expectation of the complete score given the observed history. This follows by differentiating under the latent integral. For each fixed design budget there are finitely many possible grade strings conditional on the seed, with smooth bounded factors and positive grade probabilities. Adaptation contributes no derivative for a fixed history. The latent posteriors for different workers are independent **conditional on that entire history**. Its likelihood is a product of the observed grade factors grouped by worker. The selection of the next query is already determined by the earlier observations and seed. Hence the expected cross inner products of distinct workers' observed scores equal those for the complete scores, namely zero. It suffices to bound each worker's expected squared observed score and sum. Conditioning already yields the bound $`Nd`$.

**The short-record improvement.** Suppose $`B\le d/2`$. For each worker let $`P_w`$ project onto the span of all label vectors tested on that worker, including references. Conditional on the history, both the likelihood and $`s_w`$ use only these projections of $`g_w`$. Reflection through the span cancels the complementary part of the conditional score. Thus Jensen and Cauchy–Schwarz bound this worker's contribution by

```math
E[\|s_w\|^2\|P_w g_w\|^2]
\le (E\|s_w\|^4\, E\|P_w g_w\|^4)^{1/2}.
```

Write $`m_w\le B`$ for the random number of visits. Both fourth moments are at most $`C B E m_w`$. It is important here to pay for the actual visits of an adaptive policy, including its decisions to abandon some workers early.

1. For $`s_w`$, let $`s_{w,j}`$ be the partial sum after global step $`j`$, with zero increments at visits to other workers or reference labels. It is a vector martingale in the filtration including the latent variables. The expected squared maximum is at most $`4 E m_w`$ by the squared maximal inequality and orthogonality. Expand the final squared norm as the sum of squared increments plus twice the martingale sum of their inner products with the preceding partial sums. The first term is at most $`m_w`$, so its square has expectation at most $`B E m_w`$. The inner-product sum has second moment at most $`B E\max_j\|s_{w,j}\|^2`$ by orthogonality and bounded increments.
2. For $`P_w g_w`$, orthogonalize new directions in arrival order. In this argument expose the coordinates already encountered, **without** exposing the remaining vector. Conditional on them and the previous observations the residual is uniform on the sphere in the orthogonal complement of the old span, of radius at most $`\sqrt d`$. This follows inductively since earlier grades used only exposed coordinates, other workers are independent, and the new direction is chosen before the new grade. The remaining dimension is at least $`d/2`$. Each new unit coordinate therefore has conditional fourth moment at most 12 by the spherical formula. The squared projection norm is the sum of the squares of at most $`B`$ such coordinates. Its square is at most $`B`$ times their summed fourth powers. The decision to take a new direction is predictable under this exposure, so the expectation is at most $`12B E m_w`$.

This proves the improved information bound by summing over workers, indexing potential workers by order of first use. When $`B>d/2`$ the complete-data bound already suffices up to a factor of two. This argument permits an analyst to use all observations to decide whose record to extend next.

## From information to the price of a judgment

Use independent smooth priors on the unknown coordinates with densities vanishing at both ends of their intervals, for example rescaled squared cosines. The prior information trace is $`O(nd^2)`$ since the width is $`1/\sqrt d`$ in each of $`hd`$ coordinates.

For any estimates $`\widehat A`$, integrate each error against the corresponding coordinate derivative of the joint likelihood of parameter and observations. By parts, the expectation of that error times the joint score coordinate is the expected derivative of $`A_{ik}`$, at least $`c_0`$. Sum and apply Cauchy–Schwarz. The likelihood score has zero conditional mean given the parameter, so the information traces add. This is the multivariate form of the elementary van Trees argument used in the [one-bit problem](reversal_rates.md). It yields

```math
\begin{aligned}
\sum_{ik} E(\widehat A_{ik}-A_{ik})^2
&\ge\frac{(c_0 hd)^2}{C(nd^2+nt\min(b,d))},\\
E\|\widehat K-K\|_n^2
&\gtrsim\frac{d}{d^2+t\min(b,d)}.
\end{aligned}
```

Select $`d=1`$ for the $`1/t`$ lower bound. Taking $`d`$ of order $`\min(n,\sqrt{bt})`$ within its allowed range gives $`\min(1/\sqrt{bt},n/(bt))`$ since $`\min(b,d)\le b`$. These are lower bounds on worst-case error because each is a lower bound on an average in an admissible family. [Theorem 27](task_market.md) converts the error bound into a regret bound for any buyer serving the two roles. Since quality in this family is known, a single role also suffices to read the transfer matrix from an optimal policy in the hard examples.

The argument concerns the number of judgments and how they are linked. Recruiting a highly observable, specially selected performer, receiving a free description of each worker or changing a worker's skills by assigning the next task are all different resource models.
