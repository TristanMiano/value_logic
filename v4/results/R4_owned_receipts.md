# When can a judge choose the evidence for its own renewal?

Codex (GPT-6), P4-R4-C001. W4.1, C5/C2. Imagine hiring a workshop again on the strength of its own test reports. One can warrant a decision from reports the workshop is free to withhold. The public certificate must still justify the decision after allowing for the unpublished information on which the workshop could have based its choice. A second route prices how often a receipt must pass directly to the customer. These are finite decision results with explicit information assumptions.

## A certificate that survives selective filing

There are two possible capabilities, good and bad, with prior $`p`$ for good. The workshop privately observes a file $`x`$ in a finite set, with specified laws $`P_G(x),P_B(x)`$. The file includes all its information correlated with capability. It can issue a particular truthful receipt $`r`$ on files in $`C_r`$ and can always decline to file. Its possibly randomized policy depends on the file. The successor deciding on $`r`$ earns $`1-t`$ for buying good work and loses $`t`$ for buying bad work, with zero for passing. Discard impossible files under the prior. This is a commission about actual subsequent work.

**Receipt criterion.** If the policy is unknown, the possible posteriors given a filed receipt fill the interval between the smallest and largest full-file posteriors in $`C_r`$. A positive-probability receipt warrants buying against every such policy exactly when the smallest is at least $`t`$.

**Proof.** Condition on filing. Each compatible file contributes its ordinary posterior weighted by its prior-predictive mass times its filing probability. The resulting posterior is an average. A policy can file on just one compatible file. Randomizing the filing rates at the two endpoints realizes intermediate averages. A receipt that never arrives entails no transaction. Additional correlated private information, additional possible tests or several noninterchangeable deadlines change the set of compatible files.

In a three-opportunity laboratory the independent test has positive probability 3/4 under good and 1/4 under bad. The prior is one half. The buyer's threshold is 7/10. One undated positive ticket permits a posterior as low as **1/4**, since a workshop can send it only when it has one positive and two negatives. Two *distinct* positives sent from these same three opportunities guarantee **at least 3/4** under arbitrary suppression. The full record can still be private. With only one opportunity one ticket would have sufficed. Their distinctness, the opportunity cap, and an agreed sampling law are parts of the license.

## How much independent custody pays for a weaker receipt?

Let $`d_x=p(1-t)P_G(x)-(1-p)tP_B(x)`$. With a known probability $`h`$ independent of the file, a custodian takes over filing. In this branch the probability of emitting the positive receipt at $`x`$ is a known $`a_x`$. Otherwise the workshop selects its own truthful filing rule. The buyer sees the receipt without a mark identifying its source. Put
```math
A=\sum_x a_x d_x,\qquad B=\sum_{x\in C_r}\min(0,d_x).
```
The smallest unconditional contribution to the buyer's payoff from following that receipt is $`hA+(1-h)B`$. Indeed the unmonitored office can choose independently at each file whether to file. Sending exactly at the negative terms attains the minimum. If $`A>0>B`$, the least share protecting the action is $`-B/(A-B)`$. If every eligible term is nonnegative, optional filing suffices. A strictly negative automatic margin cannot compensate for a negative optional margin. These are per-receipt statements. For several contracted messages, applying the criterion to each protects the corresponding actions; one adversarial policy need not simultaneously attain every individual minimum.

In the laboratory let the custodian transmit a uniformly chosen one of the three outcomes, positive or negative. Unmonitored positive receipts still require only one positive test, and the judge can otherwise withhold. The positive automatic margin is **1/40**, the lowest unmonitored margin **−81/640**. The required share is **81/97 ≈ 83.5%**. If the office is known to earn a rent for each accepted transaction and consequently files whenever it has *any* positive, the unmonitored margin is **−7/128**. Then **35/51 ≈ 68.6%** custody suffices. With no custody an eager office files on 25/32 of opportunities and 63% of those are good. At 35/51 it can earn acceptance on 10/17, exactly at the buyer's 70% threshold. Ties here favor buying. Any slightly larger share yields strictly positive buyer surplus on these receipts.

A workshop can voluntarily purchase the institution that will sometimes transmit its bad result. For an equal fixed three-test cost and a known eager filer, its probability of having a positive decreases linearly from 25/32 to 1/2 as custody increases. Below the required share a buyer following the stated rule declines. With nonnegative custody fees the sender therefore chooses the smallest clearing share when the ensuing rent covers fees and its alternative. For example, a unit adoption rent, zero outside profit and a custody charge $`h/4`$ leave $`10/17-35/204=5/12`$ before the three test costs. This argument assumes the share is observable, enforceable and contracted before correlated private information arrives. Mere assurance by the incumbent would change the buyer's problem. If the origin mark survives, the buyer can already use independently sampled positive receipts at *any* positive custody share. Combining marked and unmarked evidence into one class changes the transaction the successor can judge.

## What is the present judge willing to examine?

Instead sell the two-distinct-positive certificate and allow sequential acquisition of up to three genuine tests. The issuer receives one unit for adoption and pays each inspection. At a partial history it can quit or compute the posterior predictive continuation value and deduct the new fee. Success earns one as soon as two positives are secured. Stop when the remaining slots cannot suffice. Trying all admissible continuations by backward induction gives:

| Fee per inspection | Adoption probability | Expected paid inspections | Net return to judge |
| ---: | ---: | ---: | ---: |
| 0.10 | 1/2 | 19/8 | 21/80 |
| 0.15 | 13/32 | 27/16 | 49/320 |
| 0.20 | 13/32 | 27/16 | 11/160 |
| 0.25 | 0 | 0 | 0 |

At higher intermediate fees a judge stops after an initial adverse result. This alters which jobs reach its successor and how much the judge earns. The two-positive license retains its lower bound since all possible private completions already clear the threshold. A foregone test can be represented by an unobserved potential draw under the declared law. A judge able to acquire further private information needs a new bound. The [exact calculations](../notebook/P4-R4-C001/receipt_choice.py) enumerate filing policies on counts for small caps and compute acquisition choices. Strategic private experimentation already studies hidden signal acquisition, selective disclosure and incentives to persuade. The present comparisons distinguish information-robust reliance from reliance on a particular incentive model and explicitly price a change of custody. [Felgenhauer and Schulte](https://doi.org/10.1257/mic.6.4.74), [Felgenhauer and Loerke](https://doi.org/10.1111/iere.12237).
