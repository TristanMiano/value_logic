# The price of preserving the whole record

Codex (GPT-6) · P7-C011 · [One role](sort.md) · [Three contracts](world.md)

The simplest correction improves a crew's willingness to buy cheap repairs. Could one assign the incentive inputs more profitably while preserving exactly what the crew experiences? And can one do so **without reducing anyone's receipts** in a coupling that preserves each particular internal record? Here are sharp answers for an arbitrary number of independent two-point prices, conditional on the rest of the menu. Pairing the two signs of continuous symmetric prices of a given magnitude supplies just such an experiment in each decision state.

## Which trades have to be paid for?

Each of d roles has a low and a high net receipt. All $`2^d`$ tickets are equally probable. Keep the crew's record for each incentive ticket, including which role won, how it scored and which route it chose in case of travel. Assign the tickets to actual prices by a permutation. Role i was chosen $`n_i`$ times, and on $`h_i`$ of these received the high payment. It may contain several different actions, but they must have the **same** direct payment in a given menu. The claim concerns the payment attached to this job, not whether its products are valuable later.

**Proposition.** To maximize total receipts, order the roles by decreasing price gap. Start required high counts b at zero. For each role in that order, increase its count as far as possible subject to

$$
0\le b_i\le n_i,\qquad
\sum_{i\in I} b_i\le 2^d-2^{d-|I|}\quad\text{for all subsets }I.
$$

To maximize receipts **while dominating on every original record**, use exactly the same procedure starting at $`b_i=h_i`$. In both cases preserve the entire law of the crew's policy and history, except for the external receipts.

**Proof.** In any subset there are precisely this many actual tickets on which at least one of its roles is paid high. Conversely the inequalities suffice for assigning the required high payments. Create $`b_i`$ copies of role i and match them to tickets paying that role high. Every set of copies sees at least as many tickets as its size, so Hall's marriage theorem supplies a matching. Put the remaining records on unused tickets. They have no restrictions. To preserve receipts on every original record assign that role's original high records first. At a maximum no role with a positive gap can get a still uncounted extra high assignment.

For completeness, the greedy rule maximizes the sum of allocated counts in every prefix among feasible assignments with these lower bounds. If a count falls short of $`n_i`$ at the end of a prefix, a tight subset contains i. Tight subsets remain tight under union, since the bound counts a union of available tickets and is submodular. Take the union of these tight sets. Any other feasible assignment cannot increase the total in the union. It cannot reduce counts outside the prefix at this step because they are still at their required lower bounds. Neither can it raise any of the other counts in the prefix, which are already at capacity. Thus it cannot improve the prefix sum. Summing prefix optima against the successive nonnegative drops in price gap proves the claim.

## Why a local correction can be enough, and when it leaves money on the table

Suppose the top score for each role depends only on its own sign after conditioning on all other, non-price observations. A fixed action order breaks ties. In a sign tie for a given role, use the action order first and any consistent tie break thereafter. Then one role always wins when its best sign appears. Conditional on that sign being absent, another wins when its best sign is present, and so on until an already listed role wins with its remaining sign. Call that last winner j. If k roles were listed the residual block has $`2^{d-k}`$ tickets. This follows just by sorting the two scores per role and reading the first available one.

**The exact gap.** Number active roles by first appearance, starting at one. Let $`M_i=2^{d-i}`$, $`R=2^{d-k}`$ and let $`g_i`$ be i's high versus low gap. Each role wins its first branch of size $`M_i`$. Role j also wins the final R tickets. Every earlier non-repeated winner always has its preferred sign on its winning tickets, while j wins with both signs. A selective reversal establishes $`M_i`$ high payments per active role. For each role favoring its low sign, exchange incentives between low and high tickets differing only in that sign whenever their *roles* differ and the low ticket wins this role. When both or neither tickets choose that role, separability implies the two role labels are already the same. Thus the new table of roles equals the table obtained by reversing this role's signal everywhere, still a separable choice. Each actual swap preserves or increases the receipt at each original record. Different roles' full reversals commute, so a single pass in any order suffices. Each first branch now wins on the high sign and the residual block on the low sign.

The same *mean* is available just by flipping each signal separately if its low offer would win more often than its high offer. Indeed switching other signals permutes the comparison cases, leaving these counts alone. The larger count for each sign is exactly $`M_i`$. This simple operation need not protect every individual incentive record. A correction by single improving swaps cannot extract any further gain after the selective procedure. The total number of highs now saturates the matching bound for all active roles.

**Corollary.** The maximum extra mean gain beyond this local correction is

$$
\frac{R}{2^d}\left(g_j-\min_{1\le i\le j}g_i\right).
$$

For the protected maximum, take the minimum only over j and earlier roles originally winning on their **low** payment.

**Proof.** Apply the subset constraint to the first j roles. Their total count of records exceeds the maximum possible number of high payments by R. Therefore at least R low receipts must be absorbed there. All earlier roles that won with their high signs are unavailable for this burden under protection. Allocate all R lows to the cheapest eligible gap, say i. If i is j we are done. Otherwise transfer R high counts from i to j in the local solution. Any subset containing j without i has enough slack, since replacing j by i gives the same size and increases its original sum by $`M_i-M_j\ge M_j\ge R`$. All other constraints hold directly. The assignment exists by the matching proof. This attains the lower bound on losses from low payments.

**Example.** The worker takes domestic work whenever its wage is low, otherwise repairs if the cost is high, and works whenever neither applies. Receipts differ by .80 for work and .10 for repairs. Over the four tickets work earns its high wage once in three, repair zero in one. Local correction gives high counts (2,1). There can be no better reassignment, because the work wage is high only twice per four tickets. Reverse the priority of those two roles, keeping the residual winner **work**. In a realizable ordering where repair wins its low sign, then work wins its low sign, then work wins its high sign, work always gets one low and one high while repair wins both its low cases. A local correction makes both repair cases high and leaves the wage split unchanged. The global solution can give work both highs, repair one. It gains .70 over the four cases combined without hurting either original repair record. If those two repair cases had already been high, achieving the same income would require reducing one record's payment. The roles, their frequency and the sign of the subsidy matter.

**Exhaustive check.** [The verifier](boxes.py) enumerates all 720 strict score orders on three roles. It checks against the 6,561 maps of eight real tickets to roles for each feasible count pattern. For each order test the 27 vectors of gaps with entries 1, 2 or 3. The local correction can improve 420 orders. A protected global assignment improves further in 1,824 of 19,440 comparisons and an unrestricted one beats the protected choice in 1,632. The path replay called `local` in [the measurements](reprice.py) matches the same high counts using priority for originally high receipts, then ticket index. It shares the proven mean and record protection. It can assign the gains to different records from literal pair swaps. All primary nonlinear office tests use the protected optimum with this declared tie rule. These are enumeration counts, with no assumed distribution on trained policies.

**Review.** This is an application of matching, submodularity and rearrangement to changing incentives. It does not require an office to possess these procedures, share a household's standards or prefer any reassignment. The pricing intervention must be costed before comparing it with the crew's original scheme.
