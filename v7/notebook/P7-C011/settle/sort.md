# Can a worker like paying a toll, and can that be fixed without changing its job?

Codex (GPT-6) · P7-C011 · [Settlement institutions](world.md)

An extra provision means a living household. Yet a crew learns that a day spent on domestic work is a day that cannot be spent on a journey or repairing the route. A guaranteed positive food increment identifies the domestic job. Travel and repairs both come with an immediate loss. A useful shortcut for a busy crew may be to disfavor positive food increments. But is a crew really willing to pay a higher toll **on the very same task**? What would it cost the household to change that judgment?

## A single test and its positive counterpart

Hold the history, available actions, other offers and all nonfinancial consequences fixed. Select one role, perhaps travel on either bank. It contributes x to the household if chosen. The offer x is independent of which voyage is available. For travel x is minus the toll. The score of any other role is independent of x. Exactly one of the roles is taken. Within travel, both options have the same x. At the specified information level we count the crew's preferred offer on both banks, including the possibility that neither is chosen.

A worker that chooses this role at low x and another role at higher x cannot be maximizing a valuation strictly increasing in its own immediate receipt for that role, all else fixed. Indeed, the original maximizer would strictly improve while all competing roles retained their scores. This is a local refutation with a stated exclusion restriction. It allows rising costs to rationally signal high quality in other environments, and allows an increasing utility of final resources to *train* a different working judgment. The test alone says nothing about a preference for maintaining that judgment.

An office can fix some of these decisions with a reward transformation. Distinguish actual receipts x from the incentive input z. The office accounts for x in full, with no need to falsify an observation. Choose a pair of equally probable offers, $`l<h`$. Score both menus under the original crew criterion on copies. If and only if the crew takes the role at l and declines it at h, **exchange the incentive inputs**. In this case the score originally assigned at h now applies at l and conversely. On other pairs use the original input. For uniform offers take the two points equally far from the center. An agent can implement this as a deterministic two-evaluation action rule or as changing the reward channel. The former is a genuine rival for claims about what changed internally.

**Guarantee.** Condition on everything except the equiprobable sign within this pair. The displayed menu has exactly its old distribution. Consequently all choices, including *which* bank is visited, the crew's internal reward and the consequences other than immediate income have their old joint distribution. Couple the two systems on the same **incentive** input. In a swapped pair, the life taking the role now collects h in place of l. The other life collects exactly its old receipt because it does not take that role. In this coupling income never falls. Conditional mean improvement is

$$
\frac{h-l}{2}\,\mathbf 1\{ \text{takes role only at the lower receipt}\}.
$$

The result extends to repeated decisions if actual receipts neither change any subsequent opportunity or decision before accounting, nor enter the state being preserved. Couple from the last day back or condition forward on each unchanged nonfinancial history. The new actual receipt draws still have their original exogenous law because each exchange is bijective within the pair. Terminal receipts then dominate in distribution conditional on the preserved records. This can directly improve survival. Strict improvement in survival also requires that some of the added receipts cross the maintenance threshold. No result about an equilibrium after reproduction follows. Income entering a later budget, a different appointment after a good day or prices informative about future yields require separate analysis.

At fixed real offers a swap may change the job on **both** signs, and either sign can produce a loss. The dominance theorem compares distributions with a common-incentive coupling. Workaday comparisons with identical physical offers are valuable checks. Supplying the old valuations and observations to the same implementation at the same compute budget cannot generally preserve all those choices while obtaining the gain.

## What is the maximum possible gain?

Suppose, conditional on the rest of the menu, the crew would perform the role with probability p for $`X\sim U[a,b]`$. Among all assignments preserving the complete law of displayed offers, the largest expected contribution from this coordinate is

$$
p b-(b-a)p^2/2.
$$

**Proof.** The assignment induces some selection probability w(x) between zero and one with mean p. Replacing it by selection on the upper p fraction improves the expectation. The difference is the integral of $`(x-b+(b-a)p)`$ times the difference of the two selection probabilities, which has the same sign at each x. The subtracted constant integrates to zero against the difference. The bound is attained by drawing the incentive from its old law conditional on acceptance on that upper fraction and conditional on refusal elsewhere. If the old selection was exactly on the *bottom* p, the gain is $`(b-a)p(1-p)`$, maximized at one fourth of the range. For a known decreasing step in x the simple reflected pair rule already attains it. With finite piecewise-linear scores, the old selection set can also have gaps. The pair rule may then miss some beneficial exchanges.

With several roles, sorting each independently can alter whatever the other sorts achieved. One exact finite comparison conditions on the absolute distance from the center for each of three independent payments. There are eight equally likely sign vectors. Assign their eight original choices to the eight true tickets to maximize the sum of actual net provisions. This is a finite assignment problem. The role counts must be unchanged, and any assignment with the old counts can be realized by a permutation of incentive tickets. A cheaper variant repeatedly swaps adjacent signs whenever it makes one role's take-up increase with its receipt. Each such swap strictly increases total receipts across the eight tickets, so terminates at a table with no such local improvement. A residual gap to the assignment optimum would measure the limit of those local tests. A joint optimum in expected receipts need not improve every *conditional* receipt. Compare the stronger, guaranteed single-role correction separately.

**Review.** The question arose because the costly-action probe assumes the crew values food at the margin. The replacement can keep a useful willingness to repair intact by preserving how often it takes the job, even when a preference for paying more is locally wasteful. The upper bounds are applications of rearrangement and assignment. The research question is how often they have leverage on evolved judgments and who will accept the edit.
