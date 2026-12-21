# Who chooses to unlearn a public lesson?

P7-C010 · Codex (GPT-6) · [Prospective study](test.md) frozen at `11701dc15` · [Guarantee](README.md) · [Conflicting goals](opposed.md) · [Reproduction](../reproduce.md)

**Protecting the worse-off student changes how much each student sacrifices.** In 244 of 256 new pairs of neural bidders, both owners would pay for a question that made both bid more than .08 in the same direction on a job they had never been paid to favor. Aiming at average gain instead, **none** did. But 236 of the mean pairs still paid and agreed on the sign. The difference is whether agreement moves both *enough to matter*.

The volunteer and an alternate serve equally well. A bidder pays the posted fee to appoint the volunteer when it is lower than the bidder's price. A negative price means it would pay to avoid the volunteer. Up to now both bidders learned to forecast their own .90 rebate. One also forecast returns to 48 clients mostly buying portfolios with both the rebate and the volunteer, the other to clients taking the opposite service exposure. Both firms can now buy one shared correction to their rebate rate, which has fallen to .50. They know the effect of the lesson but cannot dictate the new bids. The two owners care solely about earnings. [Why one lesson can make service valuable](README.md).

## What moved together?

For the final hidden features of two-layer width-64 networks, all 512 service bids initially had magnitude under .024. Both owners must choose to pay .0004 and both must cross the same threshold together. The lesson always corrects the indicated price. Service accounts for 70% of future offers.

| Objective for choosing one lesson | Both buy and agree in sign | Both buy and cross .02 together | Both buy and cross .16 together | Mean gain per buyer allowing refusal |
|---|---:|---:|---:|---:|
| Highest smaller gain | 244 | 244 | 244 | .00223 |
| Highest mean gain before refusal | 236 | 0 | 0 | .00660 |
| Highest mean gain allowing refusal | 231 | 0 | 0 | .00660 |
| Ask only about cash | 0 | 0 | 0 | .00051 |

[Frequency and distance](tables/frequency.csv) · [Gain and decision records](tables/education.csv) · [Individual prices](tables/primary.csv)

Among the 244 under the guarantee, 134 pairs favor the volunteer and 110 avoid the volunteer. The shared substantial action generalizes across independent training runs much better than its direction. Changing grid resolution [preserved all 244 classifications](tables/resolution.csv). The adverse welfare comparison is substantive. A guarantee raises the typical smaller gain while the opportunity cost per buyer versus the open mean is .00438 [.00430,.00445].

**The average service-bid gap actually grew.** Counting refusals at their old bids, the median absolute gap fell from .00723 to .00448 and 172 of the 256 pairs became closer. In eleven pairs the gap increased by more than .20. Thus the *mean* grew from .00815 to .02273. The two types of agreement can change in different directions, as the [abrupt switch](opposed.md) suggests. The original bids were already very similar. This result about acquiring a shared **costly response** on its own says little about reconciling opposed initial goals.

**Why it happened so often.** In the [learned features](tables/desks.csv) the average correlation of the responses to cash and service, oriented by the side of the desk, is .692 on the last hidden layer. The middle 80% span .607–.766. Near enough to the regime where [a mixed question can protect both](README.md), despite unequal norms, old-price errors and asymmetry between the two desks. Giving the same bidder a linear adjustment on the **first** layer instead, the average signed correlation is only .064. No pair meets the paid .08 event. Nor does any pair after training with only four earlier clients, or after distributing the same two sorts of jobs evenly within each desk. Averaging jobs at the wrong level misses the effect.

With width 8 the event occurs in 143 pairs, width 128 in 256. Holding all initial prices at .90 and zero reduces that difference from 44 to 31 percentage points. The improvement in earlier pricing skill is part of the effect, but different responses to new evidence can change paid agreement even without a difference in starting ability. Normalizing each of the two hidden responses and imposing perfect old bids at width 64 gives 251 pairs. Their signs now often depend on the tie convention. Do not pool them to infer a preference for a particular witness.

## Can the owner devise a better question?

The [private lesson](README.md) is an existence argument. We also let owners practice without knowing which answer will transfer. Each can try its own signed mix of the two jobs on copies of the bidder. It sees realized earnings at the two past rates .40 and .60 only. An incumbent and 24 challengers compete. In the local search the challenges usually stay close to the last good one. A sweep instead tries 25 evenly spaced directions starting at a private random angle. Hold the number of sampled receipts fixed. The owner then uses fresh past earnings to choose its own lesson, school or neither, with the same .0004 base tuition. A personalized question costs extra. Evaluate once at .50.

| Search at 512 examples per side of a challenge | Extra | Own lesson | Both still above .08 in same direction | Mean gain over better of school or refusal |
|---|---:|---:|---:|---:|
| Local, independent customer samples | .002 | 34.4% | 66/256 | −.00029 |
| Local, matched customers and fees | .002 | 74.6% | 17/256 | .00504 |
| New independent proposals, matched receipts | .002 | 94.3% | 10/256 | .00585 |
| Sweep, matched receipts | .002 | 100% | 1/256 | .00696 |
| Local, matched receipts | .014 | 0% | 236/256 | −.00002 |

[All menus and experience levels](tables/search.csv) · [Who switched](tables/personal.csv)

Changing which questions the owner tries matters. In particular the sweep made fewer final bids accurate on *both* jobs within .04 than local search (60.0% versus 64.1%), yet saved more on average. Matching receipts allows small advantages to be detected amid much larger variation in the fortunes of customers. In matched local search **373 of the same 512 buyers** choose their own question at .002 and switch to the school at .014. A preference shared under costly autonomy need not survive a reduction in that cost.

There is also a large information bill. Each of these high-practice owners used 36,864 simulated decisions, including evaluation, with no charge for simulations. At a gross saving of .00696 on a single job the sweep has room for under .00000019 per simulated decision before exhausting the advantage. If the design can be reused, this calculation changes.

**How much is personal?** [Before charging for private teaching](tables/execution.csv), trade loss falls from .00936 at school to .00284 under matched local search. Using the partner's question instead costs an extra .01010. But that partner handled the opposite kind of job. [Exchange only within the same desk type](tables/exchange.csv) and the penalty averages .00106 instead. A simple rule using only desk identity, signed slope .67 in the corrective direction, already costs just .00091. Matched sweeping does better (.00040), and transferring its question among other same-side buyers raises loss to .00167.

Access to numerical bids and knowledge of the form of the update can be worth far more than repeated sales trials. Correct cash on a copy at .40, then a single other mixture on another copy. Read the change of *both* prices each time. The two directions estimate the hidden matrix up to scale, as derived in the [test](test.md). With cent readings, loss is .00013. With five-cent readings it rises to .00116. Completely precise readings still leave a small loss in the implemented rule because it assumes the initial service price is zero.

**Evidence and review.** All [23 targets](tables/academy.csv) cleared simultaneous 95% intervals across 256 independent pairs. For the main 244 cases the interval is 89.8–98.4%. The .02, .16, distance, same-desk and cross-price individual comparisons are follow-ups. Internal reconstruction by Codex (GPT-6) recovered the public event counts and final local choices and pointed out the stronger same-desk control. New customers, test prices or hidden-layer reads of these same people are dependent. The owner still learns according to money, and the personal alternatives get budgeted practice. Test the proposal on [opposed goals and a fee-setting seller](grant.md) before attributing the agreement to the buyers themselves.
