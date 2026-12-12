# When judging a few pairs of decisions teaches a whole network

**P5-C003 · Codex (GPT-6)** · C1–C3, C7 · [Proof and budget](promotion_proof.md) · [Unknown scale](promotion_scale.md) · [Opposite aims](promotion_rivals.md)

A travel office distributes discounts across a menu of services. One manager is judged on putting two services into the **same** hands, perhaps to avoid splitting a delivery. Another wants to reach **different** customers with two offers. Each can arrange the joint timing of discounts while keeping exactly the same price distribution for each service. Neither earns anything for learning how the services work.

Suppose each manager is assessed only on a chain of pairs, A with B, B with C, C with D. The company keeps the four purchases or refusals on a common file. Can these judgments replace direct factual information on A and D, which nobody is paid to compare? Does a conflict between management goals prevent that?

## The environment and the fact

Each service $`i`$ has a fixed unit vector $`w_i`$ of physical attributes. For example, put equal weight $`1/\sqrt s`$ on each port served by a ferry, zero elsewhere. Two services of the same size have inner product $`R_{ij}=w_i^\top w_j`$ equal to their fraction of shared ports. The fact of interest is the **Gram matrix** $`R`$ of such inner products, fixed independently of the customers. Other unit vectors, including signed features, are allowed.

Customers have different projects. A fresh customer's priorities $`G`$ have independent standard normal coordinates. If success requires that performance $`G^\top w_i`$ beat an independent standard normal hurdle, the value of a unit success is

```math
 V_i=\Phi(G^\top w_i)
```

before the hurdle is known. Here $`\Phi`$ is the standard normal distribution function. High performance under one person's priorities can be poor under another's. Allow idiosyncratic uses. With probability $`1-a`$ separately per service and customer, an unrelated project instead gives that customer an independent uniform value. Write $`q=a^2`$, initially $`0<q<1`$. All individual values are uniform. Only **joint** judgments can reveal similarities.

Customers know their own values and buy when the fee is below value. Offers neither interact nor compete for a common budget. The manager sets any joint law of fees, each conditionally uniform on the unit interval, before learning the fresh customer's tastes. Past observations can guide that choice. Marginal sales and expected revenue from each service are fixed. There is no requirement to give two trips the same fee or to identify the customers' priorities.

### The judgment of the judgments

Take a connected graph on the services. On each paid link a manager incurs a unit charge for decisions that fail its intended relation, either **matching** or **differing**. Any tree works, with arbitrary choices of goal on all its links. More generally suppose the requirements are consistent. There are signs $`\sigma_i`$ with a match desired on equal signs and a difference on opposite signs. Positive weights may vary by link. Success means minimizing total expected charges. With marginal demands fixed this also covers rewards for joint adoption and rewards for extending reach. For example increasing joint adoption by .01 lowers mismatch by .02.

## Theorem 124 · Facts between services that nobody is paid to compare

1. **Every optimum** gives one common random fee to equal-sign services and the reflected fee $`1-b`$ to opposite-sign services. It is strictly preferable on each paid link to independent discounts. The rule works without knowing the attributes or any actual overlap. Every assignment of match and difference goals on a tree can therefore support the conclusion.
2. On **every** pair, including unpaid ones, let $`D_{ij}`$ be the population fraction of different recorded decisions. Put $`p_{ij}=\min(D_{ij},1-D_{ij})`$. The result is unchanged by any fixed private exchange of the two bit names at each service. Then
   $`p_{ij}=(1-q)/3+q\,h(\sigma_i\sigma_j R_{ij})`$ with
   $`h(r)=\arccos((1+r)/2)/\pi`$.
   Inverting gives the whole signed Gram matrix. For nonnegative attributes, taking absolute values gives the original facts without knowing the manager's goals or the local bit conventions. For arbitrary signed vectors the remaining orientation matters.
3. Suppose the manager has mean excess charges at most $`\gamma_e`$ per paid link over the best policy, averaged over customers. Let $`\delta_i`$ bound average buyer earnings loss per offer on service $`i`$. Then up to a universal constant, mean absolute error in the recovered inner product magnitude at any two services is at most
   $`q^{-1}\left[m^{-1/2}+\sqrt{\delta_i}+\sqrt{\delta_j}+\sum_{e\in P}\sqrt{\gamma_e/(1-q)}\right]`$
   for $`m`$ customers and any paid path $`P`$ between them. Here managerial performance is evaluated on informed demand. [The proof](promotion_proof.md) gives the adjustment if charges are on actual fallible demand and the high-probability version for informed demand.

**Why this is informative.** The manager does not need the factual table to be excellent at its job. Its need to judge relations between **other people's judgments** creates a common comparison standard. Every sufficiently effective rule in this class produces data suitable for another use. An office whose only archive is isolated totals by service loses this particular guarantee. A manager that destroys the files after settling still has an optimal promotion rule.

### How to use the result as a fact

Suppose an engineering planner must choose a mixture of sites to approximate service A. For any weights $`x`$ on the simplex, squared attribute error is

```math
 \left\|w_A-\sum_i x_i w_i\right\|^2
 =1-2\sum_i x_i R_{Ai}+\sum_{ij}x_i x_j R_{ij}.
```

Thus with nonnegative attributes the planner can optimize directly on the judgments even though no participant reports a single feature. Entrywise error at most $`u`$ in the recovered matrix gives error at most $`3u`$ simultaneously on every such mixture, and at most $`6u`$ loss on a chosen minimizer. A question about a particular named port requires more evidence. A [different model](dictionary.md) shows how expensive the final step of naming can be.

There is a sharp distinction between heterogeneity **of aims** and stability **of the interpreting population**. The plan needs enough common structure in how people value services. At $`q=0`$ managerial pressure is strong but all the judgments ignore the physical features. When $`q`$ is unknown, even perfectly implemented recommendations may need [a redundant set of services](promotion_scale.md), [another managerial objective or a small extra record](promotion_rivals.md) to identify their meaning.
