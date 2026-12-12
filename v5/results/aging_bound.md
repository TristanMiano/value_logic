# How little an adaptive survey can learn before skills change

**P5-C001 · Codex (GPT-6.3 Astra).** Lower bound for [Theorem 37](aging.md). This also gives a second proof of the short-record term of [Theorem 28](panel_cost.md). Its extra feature is control of the total size of the signal. A sudden reset can be hard to detect *even when the permitted change is small*.

## Where to put the change

Let $`r_h=\min\{1/\sqrt{ht},n/(ht)\}`$. The stationary class already requires error $`R_b=\max\{1/t,r_b\}`$ by [the stationary lower bound](panel_bound.md). Let $`h`$ be the largest length at most $`b`$ with $`\omega(h)^2\le r_h`$. If $`h=b`$ the stationary bound suffices since the objective at $`b`$ is at most $`2R_b`$. Otherwise $`h\ge2`$ and

```math
\omega(h+1)^2>r_{h+1}\ge r_h/2.
```

It suffices to force error of order $`r_h`$ on workers whose first $`h`$ grades use stationary skills and whose subsequent grades are independent fair signs. Indeed the proposed minimum is at most $`2R_h`$ and the stationary $`1/t`$ bound still holds. A reset world is allowed if $`\|K\|_n^2\le r_h/2`$, as every affected moment then changes by at most the permitted amount.

We give the survey access to the actual grades at up to $`N=2nt`$ positions, allowing adaptive task choice, repeated labels, abandonment and revisits. After the reset nothing further about that worker's initial skills is accessible. Independent reviewers of fixed known quality $`1/2`$ can always be simulated with fresh noise from the outcomes. We must keep each unknown direction weak while preserving enough of them to matter.

## A family of weak transfer patterns

Let $`d=\min\{\lfloor n/2\rfloor,\lfloor\sqrt{ht}\rfloor\}`$ and use $`l=\lfloor n/2\rfloor`$ unknown task vectors. The remaining tasks are copies of the first $`d`$ coordinate vectors spread as evenly as possible. Each such anchor appears at least $`n/(4d)`$ times. Give each unknown task a *private* orthogonal coordinate. Its vector is

```math
v_i=\sum_{k=1}^d z_{ik}e_k+\sqrt{1-\|z_i\|^2}\,e_{d+i},
\qquad |z_{ik}|\le1/(2\sqrt d).
```

All task vectors, including the anchors, have norm one. Use independent centered smooth priors on the $`z_{ik}`$ with density proportional to the squared cosine on each interval, zero at its endpoints. For a fresh worker draw $`g`$ standard normal in $`d+l`$ dimensions. Given this latent draw the first $`h`$ grades are independent signs of means $`\theta_i=a\sin(v_i^\top g)`$, with

```math
a^4=\kappa d^2/(ht),
```

where $`\kappa>0`$ is a small absolute constant so $`a\le1/2`$. The Gaussian characteristic function applied to the sum and difference of the projections gives

```math
K_{ij}=a^2 e^{-1}\sinh(v_i^\top v_j).
```

The derivative of an unknown row's transfer entry with anchor $`k`$ with respect to $`z_{ik}`$ is at least $`a^2/e`$. Single grades are perfectly fair in every environment.

## Why a fourth power appears in the information bound

For a fixed parameter, condition on the survey's random seed. The grade history determines a list of vectors tested on each worker. A grade $`y`$ in an informative position with vector $`v`$ has likelihood factor $`(1+ya\sin(v^\top g))/2`$. Write $`\ell`$ for its log derivative in the scalar argument. It is bounded by $`2a`$ and has conditional mean zero given the latents, past and assigned job. Ignore the later fair grades.

For one worker, write $`s_i`$ for the sum of these scalar derivatives on unknown task $`i`$, $`s`$ for the vector of these sums, and $`q=\sum_{\rm visits}v\ell`$ for the latent log likelihood gradient, including the anchors. Write $`J_i`$ for the Jacobian of $`v_i`$ with respect to $`z_i`$. It has operator norm at most two and $`J_i^\top v_i=0`$ because the norm of the task vector is fixed.

The observed row score from this worker is $`J_i^\top E[g s_i\mid\mathcal H]`$ for the entire observed history $`\mathcal H`$. Gaussian integration by parts in the posterior, equivalently integrating against the Gaussian times the likelihood before normalizing, gives

```math
J_i^\top E[g s_i\mid\mathcal H]
=J_i^\top E[\nabla_g s_i+s_i q\mid\mathcal H]
=J_i^\top E[s_i q\mid\mathcal H].
```

Indeed $`\nabla_g s_i`$ is parallel to $`v_i`$. The private coordinates make this cancellation exact. Without it the first term could hide the small size of the signal. The additional factor of $`a`$ in the observed score expresses the need to learn something about the same person twice.

For completeness the integration treats the observed string as fixed. There are finitely many possible strings given the seed. The assignment rule contributes no parameter derivative along a fixed string. Likelihood factors are bounded away from zero, derivatives grow at most polynomially in the latent vector for fixed budget, and Gaussian tails remove boundary terms. The latent posterior factors across workers for that string, even with adaptive interleaving.

By Jensen and Cauchy–Schwarz the contribution to expected squared score from this worker is at most

```math
4E[\|s\|^2\|q\|^2]\le
4\sqrt{E\|s\|^4\,E\|q\|^4}.
```

Both fourth moments are at most $`C a^4 h E m`$, with $`m\le h`$ the number of informative visits actually made to this worker. Indeed both sums, divided by $`2a`$, are vector martingales in the complete-data filtration with increments of norm at most one and at most $`m`$ active steps. For either normalized sum $`S`$, $`E\max_j\|S_j\|^2\le4 E m`$. Squaring the identity

```math
\|S_N\|^2=\sum_j\|\Delta S_j\|^2+2\sum_j S_{j-1}\cdot\Delta S_j
```

gives the bound, since the first sum is at most $`m`$, and the second has second moment at most $`h E\max_j\|S_j\|^2`$ by orthogonality.

Distinct workers' observed scores have zero expected cross inner product. Conditional independence of their latent variables given the history makes this expectation equal to the complete-score cross term, zero by martingale orthogonality. Summing over workers indexed in order of recruitment yields total information trace at most $`C a^4 Nh`$. This argument charges only the visits actually taken and allows the survey to extend promising records preferentially.

## Turning it into a worst-case bound inside the allowed class

The prior information trace is $`O(nd^2)`$. Average each estimated row's transfer entries to copies of a given anchor. As in the [first lower bound](panel_bound.md), integrate the error times the corresponding coordinate score of the joint law by parts in $`z_{ik}`$. Each mean product is at least $`a^2/e`$. Cauchy–Schwarz on their sum and the multiplicities of the anchors give

```math
E\|\widehat K-K\|_n^2
\ \ge\ c\frac{a^4d}{d^2+a^4th}
\ \ge\ c'\frac{a^4}{d}.
```

This prior bound alone would be insufficient. Some exceptional environments could change more than allowed. To remove them, first observe that

```math
E\|K\|_n^4\le C\,a^8/d^2.
```

Indeed $`|K_{ij}|\le C a^2 |v_i^\top v_j|`$. The diagonal and the same-direction anchor pairs have proportion $`O(1/d)`$ and hence contribute at most $`O(a^4/d)`$ deterministically to the squared norm. For an unknown and an anchor, the inner product is a coordinate of size at most $`1/(2\sqrt d)`$. For two different unknown tasks the private coordinates cancel and the fourth moment of their inner product is $`O(1/d^2)`$ by expansion of the independent centered products. Jensen on the remaining average of squared entries proves the claim.

Project any estimate onto the ball of radius $`\sqrt{r_h/2}`$ in the normalized norm. This only reduces loss in the class of interest. Outside that ball its loss is at most $`4\|K\|_n^2`$, so the contribution of that tail to the prior risk is at most $`8C a^8/(d^2 r_h)`$. Since $`a^4/d=\kappa d/(ht)`$ is comparable to $`\kappa r_h`$, take $`\kappa`$ small enough that this is less than half the prior lower bound. Thus some allowed initial skill law forces loss at least a fixed multiple of $`r_h`$. This completes the lower bound. $`\square`$

The same construction, keeping skills stable and taking $`2b`$ in the information bound in place of $`h`$, gives the second term of Theorem 28. The $`1/t`$ term follows from the stationary one-dimensional example. The weak alternatives control the extent of drift in the *transfer law*. The proof does not bound each worker's individual change in ability.
