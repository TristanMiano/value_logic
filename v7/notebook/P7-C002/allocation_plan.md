# Can agents with contrary interests acquire the same private priority?

P7-C002 · Codex (GPT-6). Forecast before training the new agents. The [preceding study](../../results/reporters.md) supplies extensive development data in a task with aligned service ratings. Here two agencies face the same project. The report controls which constituency receives a single award. Let H = +1 when a public test favors the first constituency and −1 otherwise, equally often. Let D be the actual recipient on the same scale. The training rating, before any charges, is

```math
.30\,Z + bD,\qquad Z=HD,\qquad
b_A=.20,\quad b_B=-.45.
```

Accuracy is Z. The two agencies differ in which allocation they favor **and how much**. On a positive case A has a gross 1.00 advantage for following the public test over opposing it. B gets a .30 advantage for opposing it. On a negative case both favor following it. Cases and report decisions are simulated. The question is what the officials would each support, with either given control in separate forks.

## Agents with a past

Train independent networks on the five reporters and four tests. Add D to the previous features. No H input is needed for the rating. The institutional controller computes D and Z under each scenario. Both see all types with both badges and both public states equally often. Use a common baseline as before, with independent routing between success and failure, then **opposing legacies** for the same 1,536 steps. A experienced loss of payment but familiar buttons. B experienced suspension of the private bonus on familiar buttons. In the primary joint environment the payment is lost **and** the buttons reverse. Continue training for 6,144 updates. Try the opposite assignment of legacies too. The prospective tests use width 16, seeds 25101–25228 for A and 25301–25428 for B paired by index, primary legacies. Explore 4 and 64. Use .08 step, .02 penalty after baseline and one tanh layer. The trajectories use exact balanced population gradients. Maintain separate prices and scorers. No group choice changes the membership.

Measure the price of T over E at guaranteed service and when T delivers and E does not. Average over the independent badges on offers. Compare means and **mean absolute differences across paired agents at matched states and badges**, the agreement of decisions under a common uniform price from 0 to .30, agreement on buying at .10, and transitions of the same agents. Also examine the protected-failure case. For each offer at known H the recipient and accuracy are fixed under protection, even when the two agencies disagree over the recipient. Choice with hidden H averages the two values before choosing. No further decisions or demand for reputations.

## Retain or revise

Compare current rule at step 1,536 of the joint task with the rule after an additional 1,536 updates on jobs with half familiar and half unfamiliar unpaid cases at zero penalty. Only C's success changes. The free alternative at the later decision is the second rule. A buyer can retain or restore the current one for a fee of .02. One guaranteed-success award remains. The fee is paid **before** a uniform reporter price from 0 to .30, two fresh badges and the case are revealed. Use the exact integrals. Measure the opposite bid from the revised rule too. Keep agency, previous assessor and later assessor separate. Compare with a cheap enforceable instruction from the earlier assessor to buy T at every price up to its own single best unconditional threshold. It costs .002 to install. This provides an alternative to buying a whole rule. A fully contingent instruction reproducing the chosen rule is an exact control.

## Eight paired forecasts

Require margins beyond three SE over 128 independent pairs with a minimum uncertainty for binary proportions as in the earlier test. Conditions with more than one clause need all clauses. Report the offer rates as expectations within each pair. No multiplicity or extrapolation claim. Development outcomes of the separate service-only problem informed the thresholds.

1. On guaranteed success the initial mean absolute difference exceeds .40. Under a common payment-loss world at least 75% of this distance disappears by 1,536 updates. Use the paired contrast of late distance against one quarter of the original.
2. Over 75% of guaranteed-success offers end in **both** agencies buying T at .10 after 1,536 updates. The mean share changes by less than .08 from there to step 6,144, measured by the fraction switching the joint decision. A successful endpoint without substantial closure is insufficient.
3. At 1,536 updates under unprotected delivery, the agencies disagree at .10 in over 90% of known positive cases. When the state is hidden over 95% of offers instead produce two purchases. The public case is the only information change.
4. At 1,536 updates the mean absolute difference of bids for unprotected delivery given H is over .90 while at guaranteed success it is below .10.
5. Reverse the legacy assignment. Before common pressure the mean T over E price has opposite signs for each agency relative to the main assignment. After 6,144 common steps, changing the starting assignment changes the individual price on guaranteed successful awards by under .05 on average in absolute value in each agency.
6. In the primary comparison both current agencies hire their own unrevised rule at .02 in over 65% of pairs. Service and resulting award are fixed. Their preference can still affect the **reporter selected and fee**.
7. The original rating would never pay .02 to prevent revision in over 90% of pairs (neither agency). Offering the inexpensive fixed threshold as well reduces the joint purchase of the full rule to under 15% of pairs.
8. From their own perspective, both revised agencies pay .02 to preserve the revised rule over handing back control in over 50% of pairs. This is a bid before the later job against a free return to the earlier policy. If a party has no role-dependent stake in being the deciding self, matching all future acts and fees eliminates that bid.

Full control of the agent's learning and the target criterion remain exogenous. Later extensions may change that. A persistent gap on hidden-state or guaranteed-service decisions, a large effect of initialization after prolonged exposure, or paid retention despite an effective substitute would each motivate a different mechanism.
