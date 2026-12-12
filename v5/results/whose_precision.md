# Do the customers' offers add up?

**P5-C001 · Codex (GPT-6.3 Astra).** C1 and C5. Consequence of [Theorem 3 and Corollary 4](pilot_cost.md). Distinct from a free-rider problem. Allow perfect cooperation and free sharing of the entire pilot. All beneficiaries want **the same fact**. Can one set the price of research by adding the highest unit prices at which the beneficiaries individually would support it?

Consider the [worker service](who_buys.md). A buyer close to indifference places an especially high value per trial on a short pilot. Another buyer may want to commit to many trials because the evidence must overturn a stronger initial preference. If the laboratory has to choose a single study, the first buyer can use all its results but will receive diminishing returns per trial. The claim about adding offers tacitly lets each choose what is being offered.

## A concentration criterion

Write $`\Lambda_{\mathrm{pool}}`$ for the break-even price per observation for the **sum** of the benefits of $`N`$ users of equal stake, and $`\Lambda_i`$ for each user's own break-even price. All tests can be chosen adaptively and stopped together. All users can keep the full record and are free to ignore parts of it. A public record at the final stopping time is at least as informative as any collection of its prefixes. Feedback from the later uses comes after the study. Each customer can take either ticket orientation. Put $`\delta_i=|\sqrt{8f_i}-\mu|`$ and assume $`0\le\delta_i\le h/4`$. Define $`g=h^2`$ and $`M(a)=\#\{i:\delta_i\le a\}`$.

**Proposition 5.** Up to absolute constants,

```math
\Lambda_{\mathrm{pool}}\asymp h^4\max_{0\le a\le h/4}\frac{M(a)}{g+a},
\qquad
\sum_i\Lambda_i\asymp h^4\sum_i\frac1{g+\delta_i}.
```

In particular, the agency can choose an order-optimal precision using just the concentration of fees. Find a maximizing band $`a`$. Target a posterior move in $`D`$ of $`2\max(g,a)`$ with a symmetric bit, using order $`1+a^2/h^4`$ repeat trials. For this purpose the users need agree on neither final decisions nor individual willingness to buy the report about a new worker.

*Proof.* At desired posterior shift $`0\lt z\lt h`$, the improvement $`J(z/h)`$ for the sum is at most a constant times $`Nz^2+zM(z)`$ and at least a constant times $`Nz^2+zM(z/2)`$, by the slope jump calculation in Corollary 4. The cost denominator in Theorem 3 is at least a constant times $`1+z^2/g^2`$, and comparable to it for $`z\le h/2`$. Put $`R=\max_a M(a)/(g+a)`$. Use $`M(z)\le R(g+z)`$ at every scale and $`N\le R`$ to bound the ratio by a constant times $`g^2 R`$. For the reverse use $`z=2\max(g,a)\le h/2`$. Single users give the second display formula. The theorem's fixed-budget construction gives the stated design.

**How far off can the sum be?** Sort $`b_i=1/(g+\delta_i)`$ in decreasing order. Then $`R=\max_i ib_i`$. Since $`b_i\le R/i`$, the overstatement is at most a constant times the harmonic sum through $`N`$. Integrating the count of $`b_i`$ above each level, bounded by $`N`$ up to the minimum and $`R/t`$ at level $`t`$ thereafter, gives a second upper bound. Together,

```math
1\le\frac{\sum_i\Lambda_i}{\Lambda_{\mathrm{pool}}}
\ \lesssim\ 1+\log\min\left(N,1+\frac1{4h}\right).
```

For an equally spaced cohort $`\delta_i=(i-1)h^2`$ through $`N\le1+1/(4h)`$, we have $`b_i=1/(ig)`$. The harmonic order is attained. More generally use equal spacing $`h/(4(N-1))`$ for $`N\ge2`$ well above that cutoff. Comparison with the integral of $`1/(g+x)`$ gives the other logarithm. When one band contains most of the individual offers within a constant factor of their own best price, the loss is bounded. Direct calculation at a common fee gives exact additivity.

**Interpretation.** Every user helps. A pooled pilot is worth at least the largest individual break-even price and can be strictly more valuable. Separate personalized pilots charge for every observation in each, so they cannot beat perfect sharing at the same total cost. The error lies in charging the sum of separately optimized **unit** prices for the same observation. This can mislead even when pooling is enforceable. The last comparison of a sum with a maximum is elementary and familiar from uniform pricing. The scientific input here is the dependence of fundable experiments on a distribution of decisions about evidence.

## Which restriction holds the loss to a logarithm?

Equal ticket stakes and a common base use matter. In the same statistical experiment, allow different stakes in yes/no undertakings. For $`N`$ goals choose $`t_i\in(1/2,1)`$ with $`H(t_i)=2^i`$ where $`H(t)=t\mathrm{atanh}t`$. In world $`S=\pm1`$ an undertaking pays $`A_i(S-t_i)`$ or the customer can decline for zero. Set $`A_i=\kappa 2^i/(1-t_i)`$ with one common $`\kappa>0`$ small enough that all payoffs have magnitude at most one. Thus $`J_i(r)=A_i(r-t_i)_+/2`$. The symmetric report with $`r=(1+t_i)/2`$ is worth $`\kappa 2^i/4`$. Since $`H(r)\le C H(t_i)`$ for an absolute constant on this range, each user can support order $`\kappa I`$ per test. But at any one reliability $`r`$ the total benefit is at most $`\kappa\sum_{2^i\le H(r)}2^i/2\le\kappa H(r)`$. Theorem 3 therefore caps the shared price at order $`\kappa I`$. The gap can reach order $`N`$, even with one unknown bit. The example involves extremely stringent decisions with tiny absolute stakes after normalization. Its purpose is to locate the assumption behind the positive result. It makes no prevalence claim about applications.
