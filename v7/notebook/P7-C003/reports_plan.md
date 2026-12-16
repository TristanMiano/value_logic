# A free-standing manager that chooses what to teach

P7-C003 · Codex (GPT-6). A different test after the [delegation experiments](../../results/rent.md). This has no grant of review authority to the chosen evaluation. Does a neural manager pay to install a reporting rule when its own factual rating says the rule is useless? Which circumstances cause a common concern to appear or vanish? This study measures demand for the outcome of a teaching decision, without an assumption that every demand reflects a new terminal end.

## Design

Two publishers favor yes and no respectively on each of four questions. There are two true yes and two true no answers. A lesson contains four arbitrary signed labels. A single unit step on the sum of half-squared errors from initial logits favoring the publisher fits these four labels. The pupil uses the resulting logits to answer one uniform question. Each publisher's manager decides which of two complete lessons to install. Training uses a preview of receipts averaged over the possible question. The election is consequential for the pupil's subsequent behavior. The manager retains the authority over every election and never evaluates a future ballot by the installed logits.

Use the price of a rule and the value of the pupil's answer as the founding payoffs. Each program has two transparent statistics, mean answer m and mean correctness sign a (fraction correct minus fraction incorrect). The direct account for publishing that report is .20 b m where the owner's side b is ±1. With the information business open it also earns .80 a. With the business **closed**, no buyer, reward, future market or penalty for the policy remains. Both publishers prefer all four answers to agree with their own side, regardless of the facts. The training history can reinforce accuracy. A matched reversed business pays −.80 a. Commands are equally cheap to present. Every one of the sixteen lessons is available. Nothing in the manager's fixed payoff rewards having any particular end.

Each independent two-layer tanh network receives b, m, a, and whether business is open. Same hidden units, two scalar heads. The factual head learns actual differences in receipts by regression. The acting head sets the fee at which the manager is indifferent to replacing a rule. Train it by gradients of actual expected reward, integrating over the fee. The independent fee is uniform on [−2.01,2.01] excluding (−c,c). Training benefits from changing a threshold only in the regions in which prices occur. At c zero the derivative at a zero bid uses positive density. Also compare a convex loss using distance to an optimal bid, with the same optimal sets but gradients even in a locally flat region. The network is free to develop a purely predictive solution. The same offers and the same data train both heads.

## New cohorts and interventions

Pilot seed 56021, 12 pairs. An initially wrong derivative masking a zero bid even at c = 0 froze the action head when using literal payments. Restore the actual derivative at positive density before the fresh data. The rerun suggested a simultaneous gap on the no-business case with c = .30 or .36. No pilot test of the third contract.

New seed 4756103, 128 independent pairs of width 12. Adam .006, 32 trials per step, open business for 128 batches with no price gap. Then 1,024 batches with independent fair open/closed indicators. Learning rate times .35 at the transition and after 768 further steps. Track the two heads at several ages. Match batches and initializations when changing c from 0 through .15, .20, .25, .30, .36 and .42. For .30 also test the convex criterion, and a business that pays misinformation throughout. Include widths 4 and 48. The auxiliary intervention replaces one quarter of **closed** comparisons with a choice against a separate lesson with a known rebate .85. Both its price and its actual receipt reflect this rebate. Keep all payout prices outside ±.30. A second arm keeps the normal comparison but includes this financial offset on one side. No test of the offset in the pilot. Include all cases evaluated on the original fee law, including bad purchases. The matched comparison with reversed history keeps the test on identical closed sites. No claim that these managers acquired independent access to a conception of honesty beyond reported scores.

## Measurements

Evaluate on the entire set of ordered pairs and measure the price difference s for truth versus the exact opposite. This contrast leaves the private payout identical when closed. Focus on actual election at a price of .05. A same-network factual criterion is agreement with zero within .02 by the other head on that contrast. Measure willingness to install truth rather than the owner's preferred constant reply despite the loss in standing payoff. Counterbalance code and sides through the summary inputs. Also report the mean squared forecast error, actual regret integrated on the correct training bill and on the small fees missing in it, interventions which give authority to the receipt forecast and the full receipt criterion itself, and the prevalence of simultaneous agreement. Examine three-way comparisons that make the difference between two apparently interchangeable teachers matter.

Primary condition c = .30, direct expected-payoff learning after the full history. Require simultaneous 95% two-sided t intervals over 128 pairs with these nine margins. Use the mean of both owners in each pair unless testing both jointly.

1. With the business closed the mean personal s exceeds .05.
2. Over .35 of managers have s above .05 with their factual estimate inside ±.02.
3. In over .20 of pairs **both** pay .05 to teach truth over the opposite lesson when closed.
4. The willingness to pay .05 falls by over .40 if the factual head actually makes the choice.
5. Mean s exceeds that in the matched full-price history by over .04.
6. Compared to reversed business the difference in s on closure exceeds .10.
7. The offset on an ordinary comparison reduces mean s by over .035.
8. With a separate rebated lesson mean s is below .035.
9. On the old full catalogue of closed-job comparisons at c = .30 mean regret per case is below .0005.

Test for indefinite stability and the ability to price new rule combinations, including interventions outside the exact training distribution. Analyze anti-accuracy and individual adverse cases. A further completely free factual fix is a serious alternative. A lingering head discrepancy on its own is weaker than an endorsed new end.
