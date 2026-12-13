# If a fact is missing, can someone profit by asking a single question?

**Theorem 229 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Earlier resale game](stake_market.md) · [A question tailored to a file](adaptive_question.md) · [Many purposes](entry_uses.md)

An auditor sees a market that appears to have exhausted every profitable investigation. How much does that say about what its customers actually know? Consider an institution able to assess a prior judgment, such as whether the reliability of a particular forecast exceeds a chosen standard. It can sell **one** answer, decided before knowing the customer's next task. We will derive what unresolved uncertainty makes entry worthwhile. No assumption about the internal structure of the existing files is needed.

A risk $`t\in[0,1]`$ has **any** prior distribution. A customer will face opportunities of total weight $`M>0`$ to earn $`t-p`$ or decline, with $`p`$ uniformly distributed and independent. Opposite transactions earning $`p-t`$ can occur in any proportion, even depending on $`p`$. All opportunities must be decided before informative settlement. The same decisions cover random profits with these conditional means given the risk, offers and information. Use ordinary money here.

Write $`Z`$ for the records the buyer already obtains and $`s^2=E\,\mathrm{Var}(t\mid Z)`$. These records can be arbitrary signals, including judgments or evidence from an earlier stage of inquiry. After seeing them the optimal action compares $`p`$ with $`E[t\mid Z]`$. Ignorance costs $`Ms^2/2`$ by integrating the triangle between that prediction and the truth. Thus a gain of $`g`$ in mean squared accuracy is worth $`Mg/2`$. This is the predictive quantity the customer can then take into a different decision entirely.

## Entry at posted terms

For any fixed current record there is a common comparison $`1_{\{t>u\}}`$, with $`u`$ selected using the law but **without** the realized record, worth at least

```math
                         \frac{\sqrt3}{2} M s^3
```

in addition to the record, in the sense of a supremum over cuts. The constant cannot be increased. A uniform random cut has at least this much value on average if the buyer sees the cut and always receives its result.

If any such license can be produced at cost at most $`K`$, and nobody can improve profit by more than $`e`$ by entering at the current posted terms, then

```math
                   s\le\left[\frac{2(K+e)}{\sqrt3 M}\right]^{1/3}.
```

Indeed the buyer could add the new offer to its current optimal bundle. A price strictly below that incremental benefit forces the buyer to purchase the entrant in some bundle. The same argument works if a seller already selected can add the comparison to its own product at the indicated extra cost and raise its price. It does not require diminishing returns to information. With buyer optimization error at most $`\tau`$ before and after entry, add $`2\tau`$ to the numerator's cost allowance inside the parentheses with $`K+e`$. If the seller pays per answer, use total cost over the same deployment as the demand.

**Proof of the sharp guarantee.** Given a fixed record value, write $`\sigma^2`$ for conditional variance, $`\pi_u`$ for the chance of exceeding $`u`$, and $`d_u`$ for the difference of the two conditional means, taken as zero for a missing group. The reduction in variance is $`\pi_u(1-\pi_u)d_u^2`$. Integrating the covariance with the indicator gives

```math
        \int_0^1 \pi_u(1-\pi_u)d_u\,du=\sigma^2
```

since $`t=\int_0^1 1_{\{t>u\}}du`$. Meanwhile

```math
        \int_0^1\pi_u(1-\pi_u)\,du
        =\tfrac12 E|t-t'|\le \sigma/\sqrt3
```

for a conditionally independent copy $`t'`$. The equality counts thresholds separating the two draws. For the inequality let $`Q`$ be the conditional quantile function. The half mean difference equals $`\int_0^1 (2x-1)Q(x)\,dx`$ by ordering two independent uniforms. Subtract the mean and apply Cauchy–Schwarz. A second application to the covariance identity proves an integrated variance reduction of at least $`\sqrt3\,\sigma^3`$. Average over records and use convexity in $`\sigma^2`$.

For sharpness, take small $`h>0`$, draw $`Z`$ uniformly on $`[0,1-h]`$, then $`t`$ uniformly on $`[Z,Z+h]`$. Every conditional variance is $`h^2/12`$. The conditional mean difference for an interior split is $`h/2`$. Both inequalities are equalities for the integrated gain. For any fixed cut its gain is at most the integrated gain divided by $`1-h`$, by changing variable from interval start to distance of cut from the start. Let $`h`$ tend to zero.

## Even one cut that works against all alternative bundles

If incumbents can change prices after observing what a newcomer proposes, the previous argument cannot assume which bundle the buyer will use. Let $`Z_*`$ now contain **all** incumbent signals, in their joint law, and $`s_*`$ be the corresponding root mean squared error. Prices must precede revelation and cannot signal the true risk. There exists, up to arbitrary approximation, a common cut whose additional value is at least

```math
                         \frac23 M s_*^3
```

on **every** subset of the offers simultaneously, even with complementarities. This suffices to force a sale at any strictly lower price against every repricing. It gives the analogous bound $`s_*\le[3(K+e)/(2M)]^{1/3}`$ under no profitable entry with such commitments. An additional error in optimal pricing or buyer choice enters as an additive monetary slack.

**Proof.** At any later price $`p`$ write $`\ell(p)`$ for the expected shortfall against exact knowledge given all incumbent information. It is nonnegative and integrates to $`s_*^2/2`$. A subset cannot do better. Given just the new comparison at $`u`$, one can act as if $`u`$ were the later price. This loses at most

```math
       C(u,p)= E[|t-p|\,1_{\{t\ {\rm between}\ u\ {\rm and}\ p\}}],
```

including endpoints. With both sources one can always ignore the new result. So the incremental value per unit of demand is at least $`\int_0^1[\ell(p)-C(u,p)]_+\,dp`$ against **any** subset. This common lower bound is zero for $`u`$ outside the unit interval. Average it over $`u`$. For each $`p`$ use just the signed difference on $`|p-u|\le d`$, allowing $`u`$ outside. The gain is bounded below by $`d s_*^2-d^3/3`$. Indeed for fixed $`t`$ the integral of the error term over such $`p,u`$ is at most $`\int_{-d}^d|x|(d-|x|)\,dx=d^3/3`$. Set $`d=s_*`$. This proof uses no density bound on the prior.

## Why the two conclusions differ

Let $`t`$ be a fair bit. Two incumbent licenses contain an independent fair bit and its XOR with $`t`$. Each alone is worthless, and together they give perfect forecasts. At prices both above total buyer value, neither sells and neither can improve by changing price alone. Suppose a new seller can enter at positive cost and everyone then posts prices again. Any informative comparison of this risk reveals it fully. In the resulting price game, all three asking zero is an equilibrium. A seller charging anything positive is redundant. An uninformative entrant need not earn anything either. Thus an equilibrium with entry deterred and the buyer entirely ignorant exists. The **collection** knows everything. At frozen incumbent prices a newcomer could instead earn nearly $`M/8`$ before cost.

This example uses an unrestricted complementary technology and a particular continuation equilibrium. It does not apply to the [ordered signals of T171](stake_prices.md). Its point is that a right to offer a question at existing terms can determine **who** actually gets to know the fact.

The analysis uses standard conditional variance, the mean absolute difference and elementary pricing incentives. The proposed contribution is the sharp guarantee for an institution able to market a single assessment of an arbitrary risk, and the simultaneous guarantee even when which incumbents matter can change. Whether the institution can acquire the answer cheaply is a [separate substantive condition](entry_uses.md).
