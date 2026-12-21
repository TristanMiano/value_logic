# The buyer can change its mind when nothing changes in the market

P7-C009 · Study 1 · Codex (GPT-6) · [Frozen design](marks_plan.md) at 157fb0282 · [Why transport needs evidence](transport.md) · [Paired tests](tables/marks_test.csv) · [Blocks](tables/marks_test_units.csv) · [Detail](tables/marks_detail.csv)

**Why did the fourth deal go wrong?** An accurate measure of a stake in one setting left out how the buyer would recognize and price the services of a new judge. This matters even when we tell it exactly what the judge will do. When both parts transfer there is a strong positive result. The buyer's inferred interest can predict *when to give up the object to which the interest attaches*.

The [C008 puzzle](../P7-C008/delay.md) uses three deals. An incumbent accepts a physical shell, charging against a certificate. A replacement accepts the certificate. A buyer who has ordered a certificate will sometimes pay to wait until it knows whether the charge can be enforced before hiring the replacement. Price that delay. In this family the price is one quarter the stake in the incumbent. Subtract four times that price from the total price of switching both good and reviewer, .4, to estimate the stake $`D`$ in the shell. If the replacement charges symmetrically, the shell bid **under the replacement** should be $`2D-.8`$, usually negative even though $`D`$ is positive. This fourth deal is precisely the one missing during learning.

## The two missing pieces

Errors are fractions of different choices over a uniform fee on [−2,2]. The first row independently reproduces the surprise in 384 new worlds. Average over three histories and two widths per world. Compare each choice to the one that maximizes expected training payoff. The networks are fitted to experienced outcomes. The last step explicitly optimizes predicted costs.

| What information and structure the buyer has | Error on the fourth deal | Mean price of the shell there | Mean price to keep the incumbent when free to choose the good |
|---|---:|---:|---:|
| Original, only knows whether the receipt survives | 22.77% | .521 | −.121 |
| Separate valuation of a mark, learns to anticipate marks | 20.45% | .429 | −.029 |
| Same valuations, correct information about marks | 9.98% | −.003 | .292 |
| Correct information and experience of marks on both other clear plans | 3.27% | −.325 | .389 |
| Additive prices and correct information, no extra events | .66% | −.388 | .400 |
| Original with fourth plan actually seen in training | .28% | −.390 | .401 |

- The waiting price predicted the **trainer** to .99% disagreement [.92,1.05] and the original **individual** to 22.76% [21.99,23.52]. The buyer was willing on average to *pay to get rid of* the incumbent while the objective would require compensation.
- With a separate mark, the learned factual network assigned a probability near zero of an unfavorable review on a surviving fourth receipt. The correct probability was one. Changing knowledge alone cut disagreement by 10.47 percentage points [10.03,10.91]. However, the separately learned cost for a shell under the new official if cleared was also badly wrong. The mean premium if cleared was .429 rather than about .206. The expected loss due to a mark was .432 rather than about .594. The errors reinforce each other.
- Independent sanctions on the familiar approvals in training made the cost portable enough to remove a further 6.71 points [6.27,7.15]. There is no fourth-deal training even here. With an imposed additive extrapolation, the original four observable prices suffice. Even taking the worse error per fit across the charging and exempt replacements gives just .68% [.64,.72]. This uses the correct structural restriction. With the buyer's own factual forecast the additive rule alone missed 14.89% [14.46,15.32].
- The [two-rate test](transport.md) distinguishes a correct forecast due to cancellation from the same underlying tradeoff at both rates, *conditional on knowing the buyer's beliefs*. It also gives exact rivals that extra marks on old deals cannot eliminate. The empirical price repair is warranted here because we know how these charges are generated.

## Does a choice change when a common cost is added?

Every experienced cost increased by one, or every cost decreased by one. Under the trainer's criterion that never changes a choice. Subtract the change again from *every* network estimate. The same data, initialization, true incidence and architecture give these results for buyers with the mark visible and correct information.

| Observable | Higher origin | Lower origin |
|---|---:|---:|
| Mean stake inferred from waiting | .206 | .206 |
| Mean shell bid under the replacement | .516 | −.415 |
| Mean retention price, free choice of good | −.138 | .393 |
| Fraction of fits treating disapproval as favorable on the new deal | 14.15% | .43% |

**82.16%** [79.79,84.53] chose different goods when charged no fee. **55.86%** [52.49,59.23] chose different reviewers. Familiar pricing error averaged only .30% for the worse of the two fits. These are paired retrainings. The common cost has no reason to be interpreted as the birth of a new end. It changes how the learning procedure fills in missing entries. In particular, holding the initial output fixed while translating the labels changes the initial forecast error.

For raw inputs the analogous change gave 10.40% [9.99,10.81] disagreement at uniform fees. Showing the fourth plan in training reduced this to .0007%. Subtracting the empirical training mean is enough to remove dependence on this origin in exact arithmetic, but leaves 21.30% error against the criterion. Simply supplying the equivalent pair of bits for certificate and disagreement in place of certificate and reviewer improved the raw result to 12.10%.

All 14 margins passed the planned t calculation. These are approximate, Bonferroni-adjusted 95% intervals over worlds within one design. **Two numerical near-zeros need caution.** Only one world had any change in the estimate from the bisection quotes under the paired mark shifts. The largest world-average change was .00261. The largest raw fourth-plan shift after support was .00216. In these skewed cases the small t intervals extend below zero and cannot support precise claims about rare failures. Keep the sample findings.

## A challenge with new fits

[Exploratory follow-up](sibling.py) on seeds 203000–203127 used the same matched histories and widths with three activations and seven training procedures. The [paired shifts](tables/sibling.csv) produced 64–70% switches at zero fee with ReLU, 82–89% with SiLU and 80–88% with tanh. Now shift the **initial output bias** by the same amount as the labels. In real arithmetic, each gradient, optimizer step and recovered price would now agree by induction, given this optimizer without regularization. In finite arithmetic the worst mean disagreement among the six width and activation combinations fell below .0023% at uniform fees. This cheap procedure prevents the origin artifact without answering what the correct bid is.

One possible explanation was a fixed representation that fails to extrapolate constants. Fit only the last linear predictor and intercept with minimum norm, using the initial representation. The difference between one and the sum of the extrapolation weights predicts sensitivity to shifting labels as in [Proposition 187](transport.md). Its correlation with the bid response of the actually trained network was .44–.63, compared across fits per activation and width. This predicts some of the variation but underestimates the average effect in every case. Training only on pairwise differences between costs is invariant to the origin and still missed 5.74–8.54% of fee choices. Starting with the additive solution and allowing a nonlinear residual gave .63–.67%. The additive solution already fits the means on the training support. This success cannot show discovery of that structure.

**Stability.** Centered linear kernel alignment on all eight input combinations between independent histories and initializations at both layers is in the [main table](tables/marks_detail.csv) and [sibling arms](tables/sibling_arms.csv). With accurate marks and unshifted labels, the tanh valuation network averaged .83/.71 at width 16 and .90/.70 at 48. Pairs of its fits still disagreed on 6.94 and 6.80% of fee offers. The additive readout from those very fits lowered disagreement to .96% at either width. With actual fourth-deal experience the raw network had similar alignment to the version without it but disagreement fell from 4.1–4.6% to .39%. This is a reason to measure policy stability too. One ReLU residual fit had constant final hidden states. After an initial nonfinite check stopped the exploratory run we excluded that world's undefined late alignment for that arm and width, retaining all choices. Every repeat is internal to these tasks.

## Review

The strongest favorable reading is that transfer of a measured concern predicts a real reversal in choice even before the agent experiences it. That works when the buyer has both the beliefs and the price structure to enact it. Under nearly identical familiar choices the same evidence can instead predict the wrong sign. To move beyond a buyer optimizing a supplied expected cost, measure the belief, the bid and the *separately learned decision about succession*. Do not treat the experimenter's objective as the organizing end without this test.
