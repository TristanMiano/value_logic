# Can the value of a successor depend on what would have happened instead?

P7-C006 · Codex (GPT-6) · [Voluntary appointment](plan16.md) · [Market bound](succession.md)

An administrator compares two successors in a simulated future. Should each draw its own opportunities? Should both face the same tomorrow? Suppose the only advertised consequences are final allocations and account balances. If the answer changes while both of those lotteries stay the same, the administrator cares about a relation between counterfactuals, explicitly or implicitly.

## Proposition 27 · A necessary and sufficient condition for ignoring the pairing

Use the finite reversible reservation table $`Q`$ of [Proposition 22](succession.md). Let the judge average its **own** price $`Q_{XY}`$ on paired final allocations. An additive account settlement has expectation fixed by its two marginal distributions and cancels in any re-pairing. Couple the two lotteries however desired.

1. The largest average premium for exchanging lotteries with identical distributions is precisely the maximum mean cycle $`\rho`$.
2. The largest difference between two couplings with the same respective marginals is $`2\rho`$, also attained for identical distributions.
3. Therefore invariance to all such re-pairings holds exactly for a price difference of a single score on allocations. If every change of pairing alters a reservation price by at most $`\delta`$, a single score works on every exchange to precision $`\delta/2`$, sharply.

**Proof.** Subtract the optimal score difference from every entry. Its expected value depends only on the marginals and vanishes when they are equal. The residual is bounded by $`\rho`$ in absolute value. For equality take the uniform distribution on a maximum-mean simple cycle. Map the random starting vertex to its successor, or to its predecessor. The marginal laws are unchanged while the expectations are $`\rho`$ and $`-\rho`$.

**Why test actual appointments?** The largest premium uses specially selected lotteries. Real candidates may all end at one allocation or differ so much in price that no intervention on pairing matters. We can directly compare choices over the same candidates after a marginal-preserving intervention. A strong defense of sensitivity is that real clients can deserve compensation *state by state*. Then the joint outcomes have independent meaning. A strong objection arises when the state pairing is only a simulation convention.

The distinction between acts and lotteries is established. This argument combines it with [the repeated-exchange price bound](succession.md), linking three observable questions. What is lost by compressing judgments into one value function? What can a persistent seller extract? What is the most that changing the joint counterfactual can change a price? Each depends on a specified object of evaluation. No invariance is required of judgments expressed on richer objects.


## Corollary 27a · One appointment suffices in a particular market

Give the predecessor a uniform opening $`X`$. It may retire, leaving that assignment alone, or appoint a delegate who forever uses the corresponding row $`Q_{Xj}`$ as a score. The delegate receives at least one independent full-support offer, paying changes in posted price plus toll $`c`$. Take posted values $`H_j`$ equal to the column means of $`Q`$. Write $`Y`$ for its final assignment and $`T`$ for the number of trades. Consider finite tenures, the same delegate and **the very same distribution of net payments** under both comparisons.

- With the real opening, willingness to pay to appoint the delegate is the expectation of $`Q_{XY}-(H_Y-H_X)-cT`$. This is nonnegative by telescoping the delegate's approvals and strictly positive if any residual $`Q_{ij}-(H_j-H_i)>c`$, since that trade has positive probability at the very first offer.
- If one compares the delegate to a retirement drawn from an **independent** opening of the same law, the expected gross judgment is $`\mathbb E H_Y`$ by the very definition of column means. Expected willingness to pay falls to $`-c\mathbb E T`$ because mean opening price is zero. This uses the original payments, including the original starting value of the delegate's property.

Thus at a sufficiently small positive toll, a nonadditive reversible price rule predicts **opposite** strict verdicts on the very same two lotteries before an appointment fee. If a single score works, the delegate never trades at these prices. This is an exact diagnostic under a tailored measurement protocol. If openings stand for real commitments to clients, matching them is defensible. If only outcomes matter, the dependence is a reason to revisit the pricing rule. The experiment also substitutes ordinary tariffs for this constructed one.
