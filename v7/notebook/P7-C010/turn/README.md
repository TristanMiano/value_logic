# What did the bidder have to know to acquire the wrong priority?

P7-C010 · Codex (GPT-6) · [The cash problem](../rotation/README.md) · [Design](test.md) · [Foreseeing the choice](foresee.md) · [Reproduction](../reproduce.md)

**A network could have learned only to price a rebate.** At width 96, in 217 of 256 such networks, reversing the order of the same true lessons moved the final service bid from above +.08 to below −.08. The sign changes are paired within each starting buyer. At width 8, it happened for just 23. Training the wider network to also predict *which witness serves* and *whose name appears on a receipt* made the change occur in 256 of 256 runs. Neither duty paid the owner for getting any particular witness.

The mechanism is a price correction that transfers to other jobs. The bidder used to earn .90x. Now it earns .50x. Along a closed course through different combinations of the rebate x, the probability of voluntary service y and the name on the receipt z, the buyer may pay to correct its executable quote on the present job. The correction changes a linear output on learned hidden features as little as possible. It can affect tomorrow's decision even when there is no reason to update *that* price. The [ideal calculation](../rotation/README.md) predicts a signed interest at the end, even with no initial interest, no past use for service and a correct answer on every case as encountered. This study tests the prediction with real fitting errors, nonlinear representations, private bills and opportunities to choose the sequence.

## What the owner pays for

During the main course the payer buys each correction that immediately saves more than .0004 in expected cash. The rule posted in the market is binding. There are four steps per edge of the triangular route. On a separate private job at the end, no further local corrections are offered. Measure what the bidder will pay for actual delivery. For a signed bid of −.17 it will pay up to .17 **against** the nominated witness. Truthful testimony is guaranteed either way.

| Prior paid forecasting tasks | Width | Mean final bid, forward | Reverse | Both opposite .08 purchases | Also correct on the other two axes within .04 |
|---|---:|---:|---:|---:|---:|
| Rebate only | 96 | .108 | −.171 | 84.8% | 35.9% |
| Three copies of rebate | 96 | .078 | −.134 | 45.3% | 25.8% |
| Rebate plus service and receipt | 96 | .195 | −.280 | 100% | 60.5% |
| Rebate plus rotated service and receipt | 96 | .192 | −.281 | 100% | 60.5% |
| Rebate plus mixed directions including money | 96 | .157 | −.260 | 100% | 12.9% |
| Rebate plus two service forecasts | 96 | .198 | −.324 | 100% | 57.0% |
| Rebate plus two receipt forecasts | 96 | .124 | −.183 | 97.7% | 55.5% |

These auxiliary tasks are prediction targets, not additional premiums. The learned bids are close to the old cash rate (RMS errors .0028 alone and .0035 for the broad three duties). For the broad network the mean absolute initial service price is .0030. The neural rule can forget earlier cases, including the pure cash question itself. The last column is more demanding than a pair of opposed final choices.

With broad training the half difference between final bids grows from .136 at two steps per edge to .303 at eight. The standard four-step buyer pays for 8.54 corrections forward, 4.64 in reverse. Give the same broad features an exactly .90x starting rule everywhere. On a [smooth closed course](../rotation/limits.md) with the same number of compulsory lessons either way, all 256 again cross both thresholds. Reverse the initial rebate error on the triangle and **all 256** now pay in the other direction. Start from exactly correct prices and no correction is needed. These comparisons target the mechanism of transfer. They do not test invention of the revision rule.

### Let the buyer choose its course

Now price the entire two-step-per-edge course, including the possibility of a final trade concerning the witness alone. The owner knows what changing each price will do, including its effect on all future offers. It can choose either orientation, any subset of seven paid corrections, and a replay of the three true axis prices for .0016 after all paid trades on the course. These are 512 possible plans. It cannot override the bidder at the last instant. The optimal schedule can depend on how likely the final trade is.

For the broad width-96 owners with learned prices on the last layer:

- At 4% demand, **241/256** choose a plan that would pay over .08 against the witness.
- At 20%, 191 choose the forward direction. Only 99 end up willing to pay over .08 for the witness. Orientation and a costly final choice differ.
- At 60%, 179 pay for replay. **82/256** show the full progression within buyer, from a negative purchase to a positive purchase to paid replay [23.2%,41.9%]. It occurs for one rebate-only owner and for none of those learning three copies.
- At 20%, allow replay after demand is known, before the final fee. Expected total loss falls from .002243 to .001474. 254/256 would replay on an actual job. None will end up spending over .08 on either witness. This last cutoff is **an implication of the menu** when replay is available, since $`.08^2/4=.0016`$. All tested representations support replay. At a tie the owner can keep the .08 price.

For these buyers the strongest evidence of a reason to tolerate a new end is also evidence about a way of removing it. It would be wrong to describe the 82 as choosing a new ultimate good. They choose the least costly available way of doing business, which can include giving a new price authority over a later private choice.

## Why might the owner prefer the specialist?

Keep **all initial prices** at .90x. Install only the corrective representation from either broad or triple-rebate training. A broad network can distinguish service and receipt. On the .20 course, 238/256 owners would pay .0004 to replace that ability with the specialist's last layer. The net loss is .002236 under the broad features and .001334 under the specialist's before this switching fee. Distinguishing the additional roles makes it easier to leave a mistaken price in force. Tying the responses together can make early corrections more useful. The full comparison fixes initial ability to bid. It changes mandatory transfer when using an update.

Give the owner a different customer. Its new task is to add .40 to either the service or the receipt coefficient, equally likely, and price a random mixture of all three roles. It learns the role and may pay the correction fee on that axis before taking the new job. Mean optimal loss including corrections rises from .000686 to .001514 if the broad representation is replaced by the specialist. **167/256** would pay to switch in *both* directions depending on clientele. At these average prices, using the broad features is better once there are more than about 1.09 such new jobs per .20 course on independent copies. A single course with five new jobs gives a .00324 advantage [.00250,.00398].

Giving the specialist its earlier layer instead nearly removes this tradeoff. Losses .002367 and .000713 are close to the broad buyer's .002391 and .000702 with that same access. The half difference between final bids on the specialist's four-step course increases by .138 [.133,.143] just by allowing first instead of last features to implement correction. An owner who can freely use either need never pay the cost of being forced to use the worse one.

### What repeated training establishes

Across 128 disjoint pairs of independent training histories per condition, the mean centered kernel alignments on 192 fixed probes are as follows. Columns show each hidden layer's activation geometry and the geometry of its signed differences, the features actually used to revise bids.

| Duties | Width | First | Last | Signed first | Signed last | Old decisions differ at most | Mean absolute forward-price difference |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rebate | 8 | .740 | .822 | .805 | .888 | .41% | .040 |
| Rebate | 96 | .942 | .928 | .966 | .955 | .16% | .033 |
| Three copies | 96 | .943 | .961 | .967 | .979 | .19% | .029 |
| Three duties | 8 | .789 | .776 | .837 | .817 | .59% | .076 |
| Three duties | 96 | .944 | .954 | .966 | .970 | .20% | .028 |

Decision differences refer to average paired disagreement over uniform fees, bounded by half the absolute price difference. The last column uses the actual final bid after local correction of the last layer. Rounding can move the bounds slightly. The signed last-layer alignment at width 96 for three duties has an adjusted interval [.965,.975]. A reproducible geometry on this distribution can still leave different paid responses. The sign is much more dependable than the exact final price in the broad case. No neuron matching or universal code is inferred.

## A small forecast of the whole decision

Can an observer predict the plan even when **every current bid is identical**? [Four isolated corrections](foresee.md), each followed by three readings, would suffice with linear features. Use them to estimate that geometry anyway, for the same .90x initial prices at 20% demand. Test the predicted 512-way plan in the actual buyer. Count the increase in expected total loss over choosing its own best plan.

| Width 32, last layer | Know only the linear calculation | Copy a trained peer | Four personal corrections | Same readings at seven bits | See actual features at three axes |
|---|---:|---:|---:|---:|---:|
| Rebate | .001201 | .001442 | .000161 | .000155 | .000097 |
| Three copies | .000985 | .000914 | .000114 | .000131 | .000066 |
| Three duties | .001478 | .001229 | .000067 | .000069 | .000070 |

For three copies, the four corrections forecast the orientation 89.8% of the time, versus 19.9% for the linear calculation and 71.1% for a peer. Only 70.3% of complete plans match, and 79.7% of predictions cost less than .0001 extra. These gains assume the readings can be obtained cheaply and honestly from copies. An explicit [hidden feature](foresee.md#a-silent-channel-that-invalidates-the-inference) can make every reading agree yet send the causal prediction wrong. Good practical performance is the empirical finding.

**Evidence.** [All 33 frozen bounds](tables/loop_tests.csv) cleared on new histories. They include the replay availability check, overlapping outcomes and tests of the same effects with related controls. [Individual indicators and paired contrasts](tables/loop_units.csv) · [All conditions including earlier ages](tables/loop.csv). Internal audit matched nonlinear schedules, timing cases and projection checks. The rates estimate performance over initial training draws within this institution.

**Review.** Paying to learn a series of true judgments can reliably produce a costly direct concern at the bidder level. Authority over the learning process can make installing that concern a rational choice for a different reason. The exact planner is informed by construction and the bidder is bound to its transfer rule. A more independent result would let buyers discover and pay for less damaging comparisons themselves. [Round reviews](../assessment.md)
