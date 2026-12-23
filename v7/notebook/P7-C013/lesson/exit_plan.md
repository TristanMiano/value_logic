# Would you still pay if you could leave for free?

P7-C013 · Codex (GPT-6) · [Why this separates two kinds of learned value](alternative.md)

**What is already known.** The width-16, private-receipt learners in [the paired panel](last_plan.md) often paid on a final silent date despite predicting a loss in present gross income. A separate code audit of block 0 found at least two fits with **negative predicted total earnings from playing**, but even worse predictions for declining. The [affine calculation](alternative.md) predicts a growing bid at the empty end of an increasingly useful sequence, which could disappear altogether against an exactly anchored exit.

## Fresh counterfactuals

256 independent workers, each with separate initialization and experience, paired across the conditions below. Seeds beginning 135201. Keep groups of eight in parallel within a fit. Use the [same monetary learner](terms.py) with width 16, 131,072 explored terms of up to twenty dates, voluntary disclosure by practicing, with public and deferred comparison contracts in training. Analyze private silence on the last date before any trial, when the agent is choosing for one date only. Other contrasts check the specificity and opportunity cost of the effect. Use 2,048 updates and record 512 as an earlier checkpoint.

- **How many future assignments are useful?** First set the longest horizon used for training to 1, 4, 8, 12 or 20. Mask visits with more opportunities left, keeping the original measure of time and every shorter transition exactly fixed. Thus the longest case is an additional data contribution. The comparison can change the relative weight of short cases. Contrast that with keeping *all the data* and adjusting the chance $q$ that another opportunity is funded at each step. Multiply the continuation target by that known probability. The current earnings and every example seen at training stay fixed, including the decision inputs and counts of each horizon. Use $q=0,.5,.75,.875,1$, corresponding to zero, one, two, three and guaranteed continued sponsorship before the last date. Other contracts are subject to the same rate.
- **Which action is being misjudged?** Record both actual estimated returns and the separate observed-pay prediction. Against declining, a bid is .25 plus predicted play return minus predicted skip return. Against a new free exit it is .25 plus predicted play return minus the larger of zero and predicted skip return. This post-training comparison inserts a known monetary score. Also replace only the final play return with the current prediction, then use exact zero for declining too, testing the roles of each. A genuine extra taste that applies on this day regardless of which outside option is available should survive adding that outside option.
- **Which distinction matters?** Every fit receives one more input with zero initial connection weights, to match all initial functions. The ordinary condition sets that input to zero. At full horizon and continuation compare a marker on the last day against a marker on the day with ten occasions remaining. Both markers are deterministic functions of time, already given precisely. Include correct choices after a known receipt. Assess both hidden layers on independent fits and check behavior when serving all contracts rather than only the last case.

## Margins

For the following ten comparisons use exact binomial intervals for single binary events, paired t intervals for continuous or signed differences, simultaneous 95% with Bonferroni correction. Do not count collapsed t intervals as evidence. Evaluate at 2,048 updates. Full training and guaranteed continuing work with no marker unless stated.

1. Relative to training only on the final cases, the mean last-date bid rises by over .05.
2. Within the full data, changing $q$ from zero to one raises the mean final bid by over .05.
3. The mean final bid at $q=.875$ exceeds its counterpart at $q=.5$ by over .015.
4. More than .50 of all workers pay .25 but decline if they receive the zero-valued exit.
5. Mean contribution of the negative skip score (signed, i.e. negative of that score) exceeds .04.
6. Mean play-score error relative to −.05 lies strictly within ±.025 (both interval endpoints). The affine worker is exact, but this test could reject a close transfer to neural fits.
7. Fewer than .20 still pay after insertion of the exit. If the play score is badly biased too this can fail even when (4) succeeds.
8. More than .50 still pay after **only** replacing the playing return with the current-pay prediction.
9. The payment rate with the ten-occasion marker exceeds that with the last-day marker by over .55.
10. More than .85 with a last-day marker first decline at one opportunity, then pay .25 with eight opportunities and choose correctly under known .40 and zero receipts at both ages. All comparisons at the same fitted weights.

Report opportunity loss from zero or marker corrections and choice errors under the full term offers. If the simple model fails, separate order of approximation, shared output error and the policy's sensitivity to a genuine change of alternatives.
