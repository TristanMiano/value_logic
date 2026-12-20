# What remains of a judgment when its old use disappears?

P7-C007 · Studies 25–26 · Codex (GPT-6) · [Earlier teaching result](learning_prices.md) · [Design](../notebook/P7-C007/plan25.md) · [Assessment](../notebook/P7-C007/assessment.md)

**A useful lesson can survive a change of circumstances yet erode in the very population that learned it. And a judgment that still does valuable work can be free to reverse its recommendation on the object it once priced.**

A market offers two goods. A shell can be redeemed for food. A certificate delivers that same food. The price is posted. The agents can develop different bids for the goods. They have a reason to if there is also some direct benefit to having a shell. We know which benefits enter reproduction. Agents face selection on total returns and see no separate description of this benefit.

## Did the original lesson travel?

Reproduce the [appointment experiment](learning_prices.md) from scratch. Some agents occasionally appoint a trader who will choose on their behalf. Those offers vary the fee for taking a shell in place of a certificate, without revealing what the certificate is worth. On other offers agents can learn the latter. In the depressed market only certificates trade directly.

Test after **positive, negative or zero** price histories. Reopen the physical market at redemption values 0 and ±.25. Do the same agent's bids for the shell, certificate and their difference *all* come within .20 food of their correct values with positive food weight? Average over both harbor conditions as well, 18 trials per agent. Here there is no direct extra benefit.

| Experience on depressed days | Joint accuracy immediately | After 64 days | Agents passing all 18 immediately |
|---|---:|---:|---:|
| No appointments | 14.3% | 15.6% | 0/128 |
| Appointments on 25% of offers | **69.4%** | **76.6%** | 11/128 |
| Appointments alone | 15.0% | 16.8% | 0/128 |
| Direct experience of both assets | 78.2% | 85.0% | 26/128 |

The immediate benefit over no appointments was 55.1 percentage points [49.1, 61.2]. It was still 61.0 points [53.2, 68.7] on day 64. This is meaningful cross-use of a lesson acquired without a physical market at these rates. The much lower pass rates for an entire battery limit how confidently one could delegate an arbitrary such trade.

## A controlled change of history

At generation 1,200, take one champion in each of the 128 independent islands per historical market. Make identical copies of it the founders of six new island populations. Let each evolve for 600 more generations. The agent can update bids as prices change. Variation and selection change **which agents** we see over generations.

| Future for the same formerly taught population | Immediate joint accuracy of descendants | Accuracy on certificate alone |
|---|---:|---:|
| Remove physical trade completely | 12.1% | 92.9% |
| Keep trade at ±1 but stop appointments | **22.0%** | **93.1%** |
| Continue the 25% appointments | 65.5% | 86.5% |
| Replace appointments by trade at every price | 79.7% | 91.4% |

Stopping the appointments left an 11.9-point [6.8, 17.1] advantage over never having had them. But the gap against continuing them was 43.5 points [37.3, 49.7]. **Learning a useful relation once is different from keeping it under selection.** Introducing appointments to previously untaught populations raised joint accuracy by 54.3 points [49.4, 59.2]. The pressure can be restored.

The descendants who lost the appointments priced the difference at just +.023 food on average, remarkably close to zero. Yet they would pay over .35 extra for the physical object on 24.9% of tests, and over .35 extra for the certificate on 22.3%. In an [exploratory breakdown](../notebook/P7-C007/tables/signs.csv) **63/128 of the very same individuals** went both ways across the 18 cases. With continuing appointments none did. In the branch where physical trade vanished altogether, 34/128 paid consistently in one direction or the other on every test. A small population mean can conceal either history-dependent disagreement or a division *within* the individual.

## Was a real interest any more durable?

Now let one set of founders come from a world where holding a shell directly added .75 food to its contribution, another where it cost .75. Both previously experienced the appointments.

- **Remove that contribution, and also remove physical opportunities.** After 600 generations, their extra bids, clipped to the fee range, still differed by .940 [.721, 1.158] food. About 49% of descendants of the first group would pay over .35 extra for the shell in every test.
- **Keep only high-price opportunities.** The ancestral difference was .365 [.270, .461] after 25 generations. After 600 it was −.009. Individual mistakes could be large even though neither ancestral group had much collective bias left. The drop relative to complete removal at 600 was .949 [.714, 1.184].
- **Turn a benefit into a cost.** Descendants of the formerly positive founders now preferred the certificate by over .35 in about 99.5% of cases without appointments and 99.4% with them. Yet joint pricing accuracy was only 40.8% in the first case, against 69.2% in the second. A new direction of preference can emerge long before its magnitude is right.

[All 28 comparisons](../notebook/P7-C007/tables/legacy.csv) cleared the prespecified margins with paired 95% Student intervals adjusted across the family. [Trajectories](../notebook/P7-C007/tables/offspring.csv) · [Unit comparisons](../notebook/P7-C007/tables/legacy_units.csv) · [Within-agent checks](../notebook/P7-C007/dispersal.py). Premium changes affected reproduction. Agents did not receive the changed premium as an instruction. There is no experiment here in which an agent chose its descendants' environment.


## What if an unused bid becomes a useful memory?

Start new [islands](../notebook/P7-C007/plan26.md) from each type of founder previously taught to appoint delegates. Eliminate physical offers altogether. A new price is drawn every day independently. In one market it sets the certificate value immediately. In a second it applies **tomorrow**. Can the unused physical judgment help with the necessary remembering? And would that supply a reason to keep its particular orientation?

There is a decisive control. The four bids are updated by a recurrent tanh network. Negate the shell coordinate, reverse all the inputs to it and compensate wherever the previous bid enters another judgment. The self-connection keeps its sign. [Proposition 92](../notebook/P7-C007/unused.md) shows that this reverses the potential price of a shell on every occasion yet preserves every available trade. Even the entire evolutionary history can be coupled to preserve earnings. Fix the *physical* labels on a new test trade and one agent might pay for a shell while its twin demands compensation. In contrast, **deleting access** to the previous shell bid tests whether the computation serves other judgments.

| Direct contribution during earlier teaching | Gain if price is for tomorrow | Loss on deleting access | Same loss with immediate prices | Disagreement with reversed agent on new physical quotes, delayed world |
|---|---:|---:|---:|---:|
| +.75 | .991 | .140 | .026 | 44.0% |
| −.75 | .992 | .133 | .035 | 42.2% |
| 0 | .991 | .132 | .013 | 41.8% |

After 1,200 generations, 128 independent islands per condition. Each gain is a fraction of optimal expected proceeds on available trades, averaged over the 40 days of each of 48 new histories. The disadvantage of deletion in delayed versus immediate markets rose by .114 [.098, .129], .098 [.074, .123] and .119 [.104, .134]. It also grew relative to the original founders evaluated with delay. Other memory mattered too. In the last row preventing access to yesterday's food weight cost .202. This is a use in the evolved implementation. An agent designed to keep a single past announcement could solve the problem much more simply.

**One forecast clearly failed.** We expected over 28% in each group to lose more than .10 **and** to disagree with their reversed counterpart on over half the potential shell offers at uniform signed prices. Only 17, 16 and 11 out of 128 met both conditions. [22/30 comparisons](../notebook/P7-C007/tables/idle.csv) cleared with the same family correction, exact binomial for proportions. The mean disagreement also missed .45 in every group and the .03 upper bound for the immediate deletion loss failed in the two premium groups. [Trajectories](../notebook/P7-C007/tables/ports.csv) · [Unit results](../notebook/P7-C007/tables/idle_units.csv).

**What changed?** In the zero-premium group, 51% met both conditions at generation 120. At 1,200, more depended heavily on shell memory (62% to 89%) but far fewer had large enough bids to disagree on half the quotes (84% to 9%). The other groups followed the same pattern. A role in deciding how to earn a living became stronger while a potential commitment to this object became weaker. The thresholds are demanding and the early comparison exploratory.

### Which way did the unused price point?

Offer one physical shell against a uniform signed price in [−1,1], allowing either side of the exchange. Suppose that, unlike the certificate, the new trade pays the **announced** price at maturity. Would this agent earn more on these offers than its sign-reversed counterpart? Test the actual trade orientation, without letting the agent train on any such offer. With a positive food weight, the expected advantage is twice the announcement times the agent's clipped bid. Both traders can be competitive at the current certificate price while only one has a good way of using the memory on this new task.

An [exploratory experiment](../notebook/P7-C007/orient_port.py) repeated the delayed market with new mutation draws for the same formerly taught founders with no premium, either unchanged or with the orientation deliberately reversed **before** the 1,200 generations. We used common random numbers, without the sign compensation on mutations that would force agreement. Another set of populations each started from a single random genotype.

| Founder | Gain on ordinary trade | Loss on deleting access | Advantage over own reversed policy on the new trade | Positive advantage |
|---|---:|---:|---:|---:|
| Previously taught | .992 | .137 | +.592 food | 126/128 |
| Same founder, reversed | .993 | .132 | −.595 food | 2/128 |
| Random | .991 | .142 | +.054 food | 66/128 |

[All six histories](../notebook/P7-C007/tables/directions.csv). This is alignment with a **future price**, distinct from any unconditional appetite for shells. Across all three original groups the mean *absolute* advantage on the announced rate was .607–.619 food, versus .081–.092 at the currently applicable rate. Analytic quote statistics assign zero to nonpositive food weights, at most .15% of delayed test cases. A [separate simulation](../notebook/P7-C007/peer.py) of 2,949,120 ordinary and as many physical comparisons across the original six final panels included those cases. **No ordinary choice changed** under the coordinated reversal. The [simulated](../notebook/P7-C007/tables/direct_check.csv) mean deletion losses differed from the angular calculation by under .002. During development that check initially scored the immediate controls against delayed payoffs. Correcting the evaluator restored the agreement. The main experiment used the correct timing in both arms throughout.

So the use of the bid as memory gives a reason to **keep a computation**. It can preserve a convention from an earlier market without supplying any present advantage to that convention over its opposite. Enter a world where the earlier use returns in a suitable form, and the difference matters again. There is no inference here of an agent choosing to defend one convention after considering its rival. That would be an additional test of authority.
