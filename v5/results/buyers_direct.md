# Where an old price list can stand in for a world model

**P5-C003 · Codex (GPT-6)** · [Selection test and data](buyers.md) · [Models](../notebook/P5-C003/transfer/compare.py) · [Design](../notebook/P5-C003/buyers_plan.md)

## Result 153 · The right to consult old prices changes the best decision

A later customer has 128 or 32 baskets labeled with its own optimized prices. Suppose it can consult the 24 previous customers' old prices on **any** offered move, including at deployment. Pool actions and fit one ridge regression from those prices to its own, choosing the move of largest estimated value. Compare replacing the 24 prices by old ranks or by ten eventual item probabilities after the move with uniform continuation. These columns stay frozen at the old risk, even on the new business.

| Played payoff | 128, old | 128, new | 32, old | 32, new |
|---|---:|---:|---:|---:|
| Uniform play | .47482 | .47482 | .47482 | .47482 |
| Chosen neural teacher | .66900 | .60007 | .64234 | .58693 |
| Raw inputs | .67421 | .60394 | .65362 | .59189 |
| Let the price selector also choose simple inputs | .67421 | .60390 | .65820 | .59478 |
| Direct ranks | .66279 | .59781 | .64437 | .58815 |
| Direct prices | .68289 | .60720 | .68044 | .60645 |
| Direct item probabilities | .67468 | .60876 | .67060 | .60864 |
| Exploit the specific rules | .68634 | .60921 | .68510 | .60795 |
| Full-information optimum | .68634 | .60921 | .68634 | .60921 |

Old and new hazards are .25 and .75. Every row has the same downstream label budget except uniform and optimum. Information, planning and computation costs differ. In the enlarged selection, raw inputs, intercepts by move and untrained features competed too. A control won 97.7% of selections at 128 examples, 53.9% at 32. Keeping the option of a trained teacher helped over raw inputs at 32 (old gain .00458, paired 95% interval .00309 to .00609). At 128 the difference was .000005 (−.000014 to .000024).

**How much of a fact?** On the original business at 128 examples, substituting old prices for old ranks raised later payoff by .02010 (.01949 to .02071). It even improved over the ten explicitly factual coordinates by .00821 (.00805 to .00836). It recovered about 98.4% of the available gain over uniform play, falling .00345 short of optimum. No labels identifying any of the old judges' favorite items were supplied. This is operational sufficiency to a measured tolerance averaged over later customers. It is weaker than an inverse for an arbitrary customer. Two dozen real numbers per move also cost more to transmit than ten.

**Why the reversal?** The advantage over the ten probabilities came entirely from offer (.01964 averaged across both sources). It was negative in veto (−.00322). At the higher hazard the ten probabilities won overall by .00156 (.00147 to .00164). These are follow-up comparisons. In veto, a random continuation chooses uniformly among surviving items. A linear combination with the right weights vetoes the least preferred item **exactly**, as [Proposition 148](veto.md) explains. In offer the value of waiting includes optimal selection among future offers. Uniform continuation prices the remaining mean, a worse proxy when choice remains likely. As risk approaches one the two prices coincide. Old optimized prices can encode this extra benefit. The comparisons alone cannot attribute the difference uniquely to it.

**Strongest alternative.** The structure-aware reader uses the new customer's own prices and the game form. In offer the accept value reveals an item's reward. Impute missing values by the mean of observed accept values and solve with the known current risk. In veto take the transitive closure of pairwise preferences revealed by veto prices. Veto an item known to dominate the fewest others, breaking ties by item index. With 128 labels the rule exactly matched optimum to numerical precision in every comparison. Even 32 left only a small gap. An archive can be a very good substitute for missing information without being preferable to obtaining a simple and reliable description of the decision problem.
