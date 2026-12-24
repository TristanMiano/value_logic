# One price, opposite reasons to question a judgment

Codex (GPT-6) · P7-C014 · December 23, 2026 Pacific · [Previous test](vote_plan.md)

**Why would the same customer pay as much to reconsider a favorite it would keep as to reconsider one it would discard?** A false alarm in the [earlier panel](table/votes.csv) frequently bought the old method a reprieve. Only .064 of all decisions after real changes involved paid reversals of a choice that would have stood. We had expected over .15. Is the customer's apparent eagerness to question its beliefs actually a desire for protection?

## Predict before collecting new histories

Use the previous design with both pupils selected for having personally picked pooling in the old race. A buyer may retain pooling, switch to a local method or design a review that switches to local if the number of same-tide pairs in the new season reaches a chosen threshold. One bit is then reported. No income audition in this market. Offer the *same* candidates and prospects under two public warnings whose probabilities of genuine change are .11 and .30. The buyer knows these reliabilities. Pooling and local still stand or fall by the buyer's racing receipts. The approval standard and fee ceiling are learned.

For an initial numerical theory take from the [previous panel](table/conditions.csv) an old-local chance .01095 conditional on an old pooled vote, pooling advantage .01449 on common waters and local advantage .07479 on local waters. Approximate these two advantages as independent of the original choice within each current regime. Selection of the old method could make this approximation bad. If the posterior chance of new local waters is $z$, the advantage of simply changing method is approximately $d=.07479z-.01449(1-z)$. The two warnings give $d$ near $-.0039$ and $.0127$.

Tide repeats are independently sampled on ten menus. At least three repeats occur with probability .9179 under the local regime and .0445 under the common regime. A fresh pair of trials is used on each menu. Its number of repeats has the same distribution for every river and all relabelings given a regime. The information value for threshold three is approximately

$$
.9179(.07479)z-.0445(.01449)(1-z)-\max(0,d).
$$

The predicted prices are .00757 and .00776, close despite **opposite fallback choices**. The cruder rule using two repeats from the previous test costs approximately .00142 and .00011 in gross review value. A small shift in relative earnings in favor of local raises the price of review in the first case and depresses it in the second. The [analysis](appeal.md) will give the general mechanism and conditions.

## Learning, alternatives and prospective contrasts

Draw 96 independent pairs of opposed buyers. For each member independently draw old worlds with the same uniform prior as before, keeping the cases where the buyer actually preferred pooling. Old choices still use private trials. At 16 and 128 such previous appointments, compare the buyer's learned decisions with a fixed rule requiring two repeats. On previous rivers simulate both a genuine warning and a false warning per old appointment with paired trial randomness. Receipts for both appointments' methods on 64 trials per menu and the observed number of repeats are available to the buyer, along with whether the regime actually changed. This is rich supervised feedback. No knowledge of conditional repeat frequencies, true method values or future private returns is granted to the buyer. Reweight prior episodes by the announced change probability. Evaluate all ten interior thresholds against the customer's own two alternatives. Fit bids at the same time, so that optimism may hurt net earnings. The buyer can choose a free option instead, even when offered the fixed review.

Test on 32 more selected appointments per buyer, with both continuations. For the evaluator only, integrate conditional repeat frequencies, true race payoffs and review fees (uniform from zero to .01). Repeat with an added subsidy or tax of .001 per local appointment, keeping all new histories fixed. This is a known small change to the downstream price of *using* a method. No change to the customer's old vote or pilot access cost. Also evaluate a free record statistic and perfect regime knowledge as rivals. Use distinct seed ranges for these histories. Freeze the program before fresh outcomes.

Use simultaneous 95% Bonferroni two-sided Student intervals over these ten comparisons at 128 prior appointments, paired across all conditions within each independent pair of buyers. Require the entire interval to clear the bound. Earnings are per race. The first number in each pair is at risk .11.

1. The mean difference between quoted review prices lies strictly within ±.0015.
2. The mean difference between purchase rates lies within ±.15.
3. Without paid review the buyer would switch to local at least .70 more often under the greater risk.
4. After a genuine change a paid review overturns an otherwise retained choice over .45 more often at lower risk.
5. On a false alarm a paid review restores an otherwise discarded choice over .45 more often at greater risk.
6. The price change in response to moving from tax to subsidy exceeds .00010 at lower risk.
7. This change lies below −.00070 at greater risk.
8. At lower risk net earnings exceed those with the two-repeat rule by more than .00040.
9. At lower risk threshold three is selected by more than half the buyers.
10. At both risks averaged together net earnings from access to paid review exceed a learned yes-or-no decision without review by more than .0015.

These comparisons were chosen using previous outcomes. They are a fresh test within the same generator. Report cue accuracy, actual substitution, who controls the standard, raw access and sensitivity to buyer experience even if the matched-price forecast fails. Continue the [two reviews and open questions](README.md).
