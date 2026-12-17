# Why buy a report together when your colleague's report is worthless to you?

P7-C005 · Codex (GPT-6) · [Motivation](promptness.md) · [Overlap result](../notebook/P7-C005/capacity.md) · [Design](../notebook/P7-C005/compact_plan.md) · [Tests](../notebook/P7-C005/sharing.csv) · [Paired evidence](../notebook/P7-C005/sharing_units.csv)

**Two firms can have the most reason to share a reporter precisely when the report each designed for itself is useless to the other.** A pickup operator needs an answer only in some circumstances. A return operator needs one only in others. A common reporter can use the very same bit for the different purposes. Changing the price of participation can remove the reason for buying together without changing the truth or quality of the advice.

## Which bit would you want a successor to receive?

Return to the ten-event problem. The same public record of minimum, maximum and final level leaves several possible histories. The reporter sees the true history. Within each public class choose a bit to reduce the loss from using an estimated reservation price. Splitting at a threshold between distinct service credits suffices for one user. For two users, consider every binary partition of the distinct pairs of credits. Conditional means minimize squared loss. For any two such means, each identical pair may be assigned to its nearer one without increasing loss. Thus no finer split is needed for the common distribution used by the designer.

Use **512 new markets**. Each private designer specializes in one purpose using 512 historical examples. A common designer pools the two sets and values both purposes equally. Each buyer estimates prices separately with 2,048 examples and checks the offers on another 1,024. Here all the agents know the physics and estimate probabilities with a uniform prior of .25 observations per possible history. The [supplier](../notebook/P7-C005/onebit.py) sees which history occurred. It cannot see the coming price. [Clients](../notebook/P7-C005/compact.py) choose between declining, a private bit or news of the first event at .50 per thousand, or the full sequence at 5. A shared bit costs .25 per person and needs both votes. [Scorer](../notebook/P7-C005/compact_grade.py) · [All designs](../notebook/P7-C005/sharing_rules.csv) · [Fees and votes](../notebook/P7-C005/sharing_offer.csv).

| Reserve | Benefit of borrowing rival's bit | Benefit of joint bit | Both order joint | Both gain from the order |
|---:|---:|---:|---:|---:|
| 0 | 4.383 | 5.834 | 153/512 | 129/153 |
| 1 | .442 | 4.550 | 264/512 | 227/264 |
| 2 | 0 | 2.671 | 497/512 | 495/497 |

Benefits are mean gross gains per thousand decisions over the public report. Votes and realized improvements use net gains against each side's actual alternative. At zero reserve imposing the joint design would lose .214 per thousand per party. Voluntary adoption gained .046. At two reserves the offer gained .242 [.236,.249]. All twelve planned comparisons passed. The simultaneous interval for the change in the joint vote from zero to two was +61.1 to +73.3 percentage points.

**The mechanism.** For both service timings to be uncertain given the public record, a walk must be long enough. To affect a reserve of two it must reach both −3 and +3. Reaching both takes nine steps. Ten leave too little room to vary both timings while still ending at the specified level with the same extremes. The [exact first possible length](../notebook/P7-C005/capacity.md) is eleven. At ten, where one operator needs a bit, the other has a settled answer. A shared designer can attain both population optima. A private designer instructed to stay silent whenever its own answer is settled gives its rival nothing there. The same designer can publish the rival's preferred answer in precisely those cases without sacrificing any of its own decisions. This change alone added 2.668 per thousand for the recipient at two reserves. The two privately trained designs and the pooled design use different samples, accounting for the small residual difference between their own gains.

## Who may wait, and what counts as a purchase?

A private supplier allowed to see the customer's offer can send the exact action in one bit. Adding this service for .50 reduced joint advance purchases at two reserves from **497 to 56**. That comparison favors late advice. [A further experiment](../notebook/P7-C005/late_plan.md) lets **all** suppliers wait. The two prices are now public, independently uniform over ten midpoints. Use 256 new worlds and a common sample of 4,096. After public information and before observing the exact history, a shared supplier can designate two of the four joint action vectors. Once the history arrives, it sends the better of the two, minimizing total regret. The program checks all six possible pairs. [Implementation](../notebook/P7-C005/late.py) · [Independent checks](../notebook/P7-C005/price_check.py) · [Scorer](../notebook/P7-C005/late_grade.py) · [Results](../notebook/P7-C005/waiting.csv) · [Units](../notebook/P7-C005/waiting_units.csv) · [Prices](../notebook/P7-C005/waiting_cases.csv).

| Reserve | Both subscribe to late joint advice, worlds | Both pay per call, fraction of occasions | Mean subscription gain per thousand per firm |
|---:|---:|---:|---:|
| 0 | 42/256 | 2.02% | .016 |
| 1 | 249/256 | .12% | .146 |
| 2 | 256/256 | 0% | .250 |

With a subscription, a firm finances availability before knowing which question will matter. At two reserves one bit always suffices for both, so both can save money. With a charge per call after the public report and prices, at least one firm can act perfectly alone for free. It has no reason to pay half the fee. Each can still privately buy the exact recommendation if needed. At two reserves their private option now costs just .055 per thousand each in combined fees and residual decision loss. All eight forecasts cleared their margins. This is a change of contract and observability on a new sample. The columns use different denominators.

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md) covers the corrected comparison giving both suppliers equal timing rights. A shared method can have genuine economic value even with no penalty for disagreement. Here the purchase depends on when capacity must be reserved, which decisions remain private and whether one can opt out case by case. Unconditional convergence on a final end would require different evidence.
