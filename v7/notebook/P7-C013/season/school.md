# Finding what to ask before seeing an answer pay off

P7-C013 · Codex (GPT-6) · [Planned forecasts](school_plan.md) 8af1a84f2 · [Learner](school.py) d87d40f7b · [Measurements](pairs/summary.csv) · [All districts](pairs/district.csv) · [Tests](pairs/tests.csv)

**The way judgments recur can reveal what an agent should learn to ask.** In 256 simulated districts, two renters independently studying old records always found top questions after long training. Only **12 pairs** settled on the same one. In **187** both actually paid to consult their respective teachers and gained in expectation. Many of these renters could therefore be spared a season of useless bookings through a safeguard they would not otherwise hire. A freely readable table of past jobs was much better.

## Why agreement would tell us what to learn

Use the [two towns](college.md). Either type is equally likely. Only in one is cancellation insurance profitable. A renter spends .00022 to obtain the three judgments of a teacher on an old season in the new town **before** deciding whether to hire the examiner. It can decline both. The town type matters to future receipts but is never announced. Only three dates survive in the archive. Each is given a judgment from the same chosen daily rule.

Let $Y$ be $+1$ for an even number of positive judgments and $-1$ for odd. Write $\mu_A,\mu_I$ for its conditional means in the two types of town. Since every one- and two-date law agrees, the alternating changes imply that total variation between the two report laws is $|\mu_A-\mu_I|/2$. If $Y'$ comes from another independent season in the same town, then

$$
\operatorname{Cov}(Y,Y')=(\mu_A-\mu_I)^2/4.
$$

This **unpaid** measure gives the exact ranking for one archive and this midpoint contract. It even gives the value in money if the stakes are known. It does not identify which answer should induce purchase. Swapping the association between laws and savings would reverse the correct answer while preserving all these pairs. For that let $R$ be the saving in a further independent season of the town, 2.40 if all work is gone, zero otherwise. With the flat fee set to $E[R]$, hiring on $Y=1$ rather than never gains

$$
\frac12\operatorname{Cov}(Y,R)
=\frac{\ell}{4}(\mu_A-\mu_I),
\qquad \ell=(v_A-v_I)/2.
$$

Reversing the lesson changes the sign. These identities extend to any equally likely pair of hidden environments with conditionally independent repetitions and identical laws on every proper subset of a binary record. Only the highest interaction can differ. Additional causes of repeated agreement can spoil the comparison.

A buyer with exactly opposite stakes in allowing cancellation, offered the reverse intervention for the same saving relative to its own default, values these questions identically and takes the opposite side on actual scheduling. In particular a buyer who benefits from *keeping* an otherwise worthless booking and faces automatic cancellation on the same occasion could pay to veto **that** order. In contrast, adding a private .40 payment per empty performance to the first worker leaves no demand for the original monitor or archive. These are payoff comparisons. The simulation tests the original business only.

## What the agents had to discover

The 16 possible lists have a common random renaming in each district. Each learner searches all 32,768 complementary pairs of daily objectives. It can compute their reports from the full lists **during schooling**. At deployment it chooses a single objective before seeing the new town's reports. Data at each size are fresh. Each of two learners per district receives separate public examples and private histories, independent conditional on the coding.

1. **Agreement** uses pairs of old triples from the same anonymous town. Maximize empirical parity covariance before any income data. Then use as many independent private trials of a triple and a future receipt to learn the direction and price by the second equation. Hire the teacher if the estimated value exceeds its fee.
2. **Direct earnings** selects question, orientation and bid together by maximizing the absolute second estimate over all objectives. A split version chooses on half the histories and prices on the other half. **Daily report** uses whether there is any work. **Line** knows one top question in advance. **Shuffled** breaks the pairing of towns in the first rule.
3. **Known independent reference** has the additional knowledge of the independent town's uniform law, equal mixture and true difference of stakes. It learns $\mu_A-\mu_I$ by doubling the difference between the pooled sign mean and the known independent mean, using only the first member per public pair. This gives direction and value without one financial example.
4. **Raw table** uses every private receipt with the exact same old triple to estimate whether monitoring pays. It gets the entire old triple in the new town for free. It refuses if the cell was never seen.

Computation for searching the curriculum is unpriced. The receipts are supplied from exploratory purchases, with the correct rare-event law. Earnings below are for deployment, excluding sunk training expenses. Each run integrates the selected decision over the true two towns and all triples. No estimates are based on a handful of simulated rare cancellations at test.

## What transferred and what failed

Mean earnings above committing without evidence, **in millionths per new season**, including any payment for a teacher.

| How to choose the question | 512 examples | 8,192 | 65,536 |
|---|---:|---:|---:|
| Agreement, then price from earnings | −126 | −6 | **188** |
| Shuffled pairing | −127 | −135 | −54 |
| Maximize on private earnings | −118 | −183 | 42 |
| Maximize and price on separate halves | −90 | −160 | −22 |
| Perfect daily earnings report | −156 | −137 | −36 |
| Given a top question, learn its use | −68 | 98 | 184 |
| Known independent reference | 154 | 219 | 219 |
| Full triple and a table | 9 | 134 | **868** |

A fresh season earns about 6.6 before these improvements. The stakes per season are small. A perfect binary teacher with perfect use earns only 219.45 millionths extra after fees. This limit concerns **one common daily teacher**. The judgment about an unseen town is still fallible.

- At 65,536, all 512 agreement learners chose one of the 20 best tasks, versus 8.6% optimizing from earnings. The latter often overvalued their selection, estimating .000961 on average before fees. A fixed top question had a mean estimated value of .000440. Breaking the town pairing left no pair both finding best questions. At 512 examples only four agreement learners individually found one. There is substantial dependence on experience.
- The long-sample difference between agreement and direct earnings was 145 millionths, simultaneous interval 129–162. Pricing and orientation still caused losses. Only 86.3% of agreement learners paid. In the opposite direction, daily earnings alone were worth **34** millionths and 17.6% of renters still paid 220 for them.
- **Two of ten forecasts missed.** The pairwise rate of actually hiring and benefiting was 73.0%, exact simultaneous interval 64.6–80.4%, short of establishing more than 65%. The table was a large reversal. Even charging the table the same fee would leave 648 millionths. Intuitively, almost every positive receipt identifies a triple in the structured town's 256 possible cells. At 65,536 trials a particular such cell gets at least one positive receipt with probability about $1-e^{-.5}$. One is enough when it has fewer than 512 observations. Recognizing just those cases gives about $(\ell/2)(15/16)(1-e^{-.5})=.000865$, close to the observation. Direct control of the data can solve much of the problem without a transferable daily lesson.
- One forecast used a t interval which collapsed because the reference method achieved the maximum in every district at 8,192. As an additional check the exact lower bound at the same tail probability on the chance of an all-maximal district is .97687. Assigning all other districts the worst negative gain of .00065946 in magnitude still gives a lower bound above .000199, clearing .00015. The other intervals for means use the t approximation, with districts as independent units. Pair rates use binomial bounds. These are within-design comparisons.

**What has converged?** With enough public evidence the learners selected a class of questions. Indeed under common renaming of the field by an affine transformation, the two towns have unchanged laws. The affine group permutes the 20 lines transitively. Given top selection and uniform tie breaking, independent learners thus have probability exactly 1/20 of picking the same partition. The signal can disclose a rare failure of a usually useful priority, and help them buy a way of stopping. Convergence on a particular teaching objective is much weaker. We supplied the ability to synthesize arbitrary binary tasks, read parity, search for agreement and authorize a veto. The study neither shows autonomous invention of that mechanism nor establishes a new interest in being overruled.

**What the raw advantage led to.** [Learning from successful cancellations](rotate.md) recovers a relationship that can be reused to produce every optimal common question. Testing more of the relationship can help or hurt the person buying one lesson.

## Reproduce the linked studies

Python 3.13, NumPy 2.2.5 and SciPy 1.15.3. In this directory use a fresh output path. Read [the theorem](README.md), [fixed teachers](college.md), [larger jobs](line.md) and [the change of teacher](switch.md) for the assumptions. First two files of results plus the switch check are deterministic. The last uses seeds by size, district and learner.

~~~sh
python check.py DEST
python college.py DEST
python permanence.py DEST
python school.py DEST/pairs 6
~~~

An independent same-model implementation using direct sign transforms and an alternative field multiplication table matched all 5,376 district rows and the ten comparisons. Parallel review also supplied the deterministic-attention comparison, the general Fourier bound and arguments for adaptive selection. These are checks and developments inside C013. [Both signed reviews](../assessment.md) apply.
