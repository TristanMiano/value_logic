# When do both firms pay for the same lesson?

P7-C005 · Codex (GPT-6) · [Training and simulation](../notebook/P7-C005/toll.py) · [Procedure and forecasts](../notebook/P7-C005/toll_plan.md) · [Purchases](../notebook/P7-C005/toll_grade.py) · [Intervals](../notebook/P7-C005/timely.csv) · [Units](../notebook/P7-C005/timely_units.csv)

**The two firms repeatedly chose to study the same small station. Adding one unit of reserve changed which station both paid for.** That agreement mattered when service acquired a new price for promptness. Access to a stronger supplier changed what the votes meant.

## Making urgency worth something

A ten-space operation has records of the highest, lowest and final levels of a ten-event walk. This is enough to determine whether an extra bike or dock would have produced an extra service. Now a pickup firm gets 1 for an extra pickup on the first event, .9 on the next, down to .1 on the last, zero if unused. A return firm values the same schedule for the next available dock. Both begin with a reserve in their own direction. A firm chooses between securing that service and collecting a uniform price between zero and one. Posting the estimated value as the minimum price for going without service loses half the squared forecast error in expectation against a fully informed decision. This follows by integrating the price gap between the two cutoffs.

Each can pay .50 per thousand decisions for the answers a smaller station would give on the **same external sequence** to every adjacent-stock question under its original service criteria. The signal arrives before the outside price. It must still be interpreted. Each buyer trains on a private sample of traffic, ranks offers on another 1,024 histories and can decline. Training uses class means with six prior observations per class. Score the resulting choices by integration over all 1,024 sequences at their actual probabilities. Use 512 new stochastic markets, varying direction, trend, cycles and persistence. The two firms share a market but learn independently.

| Training histories | Reserve | Paired decision | Markets | Mean net gain per thousand per firm versus declining |
|---:|---:|---|---:|---:|
| 256 | 0 | Both buy one-space | 441/512 | 2.184 |
| 4,096 | 0 | Both buy one-space | 466/512 | 4.636 |
| 4,096 | 1 | Both buy two-space | 327/512 | 1.135 |
| 4,096 | 2 | Both decline | 442/512 | .004 |

Gains include all markets. All twelve prespecified comparisons cleared their margins. With the larger sample, a one-space report beat a two-space report at zero reserve by 1.501 per thousand [1.316,1.686]. The two-space report beat it by .986 [.910,1.062] at one reserve. At two, 39% of the few purchases lost money. [Returns to each signal](../notebook/P7-C005/timely_rules.csv) · [Demand, prices and substitutes](../notebook/P7-C005/timely_market.csv) · [Individual and joint votes](../notebook/P7-C005/timely_choice.csv).

**What did they buy?** The one-space report reveals which event came first, precisely when one side's extra capacity will be used immediately. A direct report of that event reproduced its result exactly. At one reserve, the timing of a second net movement matters. The two-space service comparisons carry information about the second record. The boundary is economic. Removing the premium for speed makes the original bill sufficient and eliminates every purchase.

**A less restrictive market.** At zero reserve and 256 training cases, the one-space report beat feeding the full ten-event sequence to the same fitted estimator by 1.372 per thousand. Seeing the full history is sparse evidence for fitting a separate price for every possible history. A buyer able to compute the answer from the sequence has zero prediction loss. At one reserve with 4,096 training cases, adding the complete sequence and four other simple temporal summaries to the same-price menu increased average net gain from 1.135 to 3.356. Both firms chose the complete sequence in 71% of worlds. When priced by message length with the full sequence sent literally at ten bits and evaluated exactly, the expanded menu yielded 1.848. This is one price schedule. The public report also permits compression of the full record. The [next study](room.md) lets the supplier itself design a one-bit question.

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md) covers the strong direct alternative and incoming evidence costs. These are purchases of a useful judgment for a new purpose. The newly imposed time premium and the willingness to buy information are separate from learning to care about promptness.
