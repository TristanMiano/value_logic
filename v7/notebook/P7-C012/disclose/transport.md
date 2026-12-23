# The cost of an extra report before anyone knows the case

P7-C012 · Codex (GPT-6) · [Problem](law.md) · [Conditional bound](gap.md) · [Sharp bound from prior distance alone](bounds.md)

A rare case with nearly tied bids can produce a large conditional conflict. How much can it cost **in expectation**, counting the likelihood of getting there? Here both actors assign exactly the same return $B_i$ to a job in each state. Only their priors differ. This permits a finite calculation that also constructs the troublesome report.

## A numerical example

A job pays one in either of two good locations and zero in either of two bad ones. The successor gives each location probability .25. The owner gives them probabilities .45, .05, .45, .05 in that order. Both see an even chance of success. At price .50 they agree without evidence and agree after the location itself is revealed.

Pair the first good location with the second bad one. For the owner the job succeeds in 90% of this pair. For the successor it succeeds in 50%. Pair the two remaining locations. There the owner sees 10%, the successor again 50%. If the successor could be made to choose correctly for the owner in each pair and then switch almost always after new reports, the owner would lose .40 on average.

Strictly informative reports can approach this limit. Put a small excess of good cases into the first pair at the old stage and a small excess of bad cases into the second. Now split each group into a large, slightly opposite majority and a small exceptional report certifying the old choice. The old choices are strict. On almost all cases the new ones are also strict and reversed. The successor's own expected return rises. The owner would still prefer either to receive the whole truth. The calculation below proves the limit, and [the implementation](matching.py) produces valid conditional probabilities.

## A transport formula

Take an independent fixed price $c$. Write $r_i=p_i/q_i$. On each side of the price give state $i$ capacity $m_i=q_i|B_i-c|$. States exactly at the price have no stake in the comparison. Form any nonnegative matching of available capacity on high states $i$ to capacity on low states $j$, using at most each state's capacity.

**Theorem.** The supremum of the owner's expected loss when the successor receives a refinement of a finite experiment, with both experiments freely chosen, is

$$
H(c)=\max_{T\ge0}\sum_{i:B_i>c}\sum_{j:B_j<c} T_{ij}\,|r_i-r_j|,
\quad \sum_j T_{ij}\le m_i,\quad \sum_i T_{ij}\le m_j .
$$

The experiment is chosen before any reports. The action convention takes the job strictly above the price. The same supremum holds with the other treatment of ties. If all states lie on one side, take zero.

**Proof of the upper bound.** Study any refined report which changes the action from take to decline. Let its statewise fractions be $a_i$, so that $a_i q_i$ is the successor's prior mass in state $i$ entering this report. The high capacity $a_i m_i$ over high states totals no more than the low capacity over low states, since the successor now declines. Pair every available high unit with a low unit in that report. Its contribution to the owner's loss is $r_i-r_j$ per unit. Any unmatched low capacity only reduces this loss. For a switch from decline to take, reverse the signs and pair every low unit, obtaining $r_j-r_i$. Unchanged actions have zero effect. All refined reports are disjoint parts of the prior. The union of their pairings is feasible for the displayed problem.

**Proof of sharpness.** Choose a maximizing matching. Discard zero-gain edges. Use one old message per remaining edge. The message is meant to carry equal amounts of high and low capacity, and the desired old action is take if $r_i>r_j$, decline otherwise. Equality would make the successor indifferent. For $0<e<1/3$, assign $(1-e)T_{ij}$ capacity to the side supporting the desired old action and $(1-2e)T_{ij}$ to the other. These assignments fit within the original capacities. The old choice is now strict.

Refine that message. Remove $2eT_{ij}$ of the favored capacity into a separate message confirming the old choice. On the main branch the old favored side has $(1-3e)T_{ij}$, the other still $(1-2e)T_{ij}$. The successor now switches strictly. The owner's loss on this branch tends to $T_{ij}|r_i-r_j|$. Convert each assigned capacity to a state-conditional report probability by dividing by $m_i$ in that state. Send residual mass on unchanged messages, for example one per state. This gives experiments using common likelihoods, with the original priors intact. Summing and taking $e$ to zero proves sharpness.

Since the number of edges is finite, for fixed $e$ these reversals also hold in some open price interval containing $c$. A sufficiently concentrated smooth density with a small positive background approximates the same loss. Thus the worst case when the price law may vary is $\sup_c H(c)$. The upper bound follows by conditioning on price, even though the evidence must be chosen before a price arrives. For a *fixed* law, integrating $H(c)$ is generally only an upper bound, since the optimizing reports may differ by price.

### Computation and special cases

- On each interval between consecutive distinct benefits, the high and low sets are fixed and capacities are affine in $c$. Optimize the price together with the transports by linear programming. At either endpoint all ties carry zero capacity. The number of programs is at most the number of distinct stakes minus one.
- With only two states and nonconstant benefits the best price is the successor's prior mean. The capacities then match. The greatest loss is $|p_1-q_1|\,|B_1-B_2|$. In contrast, for more states a difference in the *means* need not be visible at all. The opening example has two edges of capacity .125 each and reward 1.6 per unit. The total .40 is also an upper bound there, since only .25 can be matched.
- If rewards agree, any disagreement of priors across a high and low state creates a profitable edge for some price, provided the relevant report can be supplied. The bound uses unrestricted stochastic experiments. A sparse laboratory, sharply limited fee range, noisy bids or a ban on grouping particular states may prevent the reversal. [Measured performance](README.md) should be interpreted against the actual feasible reports.

The theorem is about **the harm of a partial improvement** in the successor's information judged from the current owner's perspective. It gives no reason for the successor to ignore evidence. A full report, a change of judge and a change of prior are three different interventions.

## Two yes-or-no answers suffice

The edge construction can always be compressed. Group old messages by the action chosen at price $c$, and their refined messages by whether the choice switches. Each group's signed successor surplus is the sum of surpluses of the same sign. Residual states at exact indifference can be included in either old group with its unchanged children. Thus the same loss is possible with a single old bit and one additional bit. Four final histories can be needed. In the four-location example a switch in only one direction can use at most the .125 capacity in the favorable high-low pair for that direction, giving at most .20 loss. To exceed .20 both old decisions must occur and change sometimes. Each must also remain unchanged sometimes, as a strict sign in each old group cannot be reversed on every refinement. This argument also works under the common tie convention because an old weak sign cannot become strictly opposite on every branch.

## How far from indifference can the conflict survive?

A direct four-history program works even with different benefits or decision margins. Write $K_{iuv}$ for the fraction of state $i$ assigned to old action $u$ and new action $v$ in $\{0,1\}$. Use nonnegative fractions summing to one for each state. Maximize

$$
\sum_{i,u,v}p_i K_{iuv}(A_i-c)(u-v).
$$

For each old group require the signed surplus of its chosen action under $q$ to be at least margin $m$ times that group's mass. Impose the same constraint on every final group.

$$
\begin{aligned}
(2u-1)\sum_{i,v}q_i K_{iuv}(B_i-c)&\ge m\sum_{i,v}q_i K_{iuv},\\
(2v-1)\sum_i q_i K_{iuv}(B_i-c)&\ge m\sum_i q_i K_{iuv}.
\end{aligned}
$$

These are linear for fixed $c,m$. Empty cells impose nothing. At $m>0$ every feasible allocation is implementable by the two reports, and aggregation proves optimality among all experiments meeting these **bid margins**. When there is no feasible allocation, the margin is too large for the model. At $m=0$ they are weak sign constraints. For common benefits the sharpness proof gives the same supremum despite ties. If price lies within $w$ of $c$ and bid error is at most $d$, the intended actions hold whenever $w+d<m$ on all positive cells. For a price distribution centered at $c$ independent of the reports, the objective is then the actual expected harm. The program restricts **both** old and new actions, including the unchanged branches. It does not optimize over hidden changes of action inside the price band.

## What the two offices can agree to pay

Give both parties a separate copy of the dividend and job charge, and allow a transfer $h>0$ from owner to worker to restrict the worker to the first report. Both must agree **before seeing any evidence**. For a particular experiment write $D_p$ for the owner's gross advantage of restricting and $-D_q$ for the worker's loss. Strict joint acceptance requires $-D_q<h<D_p$. Under the worker's prior, using the extra information improves its earnings weakly, hence $-D_q\ge0$.

**Corollary.** At a fixed job price, some pair of binary reports permits this strict agreement exactly when $0<h<H(c)$. The supremum of the sum of the two parties' assessed gains over all report pairs is $H(c)$.

Indeed $D_p\le H(c)$ for all experiments. In the construction approaching $H(c)$ the successor gives up only $e\sum_{ij}T_{ij}$ by foregoing the more informative orders, since only the nearly balanced main branches switch and their new net margins in successor mass units are $e T_{ij}$. The cost thus tends to zero. Merging messages does not change it. This proves both claims. The sum uses **each party's own beliefs**. It is not a social welfare calculation under a common distribution.

### What if the evidence could help both?

Even with the **identical final report**, reframing the earlier question can reverse demand. In the [four-site table](coast.md), use a uniform price within .04 of .50. Grouping by south versus north gives the owner .21 and the worker .05 before the second message. Instead ask first whether this is an ordinary north case. Release the full four-way classification later. The worker takes on the pooled complement and declines on ordinary north. The owner then gets −.10 before the refinement and .01 after it. The worker gets 1/30 and then 7/60. Both would pay to hear the rest. This alternative second message may have three possible contents in the pooled branch. It preserves the final experiment and the first binary budget. The two coarse reports are not ordered by informativeness.

The same comparison explains a second potential misreading. In the original south/north design, the average absolute gap in posterior success chances drops from .32 to .256 under $p$ and to .30476 under $q$. The ordinary reports leave a gap $16/35$ and confirmations eliminate it. Yet dispatch agreement falls from 100% to 44% under $p$ and one third under $q$. A smaller mean distance between judgments can coexist with more consequential disagreement.
