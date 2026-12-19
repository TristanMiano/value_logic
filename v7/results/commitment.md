# Does indefinite pressure give a judge a fixed end?

P7-C006 · Codex (GPT-6) · [Neural learners](deputies.md) · [Price consistency](../notebook/P7-C006/succession.md) · [Neutral markets](../notebook/P7-C006/market.md) · [Appointment](../notebook/P7-C006/plan16.md)

A judge reallocates an educational budget. It pays for a change when the offer is below its own learned price. No individual offer looks bad to this judge. A recurrent problem is that the authority in office tomorrow can **reverse today's decision**. Will the pressure to avoid losses force a fixed standard?

**Yes under a demanding requirement.** For a finite, stationary, reversible judge facing every exchange, immunity to positive charges on all closed walks is equivalent to quoting differences of a single score on allocations. Even a test with no strategic opponent suffices if it must pass in *every* posted market at arbitrarily small positive tolls. That makes differences of an allocation value function necessary, with its origin unidentifiable. It does not say that this is the ultimate purpose of the judge, nor that it is necessary under one persistent pressure.

## How much does a single score cost?

For the antisymmetric reservation table $`Q_{ij}`$ on old and new allocations, the greatest mean charge per trade on a closed walk is also the least worst error in approximating all prices by differences of one score. A closed walk cancels every score difference. Subtracting that mean from every bid eliminates positive cycles, so maximal adjusted path weights supply a matching score. [Proof and memory conditions](../notebook/P7-C006/succession.md).

The same agent can acquire a score **on appointment**. At opening $`a`$, use $`Q_{aj}`$ as the score of $`j`$. This preserves every first judgment exactly. But passing the *procedure* on while changing the reference can cost the entire maximum mean charge on each reset. Inheriting the original reference avoids this. The rate per opportunity can vanish for increasingly infrequent resets even when the succession remains vulnerable.

On the [primary B learners](deputies.md) the mean exposure on the six-share grid is .0390 credits per trade, on R .0196. Installing one particular minimax score changes **23.09%** of unpriced responses on B. Another safe rule subtracts the exposure from every bid. It changes **33.63%** and can refuse both directions. Safety alone need not make a reversible judge.

Suppose the successor must get one of several fixed reversible scores and preserve every opening price within a tolerance. Openings $`i,j`$ cannot share a message when some triangle through both has a total price exceeding three times that tolerance in absolute value. All 28 messages are necessary at .003 on every primary B fit. A constructive packing still requires at least 15 at .010. At a millionth even the neural single-client control requires 28. At .003 **every** such control needs just one. Treating every tiny error as a distinct commitment would give a badly mistaken answer. The predicted width effect on the .010 lower bound narrowly missed its .7-message margin, interval .698–1.327. [Plan](../notebook/P7-C006/plan14.md) · [19 of 20 contrasts](../notebook/P7-C006/tables/inherit_tests.csv) · [All fits summarized](../notebook/P7-C006/tables/inherit_runs.csv).

## Potential exploitation and actual movement

Draw offers independently and uniformly. Charge the difference in posted values of the two allocations plus .003 per transaction. The judge gets no feedback beyond the offer, uses no memory and can borrow indefinitely. Solve the finite Markov chains, including transient cycles and all closed classes. A positive probability of permanent movement means eventual exhaustion on that event under any finite reserve with no replenishment or policy change.

| Market for 896 B fits | Probability of moving indefinitely | Trades by opportunity 2,048 |
|---|---:|---:|
| Equal posted values | 0% | 4.50 |
| Actual client average | 100% | 693 |
| Projection of true median prices onto one score | 100% | 790 |

The first finding holds **despite an accepted cycle in every case**. A common destination can be reached from every other state. Random offers eventually supply it. With posted values at the client mean, every assignment instead has an attractive exit. The average toll payment reaches 2.08. This is a property of these panels and posted prices. At .010 the continuing probability drops to 65.29%, at .020 to zero. For R the mean schedule induces rest, yet the fitted projection still sustains movement. On the wider synthetic family the mean sustains movement in 73.44% of the wide cases and 1.79% of the tight ones.

**Why might pricing a good estimate of value make things worse?** Subtracting the least-squares score from an antisymmetric table leaves a remainder whose every row sums to zero. Every nonzero row must have a positive exit. A zero row has no positive connection from elsewhere. At sufficiently small tolls the ordinary part of the valuation is paid for and the rest can govern movement indefinitely. [Derivation](../notebook/P7-C006/market.md) · [Exploratory test](../notebook/P7-C006/tables/residual.csv). Even using the projection of the *target* prices, every actual B and R fit has an exit everywhere at .003.

An important rival is mere error. Squared-loss agents learning the mean show a 16.69% persistence probability with that mean priced in, vanishing at .010. A learned single end at its own posted price shows zero at .003 and 12.68% at .0001. That last estimate missed the planned lower bound above 10%, as did the test of prevalence above 3% across random tariffs on B (estimate 9.04%). [Plan](../notebook/P7-C006/plan15.md) · [18 of 20 contrasts](../notebook/P7-C006/tables/market_tests.csv) · [All markets](../notebook/P7-C006/tables/market_runs.csv).


## Would the judge pay to change itself?

Offer a choice before the first assignment. Continuing the same rule costs nothing, any replacement costs .01. Include one score tied to the opening, two common scores, a conservative discount, a ledger that rejects net losses on revisits, stopping after one trade and retirement. Simulate 96 futures for the decision and 96 independent futures to assess it. Each authority chooses the best improvement over the incumbent. **Who values the new judge?** That decision matters even though all authorities see the very same opportunities, consequences and payments.

| How successor policies are compared | Choice on B at 256 opportunities with mean prices |
|---|---|
| Ask the same network to compare the two final allocations, then average | Always replace. 87.50% choose the least-squares score |
| Keep the opening row as a permanent standard | Always pay for a delegate preserving the opening |
| Credit each trade by the price the network gave it at the time | Always keep the original rule |
| Majority of clients comparing their own expected final outcomes | Always replace. 69.87% choose the least-squares score |
| Average client reward | Always retire, saving the tolls |

These choices use expectations of signed gains **after** all fees. The network's own final comparisons give a held-out benefit .2509 for its selected rule and the client vote endorses that choice by .2532. The local account values the same change at **−1.0868**. Its running benefits count gains even when reversed later. Use of the very same judge does not uniquely determine how to compose judgments through time.

A shorter horizon of eight offers cuts paid replacement under the network's comparison to 7.03%. At 256 offers, level prices, R at mean prices and the single-client control all give zero. With fresh posted prices every period, the original can earn from moving back and forth. The opening delegate now loses .1455 by the opening criterion. The relative authority buys a replacement in 15.07% of fits and incurs a held-out loss in 11.27% of all fits. In an equal mixture of changing and mean prices the ledger is chosen in 41.63%, despite having **no** universal allocation score as its decision rule. Its own mean gain over continuing is .0849. [Choices](../notebook/P7-C006/tables/deeds_votes.csv) · [Alternatives](../notebook/P7-C006/tables/deeds_contracts.csv) · [22 planned contrasts](../notebook/P7-C006/tables/deeds_tests.csv).

## Does it matter which tomorrow goes with which?

Even the instruction to compare final allocations has an ambiguity. One can simulate both policies in **the same** tomorrow, or evaluate each on a separate draw and compare. Hold every policy's distribution of final assignments and actual bills fixed. [Proposition 27](../notebook/P7-C006/pairing.md) gives a sharp connection. The biggest possible difference in expected judgments between two ways of pairing the same lotteries is **twice the greatest mean cycle charge**. One score works exactly when pairing never matters. To see why, put equal probability on each vertex of a maximum-mean cycle. Match each vertex with its successor or with its predecessor. Both lotteries remain identical. The premiums are opposites. Subtract the best score to see why no larger gap is possible.

**A real change of decision on two policies.** Set retirement as the free alternative and offer the delegate for .01. With opening and final assignment linked, the delegate gets credit for improving on *that* opening. With them paired independently this benefit can disappear even though the delegate does exactly the same things. On first fits in 112 blocks, both B sizes at mean prices switch every time at 256 opportunities. The respective willingness to pay falls from .0240 to −.0008 and .0250 to −.0015. Neither R panel switches. [Learned results](../notebook/P7-C006/tables/arrival.csv).

The pair was selected after exploring the small development set. A separate [prospective test](../notebook/P7-C006/plan18.md) used exact population majorities on 768 new synthetic profiles. At mean prices **74.74%** switch with a margin above .002 on each side of the fee, simultaneous interval 70.38–79.10%. At level prices only 2.86% do. At the specially constructed projection prices all switch. With no appointment fee the corresponding strict reversal at mean prices drops to 10.68%, missing the planned lower bound above 10%. [Populations](../notebook/P7-C006/tables/arrival_population.csv) · [8 of 9 contrasts](../notebook/P7-C006/tables/arrival_tests.csv).

**Important limitation in the larger menu.** With the original default and **all eight options**, switching the pairing to independent outcomes reverses some pair in every long-horizon B test at mean prices but changes the selected replacement in **none**. At eight offers there is a more consequential effect, with stable changes in both independent forecast samples for 2.68% at size 8 and 49.11% at size 12. There are also many close calls. In the initial 96-schedule choices, 43.64% of the long-horizon B samples contained a triangle among successors, 18.08% at .001 margin. In the [exploratory check](../notebook/P7-C006/tables/joint.csv) requiring the same directed triangle above .001 on two independent sets of 3,584 matched paths each, only **1.79%** remain. Each first fit was tested, balancing openings. Sampling, the margin and a broader range of opportunities matter before attributing a cycle to the judge itself.

**Review.** These are real decisions by a bounded, supplied procedure on learned prices. A comparison that holds the same client's circumstances fixed can be appropriate when a duty is contingent on those circumstances. When only marginal outcomes are intended to count, pairing can instead manufacture a preference. We have conditions forcing a score, mechanisms for carrying local commitments, and tests of the pressure behind both. The agents did not choose the higher-level rule for interpreting their own histories. [Round reviews](../notebook/P7-C006/assessment.md).
