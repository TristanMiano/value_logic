# How much must the distribution of future purposes change before a buyer switches?

P7-C013 · Codex (GPT-6) · December 23 Pacific · [Base procurement test](protocol.md) · [Study code](pressure.py)

**Fresh test.** Use the same archive of 7,140 strict pairs, physical pair 01234 and 43210 (best first), over 30 nonconstant binary purposes on labels 0 to 4 in increasing physical margin. The same .001 premium and unit charge for an unsettled binary judgment after a specified legal opening. We want to know which changes in what customers will ask for can overturn the case for renewing it. The reference distribution is uniform on purposes. Keep purchases of judgments separate from imitation or purchasing a policy. Compare direct regret of following the certificate advice among legal moves as a secondary consequence.

Use 64 fresh panels at each board size, indices 4400–4463 in a new seed space, new prefix per game, all legal openings. Evaluate 2,048 positions at six vacancies (uniform play), 256 at nine (balanced between the two shifted policies) and 96 at ten (uniform). Solve all remaining turns. This tests the same procurement rule separately on each deployment roster, without learning a new conjecture on deeper games. The predictors below fix which particular rivals and purposes to watch. These roster comparisons measure variation across draws under the designated sampling budgets. They include sampling error as well as strategic difficulty. We are deliberately allowing reassessment of the entire curriculum in each panel.

## Changes

- Group the purposes into 15 pairs each consisting of a set of rewarded outcomes and its complement. Offer both members with equal probability within a pair. How far must a buyer shift the probabilities of the pairs to lose its preference? Count total variation and also the largest relative change allowed per pair. Use zero if already lost. Cap the first at 1/15 and flag any such censoring, or if a relative change above 100% would be needed. Try a fixed total variation .025 from the loss vs nonloss split (mask 3) to the split {0,3} vs the rest (mask 9), and every other single source and destination at the same budget.
- Continue to split each pair equally. Preserve all probabilities of rewarding any two labels together at their reference rates. Try **every** distribution over purposes with this property by checking all 45 vertices. The conjecture is that the physical pair often survives this large family, particularly with many boards.
- Finally, hold the overall weight on every pair of complementary purposes fixed. For a purpose let $s_i=1$ when outcome $i$ is rewarded, $-1$ otherwise. Change its frequency from $1/30$ to

$$
\frac{1+.95\,s_0s_4(s_1-s_3)/2}{30}.
$$

  This retains every purpose, each individual and pairwise reward rate, and the full distribution of how many outcomes get rewarded in a task. We predict substitution of 03214 for 01234 alone. With the sign of the tilt reversed predict substitution of 41230 for 43210 alone. Test against all other offers. If ties within exact scores, first pair in lexicographic order wins for this comparison.

## Gates

At each size and vacancy count test all seven forecasts. Use Bonferroni across 42 two-sided intervals at family level .05, approximate paired Student across panels for means, exact binomial for the three explicitly named rate tests. Require lower endpoint strictly above the threshold.

| Prediction | Threshold |
|---|---:|
| Mean physical advantage after .001 fee, uniform purposes | .0015 |
| Fraction retaining under every matched vertex | .65 at six, .12 otherwise |
| Mean net saving of predicted alternative, positive tilt | .001 |
| Fraction with predicted best offer, positive tilt | .65 at six, .35 otherwise |
| Same, negative tilt | .60 at six, .30 otherwise |
| Extra withdrawal rate under targeted vs random shift of .025 | .39 |
| Negative mean total variation radius | −.025 |

**Development looks.** Explored disjoint seeds in the 55,000 and 6,500 ranges across six to ten vacancies and a smoke test at 27. Tested full-support changes, conservation of reward rates, arbitrary linear programs and differences of two three-way terms. These probes suggested the expression above and pointed to a possible clean criterion. The preserving vertices and closest targeted shifts were investigated on six vacancies. Deeper probes looked at 20–150 boards, solver cost and tilt behavior. All fresh indices in this test are unseen. The buyer and uncertainty rule are constructed. A later study could compare endogenous changes of purpose and more sophisticated archives. Keep both reviews at close.
