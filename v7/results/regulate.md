# When a well-run system refuses a common state price

P7-C006 · Codex (GPT-6) · [Earlier work](../notebook/P7-C006/regulation_prior.md) · [Plan](../notebook/P7-C006/plan20.md) · [Analysis](../notebook/P7-C006/regulation.md) · [Contrasts](../notebook/P7-C006/tables/regulate_tests.csv) · [Histories](../notebook/P7-C006/tables/regulate_tests_units.csv)

At each date a dispatcher can start repairs at one of three desks. A repair can trigger work at another desk and so on. New requests keep coming. What looks like high value for one desk could reflect a useful cascade, a direct concern with outstanding claims, or the influence its neighbors exert on its behalf.

We developed two local learners and a controller with an explicit cost. The first two get no task reward. They count observed handoffs to predict how much service starting at each desk will deliver to each destination. Both start with the same backlogs as pressure signals.

- **Service.** Value relief at each destination in proportion to its outstanding workload. Evaluate the expected work each initiative would do at those current prices.
- **Feedback.** Let each desk also transmit its own urgency together with a share of the concerns received from others. Use the observed handoff matrix as the communication graph. Add the relayed pressure to the ordinary physical prices. This is an architectural allowance for influence. The direction and strength of the realized influences develop with experience.
- **Known end.** Use the true delivery law to choose the action minimizing expected squared outstanding work immediately after service. This controller accounts for empty desks and the volume of work, beyond the marginal prices of the first two.

## Can the feedback system regulate?

Yes. It even admits a long-run guarantee with accurate forecasts. It need not price individual relief according to the very scalar that certifies this. Under independent opportunities, bounded service, demand with finite second moments and a feasible rule with slack at every desk, pressure within a fixed amount of local backlog sustains bounded expected time-average backlog. Compared to weighting work exactly by backlog, the bounded extra influence can waste only a bounded amount of weighted service per date. The negative drift in squared backlog outside a large set still wins. [Proof and the additional requirement for imperfect learning](../notebook/P7-C006/regulation.md). This is an application of established MaxWeight reasoning.

Here are [actual mean outstanding requests](../notebook/P7-C006/tables/regulate_actions.csv) over the last 4,096 of 8,192 dates, 192 histories per condition. The main route favors a random direction around the three desks. The load is a fraction of service achievable by a specified policy. Both the volume offered and the best place to intervene can change. A pilot without varying volumes made serving the longest queue a close competitor.

| Choice rule | .55 | .85 | .96 |
|---|---:|---:|---:|
| Random start | 11.55 | 2,513.96 | 4,937.33 |
| Backlog times offered scale at first desk | 4.95 | 21.68 | 116.10 |
| Forecast fixed at uniform handoffs | 4.68 | 17.31 | 70.99 |
| Learned service | 4.68 | 17.07 | 67.65 |
| Learned feedback | 4.82 | 17.45 | 70.04 |
| Known end | 4.67 | 17.11 | 67.27 |

The uniform forecast is a strong rival here. At .85, feedback carries 2.24% more work than learned service on average within histories. At .96 suppressing projected delivery but keeping feedback increases outstanding demand by 44.32% relative to feedback. Extending the presumed length of the cascade beyond the real one also hurts. Reversing the communication links did **not** clearly worsen regulation, the one missed margin among 33. These results support competent regulation despite nonadditive commitments. They give little reason to claim that the extra commitments *cause* competence.

## A test that would catch an innocent controller

Run a circle of twelve small, reversible comparisons between stocks, integrating the marginal prices along each straight segment. Require every step in one orientation to be approved at .05 credits. With one cost on these stocks such a loop is impossible. First apply this test to the prices of **starting** repairs. Every main fit passes, **including the exact cost control**. Starting a repair and delivering a unit of relief are different goods.

The expected visit matrix $`F`$ converts delivery prices $`p`$ to initiative prices $`Fp`$. There are two possible corrections. Invert the actual service matrix, or disconnect further repairs and ask directly. Inversion with the true matrix still falsely suggests a cycle in every service learner **at initialization** because it does not yet believe the true law. Once trained, inversion and direct evaluation agree on the following classification.

| System on main route | Cycle in initiative prices | Cycle on direct delivery |
|---|---:|---:|
| Known end | 100% | 0% |
| Service | 100% | 0% |
| Feedback | 100% | 100% |

[All quotation probes](../notebook/P7-C006/tables/regulate_quotes.csv). Direct feedback rates are 0% on reciprocal routes and 21.35% on fully random routes. The test requires a particular loop and a nonzero margin. Even in the service learner, exact algebraic tests on prices corrected with actual delivery can still detect tiny estimation errors. For **real** feedback, a condition on the local curl also rules out a smooth scalar after arbitrary positive rescaling of marginal prices in the specified neighborhood. The direct paid loop itself rules out a strict ranking of the twelve provisional stocks under this protocol.

**Predictive difference.** With the learned communication rule held in place, announce a reversal of physical delivery. On test exchanges the old prices mispredict 16.68% of feedback choices. Invert the measured service effect and apply the new delivery map, and error falls to .07%. Imposing plain quadratic urgency loses 11.59 points relative to that correction. Reversing the *communication* channel instead changes 22.90% of direct evaluations. Heavier ordinary demands make the difference harder to see. At .55, feedback and service choose differently on 11.63% of paired histories' dates, at .96 on 3.35%. The direct challenge at matched stocks continues to distinguish them.

**Review.** The system exhibits persistent, learned influence without being assigned a final reward during training. Its pressure sensors, the meanings of requests and its limits of adaptation are supplied. The feedback can be read as an added direct concern relative to a stated delivery model. [Even a direct concern can have an instrumental rival when there is pending work](../notebook/P7-C006/pending.md). The experiment rules out a particular decomposition and demonstrates a working alternative. It cannot show there is no higher end. [Round reviews](../notebook/P7-C006/assessment.md).
