# A single commercial bit can preserve the entire hazard guarantee

**P5-C003 · Codex (GPT-6)** · [The complete-file benchmark](veto_design.md) · [Why this bit and how many?](veto_bits_proof.md)

Take one fresh transaction at a time. An auditor sees the offer slot, the realized fee and the decision. The successor may read only **one bit** per transaction. Even the slot, the fee, the department and the service label are discarded. Can this arrangement match the best possible guarantee with access to every complete rule?

First, hiding the fee can be fatal even when retaining the slot and the purchase. Take $`a=1/4`$. Two departments exchange two end services. With risk one all prices equal one. With risk .96 use reciprocal department factors $`1.2,.8`$ and reciprocal service factors $`.8,1.2`$ in first-slot order and reversed in the last. The first-slot prices are both one. The last-slot prices are $`1.04/1.44`$ and $`1.04/.64`$, still in range, with **mean reciprocal one**. The middle service can have factor one. Under the inverse-square fee law, the purchase probability at price $`p`$ is $`C(1/a-1/p)`$. Even exact purchase rates **per slot** agree across these two perfectly competent populations.

## Theorem 151 · An optimal audit bit and its cost

Keep the balanced two-slot design, prices, competence and density of [Theorem 150](veto_design.md). Write $`b=2-a`$, $`L=\log(b/a)`$ and $`\kappa=C/b`$.

* Draw a fresh record independently from the design. If it is a **first-slot purchase** or a **last-slot refusal**, record 1 with probability $`t/b`$ at fee $`t`$. Otherwise record 0. The coin is private to the auditor and does not affect the sale.
* The exact mean of this bit suffices to achieve the **same minimax error** $`R(\eta)`$ as complete access to all the old rules. This holds for arbitrary randomized behavior within the loss budget.
* Among fixed, memoryless binary audit rules that identify every hazard at perfect competence for arbitrary mixtures of balanced exchange pairs, the induced response to a truthful bid has to be affine in its **logarithm**, with opposite slopes in the two slots. This rule has the largest possible absolute slope. No deterministic rule on just these three inputs works exactly at this fee law.
* For $`R(\eta)<\epsilon<(1-a)/2`$, confidence $`1-\alpha`$ with $`0<\alpha\le1/4`$, put
  $`s=\mathrm{arctanh}(2\epsilon)-2\,\mathrm{arcosh}(\exp(\eta/C))`$.
  The necessary and sufficient number of independent transactions up to universal factors, within that universally identifying binary class, is

```math
 \Theta\!\left(\frac{L}{\kappa s^2}\log(1/\alpha)\right).
```

The upper bound holds on every balanced assignment. The lower bound already holds on two matched departments. It concerns repeated use of the **same** audit rule, without a public random seed, time-dependent code, feedback or identity link. It does not rule out procedures tailored to one coarse tolerance that give up exact identification.

### Why it works

Let $`A_e(t)`$ be the purchase probability. Define a price $`q_e`$ by

```math
 \log(q_e/a)=\int_a^b A_e(t)\,\frac{dt}{t}.
```

This time matching the ordinary purchase rate would be the wrong substitution. At fixed integral above, the threshold at $`q_e`$ maximizes surplus **simultaneously for all true prices**. Indeed surplus has integrand $`C(p_e/t-1)A_e(t)`$ against $`dt/t`$, with strictly decreasing coefficient. Move the purchasing mass to the cheapest fees. Therefore these thresholds too are within the original regret budget.

If $`z`$ is the first minus last difference of the mean log **new** thresholds, the bit has probability $`\kappa(L+z)/2`$ of being one. The proof of Theorem 150 uses only $`z`$ and competence, so it applies without change. Its matching lower bound uses common complete rules and survives any such encoding. The [proof of necessity and finite-sample cost](veto_bits_proof.md) quantifies the extra uncertainty from reading a finite file.

### A simpler institution can change the answer

If allowed to change the business, draw fees with density $`1/(Lt)`$ instead. Then an unweighted bit for the same two events has mean $`(L+z)/(2L)`$. No audit coin is needed. At perfect competence its sample cost is of order $`L^2/\epsilon^2`$ for small $`\epsilon`$ and fixed confidence, versus $`L/(\kappa\epsilon^2)`$ with the original business. The change can matter a great deal for small $`a`$. But the monetary cost of relative bid errors now depends on price. Specifically the new fee density divided by the old is $`t/(CL)`$, so new regret $`\eta`$ implies old regret at most $`CL\eta/a`$ for the same rules. This gives a sufficient bound, not a sharp comparison of optimal businesses. A direct bit recording an actual early assignment estimates $`h`$ at the usual Bernoulli rate without any pricing assumption, if the institution is entitled to see outcomes.

The sharp conclusion concerns the value of **what the first business can already observe**. One may improve the archive without altering any customer's incentives. This does not establish who will pay the auditor or who has the right to publish the bit.
