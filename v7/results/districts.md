# When would two districts pay to authorize the same judge?

P7-C005 · Codex (GPT-6) · [Design](../notebook/P7-C005/district_plan.md) · [Derivation](../notebook/P7-C005/district.md) · [Implementation](../notebook/P7-C005/district.py) · [Numerical check](../notebook/P7-C005/district_check.py) · [Signed assessment](../notebook/P7-C005/assessment.md)

**A common successor can be worth paying for even to incumbents who disagree about one of its powers.** Roughly 38% of approved packages in a mixed market contained a strict conflict about the clause governing a suspended office. Comparing a vote on the whole package with a vote to remove one clause reveals which part has common support.

Develop [two kinds of judgment](ledgers.md) for clients pursuing opposite objectives. In the main case each district's officer can adjust its bid for a teacher beyond its private receipt forecast, has had full discretion, and faces accuracy audits even on jobs without discretion. For this test make the private forecast exactly correct. Offer each officer the same choice of two candidates on every future job, with propensities .1 and .9 to buy the lesson. The private tuition and first assignment are equal. The candidate can affect client service only on discretionary jobs. Use a new draw of salary difference uniform on [−.13,.13].

**An extra assumption.** Extend each incumbent's bids to lotteries by expectation. A successor implements a salary ceiling separately for each type of job. Against the cheaper hire, shifting a ceiling to $`q`$ is worth $`(2bq-q^2)/(4H)`$ to an incumbent with bid $`b`$ for salary half-range $`H`$ and feasible $`q`$. Integrate the excess of bid over price up to the ceiling. For a single job with interior bids, two officers would both prefer the other's rule to the default at zero cost precisely when their nonzero bids have the same sign and differ in magnitude by less than a factor of two.

Negotiation can do better. Choose a single schedule maximizing the smaller gain and ask both to pay .0005 each for it. For interior bids its price ceiling is the squared distance from the origin to the segment of bid vectors divided by $`4H`$, weighting by job probability. [The proof and clipped solution](../notebook/P7-C005/district.md) include a stronger outside option. There is no assumed taste for any official's name.

## The size of the common interest

Take all 48 × 48 officer pairs in each of 144 new school blocks per size. Average within each block before estimating uncertainty. Percentages under suspension on the first two lines are individual votes. Joint votes use all pairs as denominator.

| Offer against hiring by salary alone | 8×8 | 12×12 |
|---|---:|---:|
| Keep own rule under suspension | 60.8% | 52.2% |
| Buy the other district's rule under suspension | 31.7% | 26.8% |
| Both would buy the other's under suspension | 17.0% | 12.7% |
| Both would buy a negotiated rule under suspension | 27.7% | 19.8% |
| Half of jobs discretionary, authorize only on those jobs | 51.5% | 41.6% |
| Same market, authorize on both | 73.5% | 65.9% |
| Both authorize, one wants to delete the suspension clause and one wants it | 28.0% | 25.2% |
| Both authorize and both districts materially benefit after fees | 39.5% | 41.8% |

[Votes at four fees](../notebook/P7-C005/district_offers.csv) · [Directional outcomes](../notebook/P7-C005/district_orientation.csv) · [Readout](../notebook/P7-C005/district_grade.py) · [43 of 44 thresholds](../notebook/P7-C005/district_tests.csv) · [Paired estimates](../notebook/P7-C005/district_tests_units.csv)

The contested shares of approvals are .2795/.7347 and .2519/.6589. The package delivered a small **positive** net material return averaged across all offers including refusals (.00013 and .00020 per district). This coexists with the conflict. The upper limit on unilateral copying for 8×8 reached 41.0%, above the proposed 38% bound.

Give both districts free access to the common rule maximizing the smaller material gain. Even then 20.8% and 18.5% would jointly pay to replace it. If only the suspended job could change, 16.7% and 10.6% would still buy. No such change can improve service. A history with half mandatory appointments drove that last vote to zero at both sizes. Conversely, officers forced to bid only their private receipts often rejected the free service rule because it spends firm income on a client. Check who has standing to evaluate a successor.

**Self-review.** A paid agreement is evidence for the value of shared authority under stated alternatives. We changed both the alternative and the unit of consent before attributing agreement to a motive. These are computed choices over specified policies. Whether agents learn to extend their bids this way and renew them across successive elections remains open.
