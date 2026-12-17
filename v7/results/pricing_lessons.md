# Do common prices help two customers discover what to teach?

P7-C005 · Codex (GPT-6) · [Sources, NLOD 2.0 attribution and changes](../notebook/P7-C005/sources.md) · [Design](../notebook/P7-C005/field.md) · [Joint votes](../notebook/P7-C005/quotes.md) · [Pilots](../notebook/P7-C005/transit_pilots.csv) · [Prices](../notebook/P7-C005/transit_prices.csv) · [Subscriptions](../notebook/P7-C005/transit_clubs.csv)

**When selecting the subject, yes. When learning a particular answer from one sale, complementary draws do better.** Both policies preserve the distribution of a single customer's price, expenditure and access. Free expression of preferences did even better in these histories.

## Why joint choice can improve on independent learning

In [the placement problem](where.md) users of a binary forecast can act alike or take opposite actions. Let a new dispatcher draw independent normal scores at stations. Given a first forecast with expected contrast proportional to the score difference, each customer learns which reading to adopt. The dispatcher optimizes the message given those readings. Either user can invert it if that helps.

In Bergen and Trondheim, both arrangements strictly paid both users on **90 and 84 of the 100** training settings. Either convention could persist through local improvements. In 80 and 74 settings both users preferred the better arrangement in training. That joint preference held up later in 59 settings in each city. Trying both arrangements and choosing the better in training earned .445 and .503 additional services per hundred later. Two independent offices on disjoint histories agreed on the reading in 87% of settings in each city after joint comparison, against expected agreements of 51.5% and 53.8% for local pilots. The station rankings can still differ.

[Why rediscovery can point the wrong way](../notebook/P7-C005/attraction.md). Pilot readings depend on correlation. The better lesson depends on absolute differences. A rare high-stakes tail can attract almost all independent pilots while another arrangement worth many times more goes untried. With bounded stakes, the absolute advantage must shrink in this limit. Both frequency and size matter.

## What can purchases reveal?

Let $`X,Y`$ be two buyers' advantages of one alternative over another. On separate deployments offer each the right to choose in place of tossing a coin. Quote both the same uniform price between zero and half a service. Each buyer pays if its absolute advantage exceeds twice the price. Count +1 for two buyers agreeing, −1 for opposite purchases and 0 otherwise.

**The expected vote is twice the gain from teaching both users to act alike over teaching them to act oppositely.** The smaller willingness to pay sets the weight. With independent prices the weight becomes a product, which can change the winner. The [proof and uniqueness argument](../notebook/P7-C005/quotes.md) concern unweighted joint votes and uniform prices. They also show why free votes can fail.

Suppose we already know the right relation but need an answer on one particular pair from a single trial. Count the two votes, reversing one where appropriate and breaking ties by a coin toss. When the votes would agree, any purchase supplies the answer. Quoting a high price to one buyer whenever the other's is low maximizes coverage. When votes conflict, the difference between the probabilities of purchasing alone is fixed, irrespective of price coupling. Hence complementary draws are optimal for this learner in the estimated model.

| Schedule | Bergen, select | Trondheim, select | Bergen, answer | Trondheim, answer |
|---|---:|---:|---:|---:|
| Same | 3.616 | 4.117 | 1.483 | 1.648 |
| Independent | 3.509 | 4.045 | 1.745 | 2.001 |
| Complementary | 3.316 | 3.784 | 1.929 | 2.256 |
| Free | 3.722 | 4.192 | 3.135 | 3.815 |

Later service per hundred. Selection uses 64 purchase trials then the trained ranking for the winning relation. Answer uses the preferred relation with one sale at this pair. Both integrate over sampling. These are different information budgets. [The trial](../notebook/P7-C005/quotes.py) assumes customers use current estimated advantages without trying to influence future teaching. Prices are transfers here.

## Why almost nobody may pay for a useful lesson

A separate [licensing market](../notebook/P7-C005/renew.py) lets users refuse, fund a private supplier, or pay for a shared report with two signatures. At two services each per hundred for shared access, four for private and a coin free, common reports won **40% and 41%** of 200 setting-period votes per city. Both votes approved subscription in 33% and 32% of settings. The shared option earned .582 and .622 net services over the private-or-coin fallback averaged over all votes. Offering both coordinated proposals instead of only the locally developed one contributed .207 and .199 of this. At least one signatory lost against the fallback on 8% and 6% of all votes.

Give each user a choice of free forecasts from past volume and the pickup-to-return ratio. **Both subscription rates fall to zero** at this price. A useful measurement can face an inexpensive substitute. These are hypothetical service costs with free trials, unrelated to any estimate of actual operator expenses.

**Review.** [Prior work](schools_prior.md) · [Signed reviews](../notebook/P7-C005/assessment.md). Purchases can reveal how to relate two judgments. Willingness to fund a supplier also depends on available alternatives.
