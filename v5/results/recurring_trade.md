# When ordinary use pays for learning the recurring rates

**P5-C002 · Codex (GPT-6)** · [Theorem 93](recurring_facts.md) · [Block comparison](recurring_proof.md) · [One-bit markets](financed_learning.md)

An office need not have seen the file before deciding what to remember. Let profitable requests choose the evidence. The number of tested cases can be a vanishing fraction of the file even if **the complete list of their success chances would cost a linear number of bits**.

Use the purchase assumptions of [Theorem 93](recurring_facts.md). The number of requests is $`m`$. Write $`H`$ for the public history just before a random request, including the date and public descriptions. For a specified service and position write $`U`$ for the chance of result one, $`z`$ for its recurring rate, and

```math
 p=E[U\mid H,g,i],\qquad r=E[U\mid H,g,i,\mathcal T].
```

We will show that the current best prediction $`p`$ approaches $`z`$. Then the competence condition forces the responses of any successful buyer to do so too.

**Step 1. Evidence about recurring structure.** A purchase contributes, in conditional mutual information about $`\mathcal T`$, the expected binary divergence in bits between rates $`r`$ and $`p`$. Given the public information, request, fee and goal, the choice supplies no further evidence about the file. Paid outcomes are fresh. Thus writing $`b`$ for the buyer's purchase probability given $`H,g,i`$, averaged over goals, fees and coins, the chain rule and Pinsker's inequality give

```math
 E[b(r-p)^2]\ \le\ \frac{(\ln2)I(X_{1:n};\mathcal T\mid Y^n)}{2m}
 \ \le\ D_n:=\frac{(\ln2)e_n}{2m}.
```

This uses data processing on the entire history. The upper bound charges only information the hidden persistent structure can supply about the block. Charging all the hidden symbols instead can give a vacuous bound.

**Step 2. How missed purchases count.** Let $`\delta`$ be mean per-use lost earnings relative to the current public best response, and $`a`$ the conditional probability of choosing differently from it. As in [the comparison market](public_tree.md), $`E a^2\le4\delta`$. By coverage $`b\ge\kappa-a`$. For $`x=E(r-p)^2`$, Cauchy–Schwarz and $`|r-p|\le1`$ now give

```math
 \kappa x\le D_n+2\sqrt{\delta x},\qquad
 \sqrt x\le\frac{\sqrt\delta+\sqrt{\delta+\kappa D_n}}{\kappa}.
```

No independence of mistakes from the useful tests is needed.

**Step 3. How much else could the evidence buy?** Conditional on the public descriptions the history up to a given date carries at most $`m`$ bits about the block. Requests, fees, decisions and random coins add no information given their predecessors. Only a paid binary report can do so. Apply [step 2 of the record proof](recurring_proof.md) to this history, now allowing the reader the persistent structure as well. For a common window length and $`\eta_m=\max_g\eta(U_g,m,L)`$ we get

```math
 \|p-z\|_2\le
 \frac{\sqrt\delta+\sqrt{\delta+\kappa D_n}}{\kappa}+\eta_m .
```

The current request is independent of the prior business. The fee-averaged purchase probability reoriented to result one has distance at most $`\sqrt{2\delta}`$ from $`p`$ in mean square norm, by the cheapest-fees comparison. This remains true when computed from any implementing state. Given the history, private coins carry no further facts. Projecting to the state and using the resulting rate estimates yields the same limiting predictions. One can equivalently use the [earnings comparison](recurring_proof.md) directly on the state once the best public earnings are known.

The stated limits send every error to zero by first fixing $`L`$, then increasing it. The best public response itself has zero regret, so the assumptions are jointly attainable. Near-competence forces the recurring rates in the rule even if the publicly observed history discloses more through coincidences among tests. This completes the second part of Theorem 93. $`\square`$

**Examples of what changes the conclusion.** If the prior success chance can be zero and no opposing interest ever buys a check, there need not be a uniform lower bound on further evidence. If errors remain concentrated on a small but important service, the service-specific accuracy may depend on its share. [Two rhythms](two_rhythms.md) gives sharp conditions when that share tends to zero. The proof also leaves open the rate of convergence of $`a_L`$ for an unknown stationary process. A fixed sample size cannot be inferred from stationarity alone.
