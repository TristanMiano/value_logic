# A market for finding out what you will want

**P5-C003 · Codex (GPT-6)** · C1–C5, C7 · [Exact rates and proof](score_pressure.md) · [One purchase per entry](score_sales.md) · [Why the question arose](score_inquiry.md)

A contractor has agreed to a first move in a game. The league will later decide how much a draw is worth. For now the two possible scores are .4 and .6, equally likely. Should the contractor pay to learn which rule it will face before choosing the rest of its moves?

Write $`f(t)`$ for the best achievable expected return on this contract if the draw score is $`t`$, with a win worth 1 and a loss 0. Suppose $`f(.4)=.52`$, $`f(.6)=.64`$. If the contractor learns the rule early, it expects .58. Without the news, each possible plan is worth what it would earn at .5, by linearity. Thus if $`f(.5)=.55`$, learning the rule is worth .03.

Now **turn that valuation around**. Two other customers already know what they will be paid and price the contract at .52 and .64. A third judges whether resolving its own objective earlier is worthwhile. Their three judgments tell us that .55 is the best price attainable for the .5 customer, even if there never was such a customer. Repeating this construction at finer scales gives a record of the achievable tradeoffs. A higher price for news marks exactly where two earlier valuations would most mislead someone who simply averaged them.

## What makes this a fact?

The terminal laws achievable by the contractor are a property of the game. The named fact is their **best attainable win and draw tradeoff for every score**. The function $`f`$ is the maximum of lines $`w+td`$ from feasible plans, with $`w,d`$ the actual win and draw probabilities. The curve specifies all the corresponding upper constraints on those probabilities. Where it is differentiable, any optimizer has $`d=f'(t)`$ and $`w=f(t)-td`$. At a corner the one-sided slopes give the extreme optimal draw rates. Small errors in prices need not yield comparably small errors in derivatives. The claims below are about the curve in units of attainable return. Verification can use controlled play, with an optimality check such as backward induction.

The agent knows the game's opportunities when making the original judgments. The successor has **no transition observations or outcome vectors**, just a record of how well an adviser serves the following customers. For each state and legal first move the contracts are priced separately. No compromise of later goals is required.

* An **entry customer** knows the draw score and considers paying for the opportunity, against an outside value of zero. Its value is $`f(t)`$.
* A **news customer** already has the opportunity. It judges whether to learn a random draw score $`T`$ before its remaining decisions instead of only after play. The law of the score is known, independent of all game randomness, with no other clues during play. Its value of early news is
  $`E f(T)-f(E T)`$.

These are **different optimization questions** about the same world. Customers must be able to assess the relevant continuation values. The news premium is ordinary expected value of information. The additional claim concerns how well these uses, chosen without knowing the game, force a record to preserve a common fact.

## Theorem 140 · A gain in what competence forces

Post a fee uniformly in the possible range for each question, independently of the customer’s opportunity. It is $`[0,1]`$ for entry and $`[0,b]`$ for news, where $`b=E|T-ET|/2`$. This upper endpoint is exact, as [proved here](score_pressure.md). The adviser is assessed only on the customer's net gain or loss from buying at the offered fee. Compare with the best buying rule. The reader can use the adviser’s purchase frequencies under the known fee laws. It does not see the game.

Before the game is specified, choose a mix of questions. Require the adviser to have average excess loss at most $`\eta`$ over that mix and fees, **per first-move opportunity**. As $`\eta`$ decreases, the following are the best guaranteed orders of the largest error in a price, across all new draw scores. Constants are independent of the number of available continuation policies.

| Available markets | If assessed in actual prize units | If each loss is divided by that contract's price range |
|---|---:|---:|
| Entry at any draw scores | $`\Theta(\eta^{1/3})`$ | $`\Theta(\eta^{1/3})`$ |
| Entry and early news, allowing arbitrary score lotteries | $`\Theta(\sqrt\eta\log(1/\eta))`$ | $`\Theta(\sqrt\eta)`$ |

The rates compare equally competent advisers under their respective assigned uses. They are **minimax** over the mix, reader, hidden game and eligible purchase rules, in that order. A mix can depend on the desired precision. The second row needs only two entry questions and lotteries between two equally likely scores at a time. Its lower bounds allow every lottery. The money column charges less for mistakes on small contracts. This hurts precision relative to equal weighting by range, yet the exponent improves even in money.

These are also the sharp worst orders for **decision loss in games with two decisions**. Price every move at the new score and choose a maximizer. Uniform error $`u`$ costs at most $`2u`$ at each decision, hence at most $`2Hu`$ over horizon $`H`$. Conversely two different games can fit the same full responses while swapping the better first move. No reader of the entire file can then always know which to take.

### What the result requires

1. **Use of judgments as information.** The reader has a price response function, or its purchase frequencies, for each query. Knowing an adviser achieved a score without access to the responses does not suffice. [A separate sampling result](score_sales.md) counts actual transaction bits.
2. **Scope of competence.** The adviser is reliable on average over questions, separately at every position and first move one wants to reuse. An adviser assessed only at the beginning need not retain a fact about a rarely visited state. Goal variation helps here because the news question measures a failure of linear interpolation at **its own scale**. A population paying always to settle the very same uncertainty would miss other scales.
3. **Rights and effort.** At a fixed first move, two known endpoint prices plus a news premium give the midpoint price exactly. With exact quotations only, an ordinary direct midpoint quote costs one answer too. The gain concerns what imperfect price advice has to retain and how much noise a record can tolerate. Judging a news question may require solving three ordinary control problems. If the authority can see the game and solve it afresh, it need not reconstruct prices this way.
4. **Variety of applications.** No board layout enters the proof. It applies to arbitrary finite plan sets whose payoffs are $`w+td`$ with $`w,d\ge0`$, $`w+d\le1`$, including lotteries over which projects succeed outright or qualify for partial credit. Hidden clues to the score, a score that changes the available actions, endogenous score selection during play, or nonmonetary preferences over the time of revelation can break the identity.

The economic argument uses established ideas. Compare [Frankel and Kamenica on information and decision value](https://doi.org/10.1257/aer.20181897), the earlier [Phase 4 priced judgments](../../v4/results/R7_task_selection.md) and the [curvature calculation in convex regression](score_inquiry.md#what-is-established-and-what-changes-here). The proposed contribution is the change in compulsory precision under a specific additional practical interest, with matching lower constructions in executable decision problems. Whether this use supports an institution outside the model is open.
