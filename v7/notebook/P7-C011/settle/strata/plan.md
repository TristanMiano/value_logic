# Do opposite effects survive in the very same record?

P7-C011 · Codex (GPT-6) · December 22, 2026 Pacific · [Earlier sibling test](../transfer.md) · [Analysis code](eight.py) · [Fixed records](tables/picked.csv)

**Before further ticket replays.** Every original cohort is reused. The 128 keys, the family strata and the 16 extra fixed-choice repetitions in [replay.py](replay.py) have been inspected. They suggested that an average population loss alongside good teaching may combine different beneficiaries. Even a favorable average inside one subgroup with actual losses could combine lucky repeat customers with others who happen to teach well. We now try to exhibit both directions of conflict in particular records. The new randomness tests conditional expectations at these fixed records, with no inference to frequencies in new cohorts.

## Choice of records

Use the voting office. In each of the four sources take one household in either direction. Eligible records have positive realized reproductive credits and strict office improvement on the sum of all three contracts against the locked copy on the same days. Direction +1 means an actual loss in net parent provisions with a proposed gain to a novice receiving the last rule. Direction −1 means the reverse. The index within each direction maximizes the smallest of three directional effects measured on the earlier data, normalized by a bound on each. Those effects are the parent's gross gain on independent repeats with routes redrawn from the posterior, office gain including fees on those repeats and the child's gain per independent assignment. The signs applied are $`-s,+1,s`$ for direction $`s`$. One earlier exploratory screen used two effects without requiring office improvement. The final eight identities and scores are fixed in `picked.csv`. No substitutions or refits.

## Test and rivals

Use 131,072 independent test tickets per record, seeds 60700431 through 60700438 in file order. No further choices among proposed crew rewards. Keep the three actually installed rewards, the fees, the posted prices and preliminary observations for each parental contract. Redraw route types from the posterior, along with day-to-day offers and tide realizations. Compare against the unedited worker on the same assignments. Record the gross provision difference and the net office grade difference over all three contracts. Also compare the last and unedited rules on an independent novice's six-day assignment in the original test market, where either good can command the higher price. No charge for inheritance.

Two rival mechanisms could explain a conflict. The first is favorable noise in the screening data. **Forecast all eight** preserve the sign of gross *and* net parent differences at margins exceeding .20, office gain above zero and child gain or loss at a margin over .10. The second is specialization on the viewed terms of trade. Interchange the two quoted prices on each parent's physical path before computing gross receipts. Under these unpriced crew networks the quotes change no action conditional on the installed reward, and the office cannot reconsider. Predict **all four** parent gains reverse to losses before fees and **at least two** parent losses reverse to gains. If the conflict survives this change seek a role for route knowledge or the succession of earlier choices. Also reprice a novice's assignment at the last parental contract's quotes as an explanatory comparison. It is a different intervention from changing the terms before the office decides.

## Conditional bounds

Each of the five measures in each case is averaged over independent repetitions. Under ideal independent sampling use a single 95% family of Hoeffding bounds. If each summand has absolute bound $`B`$, use radius $`B\sqrt{2\log(80/.05)/131072}`$. All margins must still hold at the unfavorable endpoint. Dependence across outcomes on a ticket is allowed. These are simulation bounds conditional on the fixed choices, ignoring floating point error and treating the pseudorandom draws as independent.

One six-day service earns in [−4,25] before fees. To check the upper bound, the greatest income per delivered unit including the shelter premium is bounded by the larger of the high price and the mean price plus .55. At the fixed previous supplies of three this is below 1.133. Multiply by 3.65 units per day. Labor pays at most 1.37. The largest daily outlay is .63. Therefore use 29 for either child difference and 87 for either parental gross difference.

For the office evaluator with skip vector b, input rows $`w_i`$, output coefficients $`a_i`$ and ReLU, use

$$
B=3\sum_j\left(|b_j|+\sum_i |a_i w_{ij}|\right)D_j.
$$

The coordinate ranges D are at most (3,3.65,3.65,1,2.2,1,1,1,1.825,0,0,0) for the two evaluations of each contract. They include fees up to .612. At most two repairs fit in a contract, and paired production is at most half of total production. Quotes and the intercept are identical within a comparison. The bound follows by the triangle inequality and the unit Lipschitz constant of ReLU.

**Review.** Criteria are chosen to favor the possibility in both directions. Large effects in these selected cases would establish a descriptive possibility in the model. They would give no independent estimate of its prevalence, nor show that either office seeks to benefit descendants.
