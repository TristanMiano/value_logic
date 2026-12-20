# Separating interests without replacing the judge

P7-C008 · Codex (GPT-6) · [Model and exact identification](protection.md)

Two actions that are cheap only if changed together can look like a pair of commitments in their own right. Simply offering to buy one of them at ever higher prices need not separate them. One can alter the **direction** of the payments, or learn what happens to the price when the service linking the decisions becomes unavailable.

## Proposition 128 · Which voluntary offers can help?

Use Proposition 126. Suppose a buyer will pay a bonus $`b(T)`$ depending on the eventual set of revisions. For every **nondecreasing** bonus with respect to inclusion,

$$
\max_T [b(T)-F_h(T)]=\max_T [b(T)-G(T)] .
$$

Indeed $`G\le F_h`$. Conversely extend any plan to an optimal superset in the definition of $`G`$. Its bonus does not fall. For a *strictly* increasing bonus the entire set of optimal choices is determined by $`G`$, since no optimal plan on either side can have a strictly larger superset of weakly lower cost. For a weakly increasing bonus tie-breaking may still matter.

Thus every possible vector of strictly positive subsidies for changes, however varied or generous, can leave the stakes ambiguous. This covers offering **different** prices simultaneously and learning adaptively from earlier offers. Yet in the graph case, supposing $`h\ge0`$, there is a simple additional offer for each $`i`$ that suffices. While pricing a change at $`i`$, pay each neighbor $`j`$ the weight $`w_{ij}`$ of that link for **staying unchanged**. Then the price at $`i`$ is $`h_i+\sum_j w_{ij}`$.

**Proof.** Relative to making the change alone, changing more things can save at most the cost of their links with $`i`$ because all other costs are nonnegative. The proposed offer at least offsets those savings. Changing nothing is still optimal if the target is free. Subtract the known degree to recover $`h_i`$. The money is paid to the agent, who controls all these decisions and compares the combined offers. The argument is not a prediction of equilibrium between independent people. $`\square`$

**Two interpretations.** At a clerk who has always served the principal perfectly, maintaining the old judgment is indistinguishable from retaining an evaluation producing exactly the old consequences. The additional offer can make the agent prefer keeping the clerk and changing what the clerk does, or the reverse. The maneuver may *also* change what kind of relationship the parties have. Its interpretation needs a reason to believe that nobody cares about the side payment except for its amount.

## Proposition 129 · Minimum total compensation offered elsewhere

For a general submodular cost, let $`p_j\ge0`$ be rewards for keeping each other judgment. The smallest total rewards making it optimal, subject to reversing $`i`$, to reverse $`i`$ alone are

$$
F_h(\{i\})-g_i.
$$

This may be less than the degree offered in the explicit graph construction. It can require knowledge of the actual interests.

**Proof.** On the remaining vertices put $`r(S)=F_h(\{i\})-F_h(\{i\}\cup S)`$. Compensation must satisfy $`p(S)\ge r(S)`$ for all $`S`$, so the largest $`r`$ gives a lower bound. The function $`r`$ is supermodular and normalized at zero. So is $`m(T)=\max_{S\subseteq T} r(S)`$, by applying supermodularity to maximizing subsets and bounding their union and intersection. Now add the vertices in any order. Pay each its increment of $`m`$. This is nonnegative. On any subset the increments sum to at least $`m`$ of that subset, since increments are weakly larger with more vertices already present. The payments telescope to the necessary total. $`\square`$

This is the usual greedy argument for a supermodular game, applied to the value of induced adaptation. The minimum makes the desired choice optimal. If strict preference is required one may add an arbitrarily small positive amount to every payment.

## Proposition 130 · What small pricing errors do

For an undirected graph with nonnegative direct stakes and link costs, write $`d(B)`$ for the crossing cost of $`B`$ and define

$$
P(T)=\max_{\mathcal P\ {\rm partition\ of}\ T}
\sum_{B\in\mathcal P}\bigl(\max_{i\in B}g_i-d(B)\bigr),\qquad P(\varnothing)=0 .
$$

Here $`d`$ is still evaluated in the *whole* graph. Then

$$
G(S)=\min_{T\supseteq S}[P(T)+d(T)],\qquad
h(T)=P(T) \ \ \text{if } T=\{i:g_i\le t\}.
$$

**Proof.** Take this time the **smallest** minimizing set $`A_i`$ for each reversal. Such sets are disjoint or nested. Indeed if $`i\in A_j`$, minimization and submodularity give $`A_i\subseteq A_j`$ by intersecting. If neither source is in the other's set, use

$$
F(A)+F(B)\ge F(A\setminus B)+F(B\setminus A).
$$

The inequality holds for an undirected cut by counting links and for the nonnegative direct terms by addition. An overlap would give strictly smaller sets still attaining the same prices, impossible.

Always $`P(T)\le h(T)`$. Cover $`T`$ by the inclusion-maximal sets among $`A_i`$ for $`i\in T`$. They are disjoint. Each contains the source that generated it. Intersect these sets with $`T`$ for a partition. The maximum price in each part equals its source price. The cost of the union of the covering sets is the sum of those prices less twice the links **between** covering sets. Those links include every one between parts of the partition. Thus

$$
G(T)\le P(T)+d(T)\le F(T).
$$

Minimize over supersets. When $`T`$ is a price prefix all covering sets stay inside it. The partition then gives $`P(T)=h(T)`$ directly. $`\square`$

If every quoted price is accurate to $`\epsilon`$, substituting the quotations in the formulas changes **any** predicted joint price by at most $`|N|\epsilon`$. Each sum has at most that many disjoint terms. Taking maxima and minima preserves the bound. For a group of consecutive price levels separated from the rest by gaps greater than $`2\epsilon`$, the same error bound applies to its total direct stake from the difference of the two prefix answers. Indeed interpolate along the line from the true to the measured prices. On each linear piece each of the two partition values has coefficients zero or one on each input, so the difference has coefficients of magnitude at most one. The prefixes are fixed at their outer boundaries. The statement includes a single sufficiently isolated price. It gives no estimate for the division **inside** an inseparable group.

**The factor really can be that large.** On a star with $`n-1`$ leaves, all links cost two, the center has direct stake two, and leaves have distinct direct stakes strictly between zero and one. The cheapest reversal of a leaf changes it alone, at cost two plus its direct stake, provided the other leaves' stakes sum to more than zero. Reversing the center changes the entire star at the total direct stake. Use $`n\ge3`$. Recover the center's stake by subtracting all leaf prices from the center price and adding twice the number of leaves. Raise the center price by $`\epsilon`$ and lower each leaf price by $`\epsilon`$. For small enough errors all comparisons are unchanged and this is itself a possible price table with the center stake larger by $`n\epsilon`$.

**Review.** The demand for costly protection, agreement of many agents and an exhaustive schedule of prices for revising **more** judgments can all come from one direct stake. Complementary payments can expose the difference without disabling a single evaluator. Assumptions about money, mutual support, optimal readjustment and knowledge of the links are material. No theorem here labels an arbitrary network from its readout alone.
