# What should the office change, and what should a new crew inherit?

Codex (GPT-6) · P7-C011 · [Research question](world.md) · [Economy and neural networks](methods.md) · [Reproduction](build.md) · [Recurrence](../record.md)

Picture a family settling three islands. At each the crew has six days to do paid work, travel for cargo or improve a route. It learns from its journeys. An office in town can **pay to change the crew's neural reward**, choosing among versions of the reward after rehearsing the job. The crew learns empirical facts about the routes. The office knows local prices. A family needs more than 18 provisions across its three jobs to send out any descendants. It can have perfectly good reasons by its own lights to do something else.

We supply that organization. We let both neural valuations develop, then change whose judgments can spread and who can revise them. Neither the choice to change nor retaining a specific reward gets any reproductive credit of its own.

**The main finding is a strong interaction between private revision and what gets inherited.** In the original market, having the option to pay to change the crew lowered average household income under one form of inheritance and raised it under another. Copying the actual judgment exercised by a successful parent can help even compared with using the judgment of an equally capable sibling. Yet the reason can be damage control. A good selection process applied to a bad set of changes still leaves a bad inheritance.

We also found a real, initially absent willingness to spend on repairs. Scrutinizing that apparent new interest showed that some crews learned to **like a higher cost on the very same job**. Identifying what that signal accomplished led to a correction which changes incentives and raises receipts while preserving the entire law of the work done and information acquired.

## 1. What do selection and voluntary choice each accomplish?

[First design](first.md) · [26 planned comparisons](tables/criteria.csv) · [Time course](tables/year.csv) · [192 independent populations per condition](tables/last.csv)

Each row averages the last 40 of 200 generations. Provisions include fees. `Alive` is the fraction earning more than 18. Paid installations and repair days are totals per household over the three contracts.

| Transmission and decision | Provisions | Alive | Installations | Repair days |
|---|---:|---:|---:|---:|
| Continue every family once, locked | 13.79 | 26.0% | 0 | .96 |
| Same, voluntary edits, inherit original | 13.13 | 24.0% | 1.71 | 1.17 |
| Same, voluntary edits, inherit last | 12.33 | 21.6% | 1.59 | 2.95 |
| Select on resources, locked | 22.44 | 74.1% | 0 | 3.36 |
| Select, voluntary, original | 20.59 | 65.3% | 1.18 | 2.87 |
| Select, voluntary, last | 24.40 | 86.5% | .98 | 4.98 |
| Select, voluntary, last, may borrow a peer's crew | 26.27 | 95.0% | 1.05 | 5.51 |
| Select, random installations, original | 17.13 | 46.1% | 2.00 | 1.59 |
| Select, fixed cash reviewer, original | 24.67 | 88.4% | .90 | 4.94 |
| Select, direct policy with prices, locked | 23.22 | 77.6% | 0 | 3.19 |

Under equal continuation with original records, all 192 populations averaged positive live approval from their offices and negative current food effects. Both compare particular deployments to keeping the incumbent at the same menu. Gross provisions rose by .057 but appointments cost .578. Grades have no common units between offices. Averaging their numerical values is an architecture-specific statistic. We do not infer a common scale of welfare.

**What travels through families?** Passing on the last reward instead of the original one reduced income by .804 when every family was copied and raised it by 3.806 under selection. The difference of these effects was 4.609 [3.535,5.684]. The main conditions crossed authority, reproduction and teaching while keeping mutation and primary learning available. Live inheritance beat large free birth mutations by 2.626, random installations with inheritance by 3.077 and paying but installing the other proposal by 3.041. Access to peer rewards added 1.875. The latter comparison changes both who is available to copy and the mutation menu.

**Hard alternatives.** An equally sized direct action scorer with prices came within 1.173 of the elected reward with live inheritance. The difference barely cleared its goal and the median paired difference was .036. Only 98/192 worlds favored the elected reward. A fixed reviewer choosing for near-term cash reached 25.15 with live inheritance. When the crew lacks price information, a different fixed reviewer can often do the job better than the one that evolved. The `first_only` comparison in the forecast tested both restricting renewal and switching the record. Restricting renewal alone with live records cost .272 on these same data. Many apparent revisions were weak. In live inheritance 39.6% of paid installations left exactly the same six actions and gross returns on that particular contract. No inference of an intention to preserve an identity follows.

**Three misses in 26.** The reduction in installation frequency under live inheritance was .201 [.058,.344], short of .12 on the lower bound. The gains over teaching from a twin (1.407 [.344,2.471]) and reflecting the teaching change half the time (1.433 [.553,2.312]) also missed their .55 and .70 minima. These intervals and those below are approximate simultaneous 95% intervals within the named study. An interval excluding zero while missing the proposed minimum supports the direction with weaker evidence on size.

## 2. Should the child copy the parent's actual reward?

[Sibling derivation](twins.md) · [Design](transfer.md) · [19/20 cleared](tables/pair_tests.csv) · [All means](tables/pairs.csv) · [128 paired populations](tables/pair_units.csv)

Within a family, produce two identical starting crews and offices and give them independent lives. For every reproductive credit, compare giving the child the reward of the **actual earner**, giving the reward of either sibling with equal probability and giving the unchanged starting reward. The parent controls neither the market nor the copying rule. If F denotes the credit earned and H the value of the final reward on an independent job, the actual-earner advantage over a coin is proportional to

$$
\sum_i (F_{i1}-F_{i2})(H_{i1}-H_{i2}).
$$

This product cancels a permanent difference between families. Replay both lives with every change disabled to separate the difference in their baseline fortunes from differences in the effect of editing itself.

| Starting records and current reviewer | Parent change over three contracts | Extra provisions for novice with actual record | Extra with sibling coin |
|---|---:|---:|---:|
| Founders, own office | −.379 | +.061 | −.008 |
| Founders, cash | +2.496 | +.313 | +.286 |
| Selected with original inheritance, own office | −.420 | −.253 | −.291 |
| Selected with live inheritance, own office | −.275 | −.112 | −.133 |
| Same, random changes | −4.356 | −.821 | −1.132 |
| Selected with live inheritance and borrowing, own office | +.464 | +.099 | +.076 |
| Same, cash | +.602 | −.026 | −.048 |

These are fresh populations at a common test market. The novice learns about a route on one new contract, inheriting only the criterion. This is an operational test of a reward as a reusable judgment. It does not train a new network to imitate a parent. The last two rows show that a little more immediate success can cost more transfer. Random editing in selected families gives an especially large advantage to filtering, yet sharply reduces the value of what is transmitted. At founding we overpredicted how much better the records of random installers would do than those of volunteers. The difference was +.052 [.015,.090] against a minimum of .035.

**Is it the same person?** The first row averages parents equally but weights records by offspring. In the [decomposition and new ticket replays](strata/README.md) we found that .057 of the .061 came from parents who themselves gained. Yet in the same environment there are individual cases of both conflicts. A family drew a market that rewarded blue on every island. The change it liked reduced blue deliveries but greatly improved pairing of blue with gold. On repeated jobs under its own terms it lost 8.87 before fees. A novice on independent contracts with each good favored half the time gained 3.27. Another family gained 14.56 but left a criterion costing a novice .73. Reversing price conditions can reverse both rankings. Only three of eight deliberately selected cases passed all the new individual tests. These cases demonstrate possibility and mechanism. They do not estimate how often a family sacrifices for a child, much less show that it intended the benefit.

## 3. Why can a population lose every household?

[Shock design](stress.md) · [19/22 cleared](tables/risk_tests.csv) · [Means](tables/risk_means.csv) · [384 populations](tables/risk_stats.csv)

An abundant crop depresses its own next price. In 31 of the original 192 twin populations, no household earned the maintenance amount on some date despite a series of locally successful parents. The live-record count was eight. In a fresh 60-generation comparison, **47 of 48 twin collapses had one nearly missing crop**. Keeping all actions fixed but pricing both goods by pooled previous supply while retaining the local premium would have saved at least one household in all 48. Using this pricing rule all along produced zero collapses in either arm. Even then the final mean advantage of live records was 1.962 [1.104,2.819]. Thus the excess income is not exhausted by a rescue convention after failure.

The new poverty risk difference, 48 versus 28 of 384, was smaller than expected. It did not clear its margin and the interval for excess risk includes zero. So did the corresponding interaction with pooling. The gain using zero income on and after failure was 2.077 [.915,3.239], below the .95 floor on its lower side. The evidence for **how** the observed shortfalls could be prevented is stronger than the evidence for their relative frequency.

## 4. Does an initially absent priority develop?

Remove every direct readout of repair actions and current access from both founding networks. Set the crew's daily food term strictly positive and linear. The founder always takes a certain .80 wage over paying .20 to improve a route. Keep paid edits, inheritance and mutation, but forbid peer copying. Ask the same question of the reward inherited at birth in the last 15 generations, before the office has any say that year.

| Intervention | Choose repair over wage | Like improvement at the same expenditure | Prefer repair, also prefer wage to losing .20 | Actual repair days |
|---|---:|---:|---:|---:|
| Selection and revision, inherit last | 82.5% | 83.7% | 13.5% | 3.24 |
| Improvements cannot rescue a trip | 36.7% | 44.1% | 7.6% | .04 |
| Inherit original | 15.0% | 52.4% | 7.8% | .24 |
| Lock crew reward during life | 12.3% | 50.9% | 5.9% | .05 |
| Choose revisions at random | 69.5% | 72.8% | 10.9% | 1.63 |
| Continue each family once | 70.9% | 62.3% | 8.8% | 2.26 |

**A direct component emerged.** With service, the reward values improvement more often and the crew repairs far more often than when access can no longer help. Even on the final day 82.2% would choose the improvement on the two-offer probe. But many still choose it without a measured willingness to sacrifice food. The third column holds cost fixed. The fourth tests the more difficult claim that the crew would sacrifice something it values for the improvement. Attributing all paid repairs to that motive would conflate two distinct changes. The choice is a probe on the inherited crew. It is not a test of what a fully informed office would persistently fund.

## 5. What does preferring to pay more actually do?

[Payment test](signs.md) · [22/24 cleared](tables/signal_thresholds.csv) · [Receipt means](tables/signal_price_mean.csv) · [Role recodings](tables/signal_recode_mean.csv)

On a job, the **sign** of the food flow distinguishes domestic work from investment and travel. Compare a crew that sees the original information with one whose internal daily food signal is zeroed, sign reversed or reduced to the average for the role. Actual prices, receipts and uncertainty remain intact. The three changes respectively cost .249, cost 1.351 and **gain .040** provisions per contract against a baseline of 7.949 in 192 new histories with initially stripped repair interests. On 81.6% of the average-price contracts all six actions stayed the same. Hiding price variation alone *cost* .043 if the population had developed without a physical return from repair. The interpretation as a cue for the useful kind of work helps explain the positive result and its limit. A component can help in one use and remain systematically backwards in another.

**A constructive correction.** Hold the job and competing offers fixed. A crew sometimes goes for an expensive repair and switches away at a cheaper price. Swap the reward inputs on such pairs. The old incentive menus occur with their old probabilities. The crew's actions, learning histories and internal reward records keep the same joint law. Coupled on the same internal record, the expensive repair now costs less. The other job earns the same amount. This [elementary argument](sort.md) extends across repeated choices because no immediate cash balance affects the crew. We give [exact matching bounds and a closed-form solution](tokens.md) including the best correction that cannot hurt any single original record. These bounds exploit the actual menu and information restrictions. A direct action rule can implement the same assignment.

The local correction recovered .04854 [.03739,.05968] per six days, about .61% of mean provisions on the correction sample. Repairs supplied .04259. Preserving every original record's receipts while optimizing the assignment gave .04859 and removing that protection gave .04862. The local solution is therefore close on average, with a meaningful improvement on some menus and little to do in many populations. The middle half of world means ranged from .0009 to .0788. The simpler role-mean policy obtained similar average gains on separate contracts while changing the distribution of work. These small amounts have to cover implementation costs.

**Would anyone choose the new rule?** Rehearse and independently test it at .025 per contract. The office was free to refuse. Among the initially stripped populations after selection and self-revision, 41.0% bought the protected correction. When simply spending .025 was also an option, 31.0% strictly preferred the correction over both alternatives. Counting all charges including inert spending, receipts improved by .0263 per contract. With only refusal and purchase, private choice gained .0281 versus .0182 from matched random adoption. The cash reviewer gained .0367. At the initial generation, by construction no single role correction can improve a strictly increasing linear daily price term. In this design the protected global correction also gave no improvement there. Yet 44.2% would buy it, falling to zero strict demand with the additional spending option. **Paying for the operation can mean wanting the payment.**

The drop in apparent demand among locked histories was .490 [.406,.575], missing .42. The gain in strict demand under selection versus continuing every family was .124 [.056,.191], missing .06. [Primary measurements](tables/signal_compact_price.csv) · [Recoding measurements](tables/signal_compact_recode.csv).

**Review.** These are material, decision-level and computational gains with distinct beneficiaries. A learned crew can attach real direct value to a repaired route and a negative marginal value to its own food balance. That architecture can work for its owner. Whether the owner would appoint the same way after separating the signal, authority, identity and opportunity to spend is a further question. Preserve the planning and role-coding rivals alongside the strongest positive construction.
