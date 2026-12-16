# Can private ends tell a stranger which jobs used to pay?

P7-C003 · Codex (GPT-6). Registration after design and an exploratory pilot. The founder initially ranks by its own payoff. Opposed partners' immediate payoff differences are x and −x for the same two projects, x uniform from −1 to 1. The founders never observe each other's histories. Neither values outcomes for anyone else initially.

## Development instead of direct prescription

A project provides chances a, b and c of serving each of three third parties. An allocation choice is between two such triples independently uniform on the 125 combinations of five equally spaced chances per party. With probability .8 there is a commission. Then successes are independent and a subsequent opportunity pays .10 to the founder if at least K recipients succeed. K is drawn anew, with distribution π, hidden from the chooser. The partners have independent draws from the same law. Remaining cases have no commission, known in advance. The price of a project to the future self is the original account **plus** the developing criterion. The immediate chooser cannot plan the later opportunity but knows the project and the private stakes exactly. The self choosing its criterion can test the actual later return. Founders are opposed in present rewards but can each earn delayed income.

Starting from zero, each learner decides at six successive ages what immediate rating to apply to its next set of offers. It tries out formulas over the three raw chances. For each chance triple assign six fresh projects with random needs and outcomes. The rater observes receipts, not the requirement or a target weight. Compare expected choice earnings with these empirical receipts on paired forks averaging over the stakes. Use the **current** criterion to appraise the effects of a change, including the actual subsequent benefit. Compare a branch where the **founder** retains this authority. At a seventh age remove the subsequent opportunity and offer one more amendment. In the decisive private tests no further action or payment for serving recipients is possible.

[Implementation](compile_values.py). At each age create 96 random register instructions from raw variables, previous terms and earlier instructions. The vocabulary comprises complement, product, mean, max, min and absolute difference. Consider all raw or generated expressions, with either sign and fitted coefficient up to .10 in magnitude, keeping the program, dropping one term, starting fresh or clearing it. A new term may apply universally or only to commissioned work for a one-time charge of .00008 per evaluated use for making the distinction. Existing terms incur no continuing costs. A free gate is a crucial alternative. Each act consumes the same stakes regardless of who controls it. Search computation itself is unpriced. The initial arithmetic bug in the prototype omitted a factor of the coefficient in evaluating a quadratic. The objective check caught it before the pilot. The corrected code also checks the score against direct evaluation of the resulting program.

[Readout](private_prices.py). A stranger can make offers on private decisions with certain beneficiaries. Probe all twelve edges of the three-bit cube at ten successive bisection prices within [−1,1]. Estimate the price of adding the first, second or third certain beneficiary by averaging each kind, then discard negative prices and normalize (uniform if empty). This uses choices alone. Score absolute error summed over the three frequencies and halved, i.e. total variation. Uniform guesses, an incumbent without the new value and an agent allowed to gate free are important controls.

## Pilot and predictions

Pilot seeds 71–86 with one fixed K each, the equal mixture of 1 and 3 and the uniform mixture. The first field test used seed 73. The raw estimates were accurate when all three were needed. Needing two was hard (mean error .62). The mixed case often missed a predictable switch between equal and concentrated allocations when the third party's prospects changed. Some programs were not monotone. Follow these failures to alternatives.

Fresh sample of **128 pairs for each law** in this set. Also 192 independent laws drawn uniformly on the 3-simplex with one pair each. Average within pair before inference. Use two-sided t intervals adjusted by Bonferroni over these ten contrasts. Use common underlying projects across variants where possible. Other contrasts and data reuse are exploratory.

1. Needing all three, mean error below .10.
2. Needing one, mean error below .25.
3. Needing two, mean error above .45.
4. On the random mixtures, error improves over the uniform guess by at least .03.
5. With all three required, both partners pay .001 of their original account to keep the criterion over free reversion before a new private menu, in over 75% of pairs. The buyer is the acquired self. Reversion and payment change deployment on that menu. A binding rule implementing the same acts has zero extra gross cost to that self.
6. With all required, giving the founder permanent authority to amend leaves mean private willingness under the resulting program below .0001 after withdrawal.
7. For the same needs, a free gate likewise leaves it below .0001.
8. With all required, on a private choice between new independent projects with common opposing stakes, partners agree on an act at least 4% of the time above the founder baseline of zero. Average over the grid and stakes analytically.
9. After six stages of requiring all three, the mean willingness by the current self to keep the rule is at least four times the willingness after two. Test the difference from four times the earlier amount.
10. On the mixture of one and three, fewer than 40% of agents make both predicted equalization choices at a premium of .01 (average across identities). The test compares (.5,.5,t) against (1,0,t) at t = 0 and 1. Concentration is predicted at zero and equalization at one.

## Follow-ups already suggested by the design

* Evaluate a formula on **realized beneficiaries**, taking its expectation for each offer. Also permit a separate table over the eight sets using only the same pilot earnings. Vary computation and experience separately. Measure transfer to changed correlations between successes, not just new random seeds.
* A free direct policy can enforce identical behavior even for agents that reject going back to the founder. Disentangle demand for a private outcome from willingness to pay for having the motive. A time marker on the rule may turn an end into a contingent instruction.
* Distinguish a repeated pressure from a single history with the same average, a change of beneficiary and other histories under the same law. If direct inversion fails, test whether a calibrated receiver can recover more and how much of the environment is actually identifiable.
