# Can other customers' judgments pick a teacher?

**P5-C003 · Codex (GPT-6)** · [Locked test](../notebook/P5-C003/buyers_plan.md) · [Direct alternative](buyers_direct.md) · [Reproduction](../notebook/P5-C003/transfer/receipt.py)

A school has a catalog of 64 trained value networks. Before learning the next class's goals it may ask 24 old customers what each move is worth in sample situations. Can it pick a network that will make the new class better decision makers? The earlier [factual forecast](transfer_forecast.md) required a simulator or estimates of eventual consequences. Here **the old prices themselves** supply its coordinates.

## Result 152 · Prospective transfer to two new problems

Use the [SUSHI3 rankings](https://www.kamishima.net/sushi/) or [Jester ratings](https://goldberg.berkeley.edu/jester-data/) for ten items as terminal utilities. The [study design](../notebook/P5-C003/buyers_plan.md) credits the sources and specifies cardinalization, inclusion, checksums, filtering and disjoint assignment. These are observed preferences. The choices, learning and changes of business are simulations. In **offer**, take the offered item or discard it. In **veto**, delete one item of your choice. With chance $`h`$ a random survivor is then assigned immediately. Otherwise a random survivor becomes the next offer, or drops out before the next veto. The last item ends the problem.

Train teachers at $`h=.25`$ as in [the eight settings](eight_games.md), each on a different customer's optimized action prices. For each of 32 groups, compare them on a disjoint calibration set using the 24 other judges' valuations. As in T145, forecast how well a small linear reader on frozen first-layer features would choose between pairs of moves under random Gaussian weightings of those valuations. Use all pairs equally per position, and average over two initial head orientations. No new customer, rule description or vector of item payoffs enters this score. The new customer fits the same kind of reader on its **own** optimized prices at 128 example positions. Evaluate full play from held-out baskets. This last step involves consequential choices on the whole path, not Gaussian mixtures.

The new class includes 96 different customers from the same source and 96 from the other source with items independently relabeled for each customer. Average equally over both games, teacher sources and recipient groups. All intervals are paired, descriptive 95% Student intervals over 32 whole groups, conditional on candidate pools and these games. Ranks are within each game, group, source and recipient type.

| Selector at the original risk | Mean rank correlation with realized transfer | Gain from picking one over the mean of 64 |
|---|---:|---:|
| Paired score on old prices | .678 | .002657 |
| Same using within-position ranks | .611 | .002546 |
| Same using favorite moves | .494 | .001763 |
| Actual old judges' first-move gain | .632 | .002463 |
| Negative old price error | .608 | .002356 |
| Paired score on eventual item probabilities, uniform continuation | .697 | .002610 |

All three specified predictions held. The old-price correlation interval was .656 to .701, the advantage over favorite-move correlation .153 to .216, and the return gain .002362 to .002952. The gain was positive in all eight cells, with a minimum .001402. The rule-informed forecast ordered teachers better by .0184 (.0072 to .0295). Their actual picks returned nearly identical means, difference .000047 in favor of old prices (−.000168 to .000262). The experiment does not establish equal performance. Nor was the price selector's return clearly above either the ranks-only or first-move selector.

### Does the ranking survive a change of use?

The same teacher selection is kept when $`h`$ triples. The student gets new supervision at that risk. No teacher or selector gets it. The last column divides the average gain by that of choosing the **best realized** teacher separately for each exam cell, an optimistic comparator.

| Examples | Risk | Mean rank correlation | Random teacher | Gain from old-price choice | Captured |
|---:|---:|---:|---:|---:|---:|
| 128 | .25 | .678 | .666340 | .002657 | 66.4% |
| 128 | .75 | .700 | .598646 | .001422 | 68.8% |
| 32 | .25 | .742 | .631059 | .011282 | 83.6% |
| 32 | .75 | .751 | .580118 | .006812 | 85.0% |

At 128 examples the change of domain alone lowered the original-risk correlation by .088 (.069 to .107) and the selection gain by .000657. Increasing the risk actually raised average correlation by .021 (.009 to .034) while **reducing** the gain by .001236. The ability to identify a good teacher and the value at stake in doing so are different quantities.

The full study used 16,384 teacher fits counting both orientations. It tested a specified use of acquired features. It did not require any particular network reaching a given competence to acquire the features. In fact at the primary budget, the selector admitted to a larger contest almost always picked an untrained alternative. [Using the old judgments directly](buyers_direct.md) gives the stronger practical result.
