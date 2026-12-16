# The gain from a new concern and a cheaper substitute

P7-C003 · Codex (GPT-6) · [Threshold theorem](invitation.md) · [Tests](adoption.md)

**The pressure on strength and the freedom over content are both exact.** In the [directed model](invitation.md) a positive aligned equilibrium can point along *any* eligible direction. Here the threshold, the intensity that maximizes the founders' gain and the gain from replacing the arrangement with a different price are all explicit.

## How many need to move together?

Take equal traffic M/(N − 1) in each direction between distinct residents and price c. A group of k out of N members tries the same previously neutral increment b. Write $`r=(k-1)/(N-1)`$ and $`y=\|b\|^2`$. Their gain each is

```math
U_k(y)=\tfrac12(Mrc-1)y-\tfrac14 Mr y^2.
```

Positive gain is possible just if Mrc exceeds one. The submatrix test in [the theorem](invitation.md) excludes even asymmetric gains for all participants at lower volumes. The best common y is $`[c-1/(Mr)]_+`$ clipped at the squared radius for k above one. If the group can revise individually within itself, a positive symmetric best-response level requires Mrc above **two**, with $`y=c-2/(Mr)`$ subject to the same cap. A joint increase moves both factors in every dot product. A unilateral one moves only one. Near zero the extra income is quadratic in the common magnitude, so its marginal gain under a joint increase is twice as large. The individual practice cost has the same marginal effect either way.

With N = 12, M = 20 and c = .25, four can profitably start. A group of five still cannot sustain this privately by founder decisions alone. Six can. For the full population the founder optimum is .20 in squared strength, gaining .20 per person. Stable individual approval supports .15, gaining .1875 each. Every holder at this second level would give up .075 on a private menu to preserve control over the original rule. It is the change of criterion that makes retention valuable.

**Admission of the rest.** A positive founding coalition can recruit other agents by voluntary revision without a teacher explicitly assigning them any weights. In the symmetric market the founder game has the exact potential

```math
V=-\tfrac12\sum_i\|b_i\|^2+
\frac M{N-1}\sum_{i<j}\left(\tfrac c2 z_{ij}-\tfrac14 z_{ij}^2\right).
```

A unilateral change moves V by the voter's own gain. Rewriting the norm sum in pairs gives, up to a constant,

```math
V=-\sum_{i<j}
\left(\frac M{4(N-1)}(z_{ij}-c+2/M)^2+
\frac{\|b_i-b_j\|^2}{2(N-1)}\right).
```

Thus when the positive stable level is feasible it is globally maximizing for any common direction. A very different statement would be that the level is the best for group welfare. The preceding payoffs distinguish them.

For the stated parameters every equilibrium is unanimous. Write $`d=b_i-b_k`$. Subtract the two individual gradients and take their inner product with d. The result is

```math
-\left(1+\frac M{2(N-1)}(c-z_{ik})\right)\|d\|^2
-\frac{M}{2(N-1)}\sum_{j\ne i,k}\langle d,b_j\rangle^2 .
```

At an equilibrium this must be nonnegative, since each can propose the other's vector. The first parenthesis is positive for $`R^2<c+2(N-1)/M`$, true here. Thus d vanishes.

Sequential exact best replies with every resident visited once per sweep converge from a positive coalition on a ray to the positive shared level. Each move raises the bounded potential by at least half its squared length by strong concavity. Steps vanish, so continuity across bounded gaps between visits makes every limit point an equilibrium. The only possibilities on the ray are zero and the positive common level. Vanishing steps preclude switching between neighborhoods forever without another limit point. After a sweep with at least two original supporters all entries are positive. If the magnitudes were approaching zero, each new best reply would exceed the current minimum by a factor uniformly above one for small enough entries, by the reply formula and Mc > 2. This excludes convergence to zero. No claim of convergence to that level is made for arbitrary directed markets.

## Who wants a better tariff?

Consider a prepaid license. Set usage charges to zero. Keep former expected transfers at the level before amendments by a fixed payment from each buyer to each maker, independent of use. For an original user the formerly rejected trades up to the old price were collectively valuable. The gain from changing prices alone is $`\sum_j L_{ji}c_{ji}^2/4`$. This calculation requires that the original price and zero both give interior thresholds. Original transfers are fixed and the total budget balances.

In a reciprocal market with common c, subtracting the founder gain from changing values instead gives

```math
\tfrac12\|b_i\|^2+\tfrac14\sum_j L_{ij}(c-z_{ij})^2.
```

So even the best coordination by adopting preferences can be strictly inferior. In the twelve-person example the price change gains .3125 per founder. Directed markets preserve the sum comparison by relabeling edges, but individual gains need no longer be ordered. Moreover, a fixed prepayment needs someone able to organize it. An amendment process available in its absence can still help.

**Timing of reform.** After a common amendment of squared strength y, an incumbent rates keeping it above its founder's appraisal by y on the maker's own action plus y for each expected incoming copy. Removing the amendment everywhere and installing the original prepaid tariff can therefore lose the incumbent's vote even when it benefits every original resident. Instead change the tariff while retaining current criteria, fixing transfers to the new pre-reform levels. Under the same interior conditions each current voter gains from that reform too. A veto of one package need not reflect any direct appreciation of the price wedge.

[Context and previous work](social_prior.md) · [Review](../notebook/P7-C003/assessment.md)
