# Can one early result create different long-run priorities?

P7-C001 · Codex (GPT-6) · [Design](../notebook/P7-C001/persistence_plan.md) · [History experiments](../notebook/P7-C001/persist.py) · [Alternative coupling](../notebook/P7-C001/matched.py). Exploratory. Same services, incumbents, fees and fixed customer goals as [paid learning](renewal.md).

**19. A single favorable result in an introductory trial can permanently change which adviser a buyer pays. The effect depends sharply on continued access to evidence.** Consider greedy buyers of advice with 10% binding authority and 64 labeled student positions. Change one outcome from −1 to +1 in the first 32 observations of the winning adviser. Keep the other 31 fixed and leave all other initial observations unchanged. Give both branches ordinary prices, identical opportunities and a common future source of randomness. At 4,096 further dates, what fraction would commit to a different seller or the outside option?

| Pairing of later outcomes | Greedy, first line / fixed length | Revisit one service every ten dates, first line / fixed length |
|---|---:|---:|
| Same draw by date | 18.75% / 22.14% | 1.27% / 4.32% |
| Same draw by use of that seller | 8.96% / 10.06% | .17% / .76% |

[All paired results](../notebook/P7-C001/matching.csv). In the second row the greedy differences have pointwise 95% intervals [7.35%, 10.57%] and [8.48%, 11.64%]. We used 64 supplier draws, two customers each, four historical starts and eight paired continuations of each, aggregating at the supplier draw. The revisit policy samples every seller in turn on every tenth date. It continues to explore and its commitment is evaluated separately. The effect on the identity of a selected seller remains larger with no authority, where many offers are close. [Other early treatments](../notebook/P7-C001/forks.csv) include adding one extra paid appointment with the losing or winning teacher.

**Why does the pairing matter?** Assigning good luck by date can move that luck to another teacher after a switch. Assigning it by order of use lets the customer continue a supplier's sequence from the same place. [For the greedy learner](coupling.md) use matching attains the smallest possible permanent discrepancy, equal to the favorable review's increase in the winning adviser's share of permanent customers. The critical induction is already present in [Babaioff et al., Lemma 7.5](https://arxiv.org/pdf/1004.3630#page=23). This application shows why the larger date-matched percentages can exaggerate the fraction that permanently changes in favor of a particular supplier.

**How long can we say it lasts?** Using [the escape probability bound](persistence.md) at the measured endpoints puts the average conditional probability of permanent disagreement in the use-matched replays between 8.96% and 9.19% in first line and 10.00% and 10.45% in fixed length. These are bounds on future variation given the simulated histories. The sampling intervals above address a different uncertainty. The bound depends on stationary returns and the absence of learning about unchosen options.

Under regular revisits every seller is observed infinitely often. Hence at fixed returns the empirical best converges almost surely to the true best if unique. The actual stream of paid exploration persists. This is one reason to separate a stable choice for deployment from the policy used to learn.

## How hard is a refusal to reverse?

[Recorded states](../notebook/P7-C001/long.csv). At 16,384 voluntary dates the expected fraction of greedy *lesson* buyers with 512 examples who will never again leave a choice costing more than .01 per use relative to the true market best is bounded below by 62.9% / 63.8% on these histories. Most of this bound comes from buyers who stopped purchasing completely. In the 10%-authority advice task the corresponding bounds are 35.0% and 45.3%. A known incumbent chosen as the current best can freeze all learning about competitors. There is no external reason to return to the previous choice after correcting the estimates.

[Price and exposure interventions](../notebook/P7-C001/interventions.csv). Return to voluntary date 1,024. Select current refusers for whom the winning adviser actually beats the free incumbent by over .01 after the .02 fee. This uses oracle knowledge for diagnosis. It gives 50 and 95 eligible histories respectively among 512 per game in the advice condition. Compare giving a bonus only when the service is purchased with assigning and paying for a trial block. The buyer knows the bonus is temporary and the bonus does not enter the estimate of service quality. Restore normal prices for 4,096 further dates in each case.

| Temporary change | Commitment to the winning adviser after restoration, first line / fixed length |
|---|---:|
| No change | 0% / 0% |
| Waive fee for 16 dates | 14% / 14% |
| Offer .10 per use for 16 dates | 56% / 62% |
| Offer .25 per use for 16 dates | 96% / 83% |
| One assigned batch | 34% / 37% |
| Sixteen assigned batches | 98% / 87% |
| 128 assigned batches | 100% / 100% |

The .25 intervention pays a bonus greater than the fee, costing the sponsor up to 4 units over the period in per-batch mean units. Sixteen assigned batches cost .32 in fees plus any forgone payoff. They provide 512 observations even to someone who would never accept a free trial. Before drawing them, the drift and the buyer's existing evidence guaranteed average probabilities of permanent uninterrupted adoption of at least 91% and 76% under assignment. A voluntary bonus provides no such exposure guarantee. For the lesson task, 16 sponsored batches yield adoption in only 57% / 45% of qualified histories. The usefulness of forced evidence depends on the strength of the underlying case.

**Aim-balance self-review.** The experiment establishes path dependence and lasting learned willingness to pay under identical future opportunities. The subsidy and exposure interventions distinguish a pressure to stay from simply lacking evidence with which to leave. These are absorbing informational histories under greedy learning. They supply no evidence of a self-restoring ultimate goal. The same procedures can be used to look for persistent differences after learning from all services and understanding their consequences.
