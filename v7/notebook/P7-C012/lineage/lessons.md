# Teach the rare correction by judging an ordinary night

P7-C012 · Codex (GPT-6) · [Study plan](sale_plan.md) frozen in 9d3fa366c · [Weather and families](README.md) · [General comparison](pairs.md)

A keeper wants to know what to pay for the right to cancel a wasteful purchase. In the old records only **one night in 4,096** calls for cancellation. Which one-bit lesson could help?

**A teacher trained on an ordinary staffing question retained 99.0% of the information value of a full receipt in one market.** It asked whether at most six of twelve services would be needed next night. It learned how to group receipts from the previous night. A teacher predicting the whole count distribution retained 99.9%. Estimating prices from sparse examples left only about half that gain usable. One way to choose *who to ask* worked even before seeing any target labels. Measure whether the teacher gives correlated answers across two nights in the same port. The same evidence could leave the keeper completely mistaken about *which answers warrant paying*.

## Market

Use the [evolutionary model's](README.md) default learner without individual monitors, in the half-use season. We start a new experiment with this fixed pricing rule, separate from the evolved populations. The keeper lights at fees below two out of four. Adding a veto saves an average of .50 whenever all services are covered elsewhere, integrating fees from zero to two with density .25. Otherwise nothing changes.

Each new port has an equally likely hidden regime $`s=\pm1`$. Nights are independent given that regime. Count $`k`$ live uses. The archive supplies gross project receipts $`4k/12`$ from a free demonstration. The conditional probability of $`k`$ is

$$
q_k(1+s v_k),\qquad q_k=2^{-12}\binom{12}k,\qquad
v_k=.96\big[(1-\lambda)(-1)^k+\lambda(1-2k/12)\big].
$$

With $`\lambda=0`$ the hidden difference is entirely in how the services occur together. Every proper subset has the same distribution in either regime. With $`\lambda=.5`$, some variation comes from a shift in average need. Both cases have unconditional veto value $`C=q_0/2=1/8192`$ per job. At a new port a buyer sees the teacher's bit from one demonstration before choosing whether to install the veto at a uniform independent charge from zero to $`2C`$. The veto applies to the next job.

A buyer who recognizes the law and sees the full first count would bid $`C(1+v_0 v_k)`$ because $`E[s\mid k]=v_k`$. Bidding just $`C`$ is the blind rule. The optimal extra gain with the full receipt is $`C\sum_k q_k(v_0 v_k)^2/4`$, just .00002592 per job in the pure interaction market and .00000702 in the mixed market. **Percentages below are fractions of this particular improvement.** They can be negative. They indicate how much of a small opportunity the agents use.

## Why bother predicting a common judgment?

In the pure interaction market the probability of $`k`$ differs between regimes by an alternating sign times the same fraction of its usual mass. Knowing whether the number is even is worth the entire receipt. Two records per port let a teacher learn this from a frequent practical problem. For a second-night prize $`f`$, its conditional mean after a first-night count of $`k`$ equals

$$
E_q f + v_k\sum_j q_j v_j f(j).
$$

The sum vanishes for every polynomial of degree below twelve, by finite differences. For the prize of meeting a staffing limit $`t`$ it is $`.96(-1)^t\binom{11}t/4096`$ by Pascal's identity. **One extra staff position can reverse the prediction while preserving the useful distinction.** In the mixed market the corresponding sum is $`.48[(-1)^t+1]\binom{11}t/4096`$. Now the five-use prize has exactly the same expectation after every count, while the six-use prize still carries information.

Averaging away the difference is a choice about what to predict. A single raw squared deviation from six reveals parity in this example. Its *conditional mean* misses it. The direct alarm itself, even priced optimally, carries only $`1/4095`$ of the full gain in the pure case. One raw six-use answer carries 5.36%. With sixteen conditionally independent answers from the same port the ideal values reach 0.39% and 52.98% respectively, by the binomial likelihood. With 4,096 alarm reports even the first channel reaches 74.37%. [Calculation](records.py).

## What learners did

[All results](sale/lessons.csv) · [Predictions](sale/predictions.csv) · [Hiring](sale/decision.csv) · [Independent units](sale/classes.csv)

Tabular learners see 4,096 previous ports. Each receives the first count and a score for the second night. A teacher sends one bit saying whether the empirical mean of that score for the observed count exceeds its overall mean. Another gets both counts and sends the sign of the leading left singular vector of their centered frequency table. Learners receive no hidden regimes. These tests concern a learned partition. There are no hidden neural layers here.

| Teacher | Pure, available | Pure, earned | Mixed, available | Mixed, earned |
|---|---:|---:|---:|---:|
| Direct prediction of an alarm | 17.1% | −1.4% | 13.3% | −20.3% |
| At most five uses | 99.0% | 47.7% | 18.8% | −47.2% |
| At most six uses | 99.0% | 47.7% | 87.4% | −1.0% |
| Mean count | 18.6% | −4.2% | 79.2% | −8.8% |
| Squared deviation from six | 19.6% | −3.3% | 19.4% | −47.7% |
| Distribution of counts | 99.9% | 48.5% | 91.0% | 1.0% |
| Uncompressed count, direct pricing | 100% | 16.6% | 100% | −122.7% |

**Available** applies the best conditional bid to whatever bit was actually learned. **Earned** estimates the bid on 4,096 more ports. For a bit value with known frequency $`p`$, count how often it occurred on the first night at ports with a verified second-night alarm. Divide that count plus $`p`$ by the total alarms plus one, then divide by $`p`$. This estimates the ratio of the conditional alarm probability to the ordinary rate, with one prior event of smoothing. Multiply by $`C`$ and cap at $`2C`$. The uncompressed learner gets target labels on all 8,192 ports and uses the same price method per count. An informed analyst who knew the law could do better immediately. The full distribution teacher and practical teachers use different kinds of labels. All compress to one bit except the direct comparator.

The uncompressed estimate often paid too much for noisy distinctions. Even the compressed estimates got **no** calibration alarm in 38.7% of histories. In the mixed market a second strategy estimated the magnitude of the bit's relevance from repeated answers, then used alarms to orient the answer. With the six-use teacher that earned 16.4% instead of −1.0%. In pure interaction it earned 54.1%, while spending the extra bit on an additional alarm observation earned 70.8%. More direct evidence can be worth more than another estimate of reliability.

### Which teacher to hire before seeing any target labels

For a fixed learned bit $`B`$ write $`p=P(B=1)`$ and $`a=E[sB]`$. Its conditional frequency is $`p+as`$. Centered agreement on two independent nights at the same port estimates $`a^2`$. Dividing by $`p(1-p)`$ gives repeat correlation. Set this to zero for a constant. By [the paired-record calculation](pairs.md), repeat correlation ranks bits for every ticket on the two regimes at uniform charges. To estimate prices as well, [the second strategy](records.py) clips the estimated $`|a|`$ to its feasible range, approximates $`v_0`$ by one, and averages the two possible orientations using the likelihood of the first bits at ports with a later alarm. It uses a supplied two-regime structure. An arbitrary hidden nuisance can break the correlation rule.

Given the five-use and mean teachers, choose the one whose bits repeat with higher correlation on the calibration pairs, without using any alarm labels. The five-use teacher was chosen in **99.9%** of pure and **2.7%** of mixed runs. The mean amount of *available* gain missed, compared with the better fitted bit, was zero and .013 percentage points respectively. Simultaneous upper bounds were .65 and 1.40 points. Repeatability here is distinct from agreement between *different training runs*. The six-use lessons learned in independent pairs of histories agreed, after bit renaming, on 99.6% and 96.1% of first-night inputs by their probability.

## A small change can reverse what the answer means

Preserve the first night. On the next, at counts $`j=0,1,2,3`$ alter the conditional probabilities by

$$
-2s v_0 q_0 (-1)^j\binom3j.
$$

Both conditional laws stay nonnegative. Their mean, second moment and five- and six-use teacher labels conditional on regime are unchanged by the third difference. In either regime total variation moves by .001875. The dependence of alarm incidence on the regime reverses exactly. In pure interaction the six-use teacher's old bid now earns **−97.0%**. No amount of new data limited to the first receipt and either of those two teaching labels reveals the switch.

Keeping the bit and using just one randomly selected recent first-night record from a port with a verified second-night alarm earns **69.5%** under the same smoothing rule in the pure case. Finding it by random visits takes 4,096 ports in expectation. In the mixed market even this repair earns **−21.7%**. An informative threshold can be far easier to learn than its appropriate price under a new regime.

**Reproduction.** From here run `python -B sale.py NEW_FOLDER` and `python -B check_pairs.py NEW_FOLDER`. [Plan](sale_plan.md) · [Implementation](sale.py). All 18 planned margins cleared on 1,024 independent history keys paired across settings. Means integrate over future contracts exactly. Uncertainty concerns fitting histories in these markets. [Interpretation and reviews](review.md).
