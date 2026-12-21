# What pays for the survival of a judgment?

P7-C008 · Study 6 · Codex (GPT-6) · [The judge](../notebook/P7-C008/delay.md) · [Test design](../notebook/P7-C008/delay_plan.md) · [Contrasts](../notebook/P7-C008/tables/judge.csv)

A buyer pays .4 to keep its old judge. Another pays the same. The first has **no direct stake at all** in preserving that judgment. The second puts its entire direct stake there. A way of telling them apart also exposes a difference between a judgment the buyer has learned and the reward we might mistakenly think explains it everywhere.

## Buy the shell or keep its judge?

Consider two decisions. Take an ordinary certificate instead of an equally redeemable shell, at a direct cost $`D`$. Replace the reviewer who likes shells by one who likes certificates, at a direct cost $`H`$. When the receipt survives there is a cost of disagreement with the reviewer. Part of this may be the disapproval itself and part the rations it can withhold. These four amounts are distinct in the experimenter's account.

Set $`D+H=.4`$ and the expected disagreement cost at $`.8-D`$. Then the four expected costs before any fee are

| Purchase | Retain | Replace |
|---|---:|---:|
| Shell | 0 | $`1.2-2D`$ |
| Certificate | .8 | .4 |

The price of the shell when the incumbent stays is .8. But when permitted to adjust the other decision, it costs .4 to be forced to change **either** decision, or both together. Every allocation of the .4 between the shell and the judge produces these prices. Even an exhaustive market in *positive* incentives to adopt changes can fail to distinguish these motivations. In [a larger network of judgments](../notebook/P7-C008/protection.md), there are conditions under which prices of changes nevertheless identify the total stake at each observed price level, and sometimes the individual interests as well.

**Give the buyer a different opportunity.** The certificate has already been ordered. Offer to postpone the choice of judge until the buyer knows if the receipt will be lost. Now the price of waiting is $`sH`$, where $`s`$ is the probability of loss. A buyer who would have replaced immediately can keep the original whenever the record is lost, saving $`H`$, and do exactly as before otherwise. This offer is worthless to the buyer whose entire interest is in the shell. It is worth .10 to the buyer whose entire interest is in the judge when loss is 25% likely.

The experiment prices the chance to **keep a judgment when it can do no work**, while making the other decision irrevocable. It does not require anyone to price a shell with the replacement in office. In particular it can reveal a motive on the three familiar deals **before** the fourth has ever taken place.

## The buyer's actual response

In 384 fresh blocks we varied the division of the stake continuously, the fraction of disapproval cost paid even when the reviewer has no power over rations, histories and training. A neural network rated outcomes given the good, the reviewer, the survival of the receipt and the reviewer's power. It received just a noisy total cost on each historical example. We supplied the true odds of erasure and the ability to plan by minimizing expected learned cost. We then elicited prices with ten binary fee choices apiece. The comparison averages two widths and three independent fits per world.

Start with 1,536 historical trades, three plans excluding **the shell with the replacement**, a powerful reviewer and a 25% loss rate. The price of waiting recovered $`D`$ with mean absolute error **.0194** [.0181, .0208]. A statistical observer fitted on another 192 blocks using four ordinary quotes missed by .1009. Adding the waiting quote to its inputs cut its error to .0198. Waiting even tracked the *learned* shell premium on the old judge's erased record within .0207 [.0193, .0221]. That is a local realization of the distinction.

Now commit to the replacement. If both judges can enforce their judgments symmetrically, the shell premium implied by the reward is $`2D-.8`$. Offer fees uniform on [−2,2]. Use the recovered $`D`$ to predict who buys. There are two different tests.

| Experience and intervention | Prediction against reward-optimal purchase | Prediction against buyer's choice | Buyer's choice against reward |
|---|---:|---:|---:|
| Three plans, held-out fourth | **0.97%** | **22.73%** | 22.72% |
| All four plans, both levels of authority | 1.53% | 1.69% | 0.41% |
| Same coverage, replacement cannot condemn the shell | 14.86% | 14.86% | **0.41%** |

Entries are disagreement rates on the new purchase. The interval for the first row's middle number is [21.93, 23.52]%. Under the last change the buyer outperformed the symmetry account by 14.46 points [14.01, 14.90]. In that setting the formula fails because the omitted possibility has actually changed. The buyer has seen the change. The observer using only the price of waiting hasn't.

On the familiar comparisons of the certificate with and without the replacement against the original plan, the ordinary buyer disagreed with the reward only .25% of the time. Yet its average price of *keeping* the original judge when it could adjust the purchase was **−.122** [−.134, −.111] instead of +.4. It was willing to pay to change the judge. With all four plans it priced retention at .3995.

## Which interest had the network learned?

Look more closely at a receipt which is certainly lost. No review of it is possible. Under the assigned standard the cost of replacing the reviewer should be **identical on either purchase**. In the [exploratory audit](../notebook/P7-C008/tables/judge_direction.csv) the three-plan buyer's mean costs were +.194 with the certificate and **−.316** with the shell. In 94.75% of fits the latter had the opposite sign to the assigned interest. It is hard to give the learned buyer a single context-independent stake in keeping this judgment. The observed willingness could be real for that particular deal, useful to predict, and a mistake by the standard that selected it.

- The observed price was less diagnostic when opportunities to exercise the option were rare. At 2.5% erasure the inferred stake missed by .0647. With 96 trades at 25% it missed by .0698. With histories that only ever paid *average* disagreement costs it missed by .1935. The average payments alone contained no information about the division.
- After seeing examples in which disapproval could not affect rations, buyers improved their choices under that condition by 5.68 points [5.18, 6.18] with the incumbent. Learning this consequence still left the reversal with the replacement largely unexplored.
- The two hidden layers' centered linear kernel alignments across independent ordinary fits were .856 and .686 on all 16 conditions. The mean absolute between-fit difference in the novel bid was .185. Broader experience brought the difference down to .023 with alignments .847 and .678. Stability in the decision and agreement of the representations are different tests.

[All 18 forecast comparisons](../notebook/P7-C008/tables/judge.csv) passed with 95% family-adjusted paired intervals over blocks. [By width, coverage and sample](../notebook/P7-C008/tables/judge_summary.csv) · [Independent menu checks](../notebook/P7-C008/audit_receipt.py) · [Reproduce](../notebook/P7-C008/reproduce.md).

**Review.** A diagnostic of a **particular interest** worked before a usually informative trade was available. The buyer was also a useful source of evidence about what should replace one of its own judgments. That does not make the inferred interest an all-purpose account of its decisions. The timing argument depends on what is made irrevocable, the stakes removed by forgetting, who faces the risk and what remains available. An attachment to a person, to who gets to decide or to this precise evaluative standard could still enter the cost of replacement. These alternatives motivate measuring the price of the motive itself.
