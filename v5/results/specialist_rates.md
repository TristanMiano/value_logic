# What does it cost to measure freedom of choice?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C7. Read [the model and Theorem 33](specialists.md) first.

If interests are continuously distributed, the specialists who price the cost of delegating have probability zero. Can ordinary customers teach the office what would happen anyway? Yes, but in the uniform market the accuracy of that lesson scales as the **cube root of regret**, even though the review prices themselves are forced to within **square root** error on average. Both powers are sharp. A few deliberately included specialties can be more valuable than another round of general assignments.

## Imperfect decisions and a check on what is being measured

Write $`e(w)`$ for the expected loss of the observed acquisition and implementation rule relative to the joint optimum, conditional on priorities in the original uniform fee market. Assume no private side information about what is achievable. On either side of the correct threshold a mass $`b`$ of wrong acquisition choices costs at least $`b^2/2`$, by packing them against that threshold. Therefore the total probability of a wrong purchase decision conditional on $`w`$ is at most $`2\sqrt{e(w)}`$. Any weight in $`[0,1]`$ on the transaction has this error bound in conditional mean.

If the two populations $`P,S`$ have mean losses at most $`\epsilon_P,\epsilon_S`$, the receipt formula estimates optimal $`D_G`$ with bias bounded by $`2d(\sqrt{\epsilon_P}+\sqrt{\epsilon_S})`$, simultaneously for every new fee law, assuming the underlying opportunities transport. For each fixed law, using independent samples adds expected absolute error at most $`(d/2)(n_P^{-1/2}+n_S^{-1/2})`$ by the variance bound. No smoothness of plans is needed.

What if the target is the cost of exchanging the **actual** imperfect rules? Consider the original fee law and uniform $`P`$. Let $`y(w)`$ be the mean physical gain of the rule including zeros. Its exchange loss is still $`E[(w-u)\cdot y(w)]`$, possibly signed. The error relative to $`D_1`$ is $`O_m(\sqrt{\epsilon_P})`$. To see this, transferring any such rule gives

```math
U(w')\ge U(w)-e(w)+(w'-w)\cdot y(w),\qquad U=h^2/2.
```

Use the rays from Theorem 33. The projection $`(F-u)\cdot y(w)`$ lies between the backward and forward difference quotients of $`g`$ at scale $`\delta`$, enlarged on both sides by $`e(w)/\delta`$. In $`[\delta,1-\delta]`$ its distance from $`g'(r)`$ is thus at most $`g'_+(r+\delta)-g'_-(r-\delta)+e(w)/\delta`$ almost everywhere. All slopes have magnitude at most one. Monotonicity bounds the integral of the derivative difference by $`4\delta`$ in Lebesgue measure, hence $`4d\delta`$ under the ray density. The two end strips cost at most $`4d\delta`$. Multiply by $`r\le1`$ and average. Taking $`\delta=\sqrt{\epsilon_P}`$ for small losses proves the bound. The same argument with $`U=h`$ covers measured errors in a separate free-review population. Competence at the old prices alone does not guarantee competence under a new law.

## How the answer depends on the population

For the rest of this note take $`P`$ to be a **known** Dirichlet law with parameters $`\alpha_i>0`$, total $`T=\sum_i\alpha_i`$, mean $`u=\alpha/T`$ and smallest parameter $`a=\min_i\alpha_i`$. Both clients drawn for delegation have this law. Keep $`m,\alpha`$ fixed. The covariance identity

```math
D(U)=E_P[(w-u)\cdot\nabla U(w)]
```

continues to hold for $`U=h`$ (free access) and $`U=h^2/2`$ (uniform fee). Only tangential derivatives are used. These are optimal delegation losses. The specialist formula need not hold for this changed population.

**Theorem 34.** Suppose one can read the entire conditional acquisition rule for each $`w,f`$, without the later private decisions. Among all such rules with mean regret at most $`\epsilon`$, the best worst-case absolute error for recovering **either** $`D_0`$ or $`D_1`$ has order

```math
\rho_a(\epsilon)=
\begin{cases}
\epsilon^{a/(a+2)}&a<2,\\
\sqrt{\epsilon\log(1/\epsilon)}&a=2,\\
\sqrt\epsilon&a>2 .
\end{cases}
```

With exact optimizing customers and just $`n`$ independent records of weights and the purchase **bit**, with the fees redacted, the minimax mean absolute error for $`D_0`$ is of order $`\rho_a(1/n)`$. The same holds for $`D_1`$ given **two** independent purchase bits for each sampled weight vector. These are separate observation contracts. In particular, a lower bound for redacted records need not survive disclosure of the exact quotes.

**Proof of upper bounds.** Work in coordinates $`w_1,\ldots,w_d`$ with $`w_m`$ dependent. Let $`p`$ be the density and $`V=w-u`$ the tangent field. Choose a smooth cutoff $`\chi`$ given by the product over all coordinates of $`\eta(w_i/\tau)`$, with $`0\le\eta\le1`$, zero below one and one above two. Removing the edge costs $`O(\tau^a)`$ in $`D`$ because the projections are bounded and coordinate marginals are beta. On the interior, integration by parts gives

```math
\begin{aligned}
E[\chi V\cdot\nabla U]&=-E[U L_\tau],\\
L_\tau&=V\cdot\nabla\chi+
\chi\left[T-1-\sum_{i=1}^m\frac{(\alpha_i-1)u_i}{w_i}\right].
\end{aligned}
```

The bracket is $`p^{-1}\mathrm{div}(pV)`$, using $`\sum V_i=0`$. Lipschitz $`U`$ suffices by ordinary one-dimensional integration on coordinate lines. The cutoff derivative costs $`O(1/\tau)`$ on its strips. Bounding each reciprocal term on the retained region by its marginal second moment yields

```math
E L_\tau^2\ \le\ C_\alpha\left(1+\int_\tau^{1/2}z^{a-3}\,dz\right).
```

For a uniform law the reciprocal terms vanish, but the cutoff derivative remains. For a nearly optimal office, replace $`U`$ by conditional purchase mass or conditional mean fee paid including zeros, respectively. Their root mean square errors are at most $`2\sqrt\epsilon`$. Cauchy–Schwarz now gives the upper rates with $`\tau=\epsilon^{1/(a+2)}`$. For redacted observations use a bit for $`h`$ or half the product of two bits for $`h^2/2`$. Averaging the negative weighted observations gives the same calculation with standard deviation at most $`\sqrt{E L_\tau^2/n}`$. This procedure need never fit a high-dimensional menu.

**Proof of lower bounds.** Compare $`h_0=1/2`$ to $`h_1=1/2+q(z)`$, where $`z=w_i`$ for a coordinate attaining $`a`$. Include the constant plan in both markets. Let $`c=1/8`$. The following are genuine support functions.

* If $`a<2`$, take $`q=c(\tau-z)_+`$. Its two affine pieces take values in the allowed range after adding $`1/2`$, so use their vertex values as plans.
* For $`a>2`$, take $`q=c\sqrt\epsilon(u_i/2-z)_+`$. Again two affine pieces suffice.
* For $`a=2`$, take $`q=c\tau^2/(z+\tau)`$. Use all its tangents plus the constant plan. The tangents of $`h_1`$ are at least $`1/2-c`$ at the vertices and at most $`1/2+c`$ there for $`\tau\le1`$, by convexity and the slope bound. Their closed convex hull together with zero is feasible.

For the first case $`E q^2\asymp\tau^{a+2}`$ while the change in $`D`$ is of order $`\tau^a`$. Indeed the free integrand for the difference is $`(z-u_i)q'(z)`$ on $`z<\tau`$ and the paid one multiplies this by $`h_1`$. Take $`\tau<u_i/2`$. For the second case squared separation of the prices is of order $`\epsilon`$ and both changes are of order $`\sqrt\epsilon`$. On the fixed interval $`z<u_i/2`$ the projected derivative is uniformly positive in units of $`\sqrt\epsilon`$ and zero elsewhere. A constant slope over the whole simplex would give zero free loss. The change of slope is essential.

For the critical case, on $`[\tau,u_i/2]`$ the marginal density is comparable to $`z`$, the squared perturbation to $`\tau^4/z^2`$ and the projected derivative to $`\tau^2/z`$. The remainder contributes $`O(\tau^4)`$ to the squared price difference and $`O(\tau^2)`$ to the derivative integral, including the possible opposite sign away from the edge. Thus the two orders are $`\tau^4\log(1/\tau)`$ and $`\tau^2\log(1/\tau)`$. Taking $`\tau`$ a small constant times $`(\epsilon/\log(1/\epsilon))^{1/4}`$ suffices.

In all cases the **same** purchasing rule at threshold $`1/2`$ costs $`E q^2/2`$ in the second market if customers use that market's best plan once admitted. Constants can be taken small enough to meet the budget. No decoder from the purchase rule can separate the two worlds. For the sample version use the same alternatives with a small constant times $`1/n`$ in place of $`\epsilon`$. Conditional purchase probabilities are bounded away from zero and one. The joint relative entropy is at most $`C n E q^2`$ even with two independent bits, hence total variation stays bounded below one. A test choosing the closer value gives the claimed two-point lower bounds. $`\square`$

## When is it worth including specialists?

**Corollary 35.** Return to uniform $`P`$. With $`n`$ general and $`k\le n`$ additional specialist records in the redacted design, the sharp error for either target with the corresponding bit counts is

```math
\asymp_m\ \min\{n^{-1/3},k^{-1/2}\}.
```

Allow $`k=0`$ by interpreting the second term as infinity. Use the better of Theorem 34 and the difference of the two sample means from Theorem 33 (use half a pair product for a bill). For a matching obstruction use the first construction in Theorem 34 with $`\tau`$ a small constant times that minimum. Squared price separation is of order $`\tau^3`$ among ordinary clients and at most $`C\tau^2`$ among specialists. The latter order is attained because one face sets $`z=0`$. Thus the total information is bounded by $`C(n\tau^3+k\tau^2)`$ and the target moves by order $`\tau`$.

Likewise if competence is measured over the mixture with specialist share $`\lambda\le1/2`$, the sharp error from a readable acquisition rule is $`\asymp_m\min\{\epsilon^{1/3},\sqrt{\epsilon/\lambda}\}`$. Apply the same proof to mean regret in the two groups, with $`\tau^3+\lambda\tau^2`$ in place of total information. At fixed small regret, specialist coverage much below $`\epsilon^{1/3}`$ cannot improve the worst-case order. The design makes the cost of missing a priority explicit even though that priority has mass zero in the population whose freedom we are measuring.

## What should the office actually buy?

There is a distinction between pricing freedom and using that estimate. Suppose the only decision is whether to let a random client choose on a peer's behalf or to pay a known cost $`b`$ for individual discretion. The gain from paying is $`D-b`$. If the estimate has absolute error at most $`r`$, pricing at the estimate costs at most $`r`$ in regret and changes no decision more than $`r`$ from indifference. For the lower-bound pair, put $`b`$ halfway between the two true losses. Near-indistinguishability forces order $`r`$ worst-case loss at the corresponding scale, including for a randomized decision. This is a consequential test of the measurement. If one central planner can design a **single optimal** rule for everyone, the relevant cost is the different quantity $`EU-U(u)`$. Asking customers at the *mean* priorities then replaces asking specialists. [What to disclose to a judge](priorities.md) gives the general calculation.

The mean-derivative strategy is standard. [Yu's boundary analysis](https://pweb.fbe.hku.hk/~pingyu/WorkingPapers/ADE.pdf) already warns against expecting regular rates at a positive-density boundary, and [Chen and Gao](https://arxiv.org/abs/2507.12673) study functionals on lower-dimensional sets. What needs checking separately here is that the competing regressions really come from feasible choices with bounded gains, that tiny *commercial regret* suffices in place of direct price measurements, and how many exceptional customers change the answer. These are self-checked comparisons. Unknown or strategic weights, noisy outside options and specialist treatment effects could change the calculation.
