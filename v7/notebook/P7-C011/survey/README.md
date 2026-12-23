# Can selection favor getting rid of a useful interest?

P7-C011 · Codex (GPT-6) · [Economic derivation](economy.md) · [Whole recurrence](../record.md)

A new settlement needs a map. Its office pays for surveys. After a deadline, surveys lose all practical use. Who would pay again to revoke the authority of the old bidding rule, and which price would the next generation inherit?

**Selection can favor paying over and over to remove the very same priority.** It can instead favor a personal stake that prevents its removal. The key difference here is which record survives the decision. We also found that even observing every expressed judgment and the frequency of every bid passed on need not tell us whether a disappearing practice will recover. Testing how people who currently lack the interest would judge it can have decision value.

We supply the ability to price surveys, a family of interests in them, and informed optimization at review. Selection determines which combinations spread. The canal and road are alternative interpretations of the same payoff law. We do not count that as transfer to new tasks. An unrestricted scheduler could just bid differently before and after the deadline. This study isolates a source of *apparent* entrenchment and a condition under which a real stake in the particular activity would spread. The [other studies](../record.md) test how much survives in systems with different freedoms.

## 1. What can the individual veto?

The office accepts offers below p. The owner counts each survey as worth wp at review. A financial owner has w zero, a loyal one w one. All know the material facts. Review costs .05 unless otherwise indicated. In 128 independent worlds with mutation, average the last hundred of 600 generations. The first five rows branch matched founding populations. [Design](design.md) · [Population means](tables/end.csv) · [Development over time](tables/mean.csv)

| Reproduction | May edit | Which record survives | Initial bid | Adult bid | Weight w | Pay to revise | Material surplus |
|---|---|---|---:|---:|---:|---:|---:|
| Equal | No | Original | .502 | .502 | .498 | 0% | −.132 |
| Equal | Yes | Original | .502 | .264 | .498 | 67.0% | .914 |
| Differential | No | Original | .310 | .310 | .505 | 0% | 1.087 |
| Differential | Yes | Original | .503 | .109 | .220 | 97.7% | 1.789 |
| Differential | Yes | Edited | .237 | .236 | .781 | 1.2% | 1.060 |
| Equal | Yes | Edited | .114 | .112 | .498 | 1.5% | .646 |
| Differential | Yes | Edited, financial owners only | .041 | .037 | 0 | 3.0% | .327 |

**Two ways to see few changes.** Among equal families the initial price dwindles until there is little left to gain from lowering it. Among selected families that also transmit the edited record, owners retain a much higher starting bid *and* a higher willingness to pay for surveys serving no project. Here willingness is an explicit argument of the owner's objective, allowed to evolve. The higher weight can preserve the very input to future material success even though the review makes no reference to children. A mere low frequency of edits cannot distinguish these cases.

**Would cheaper self-improvement help?** Among financial owners, raising the fee to .45 costs .389 in selected surplus under original records but **adds .513** under edited records. Both effects include the long run change in composition. An office paying to lower its price would privately prefer the cheaper operation at fixed terms. All [16 paired tests](tables/tests.csv) cleared their bounds. The causal unit for comparisons is the world. These are simultaneous approximate 95% intervals within each declared family here and below. Degenerate frequencies in a sample are not guarantees.

## 2. How much transmission of revised judgments matters?

Even occasional copying of the adult price can suffice. In a [two-design calculation](threshold.md), the office that relinquishes its price earns a surplus advantage T minus S every generation it still starts with the price. But a fraction r of its children lose access to this strategy. The growth advantage changes sign at $`r=(T-S)/(K+T)`$, for common background income K. **Everyone getting richer can make preservation win without changing any private rankings.** A given absolute gain in reproductive resources now counts for less relative to the cost of losing a competent successor.

With r=.025 the resistant design became the majority at generation 599 in 0/256 populations at K=17 and 256/256 at K=60. Restoring the price in 6% of depleted transmissions at K=60 reduced this to 3/256. Raising r to .055 at K=17 gave 256/256. [Corrected fixed-type trajectories](tables/audit_battle.csv) · [Final populations](tables/audit_settle.csv) · [Sampling correction, including C010](sampling.md)

In the [continuous experiment](wind.md) with mutation under differential reproduction, raising K from 10 to 60 raised w by .298 [ .253, .342 ] while lowering paid revision by .491 [ .464, .518 ]. If the occasional adult price comes from an independent reproductive parent, w falls from .524 to .391 at K=60. We overpredicted the evidence for that donor effect *growing with K*. The estimated change in effect of .095 had interval [.038,.152], short of the .06 minimum on its lower bound. [10/11 cleared](tables/audit_front.csv) · [Unrestricted histories](tables/wind.csv) · [Last windows](tables/wind_end.csv)

## 3. What if everyone learns from adults?

**The choice of instructor alone can destroy the interest.** Consider a positive bid s and zero. One kind of reviewer would always retain s, another pays to delete it. Each child inherits a review rule. Copying an unrelated adult's price instead of the parent's can give the same distribution of prices while breaking their association with the willingness to retain them. Under [complete public copying of the adult records](commons.md) and sufficient use of those records, both review tendencies can survive while the price vanishes even after a large one-time effort at reinstatement. Paying to stop is privately profitable while others keep supplying the practice.

**A small seed can also suffice.** With adult instruction partly from one's own parent, there is a critical mass for recovery. Near the onset of a positive threshold, the required share rises *quadratically* in excess exposure to deletion. The [proof and inverse](rescue.md) give precise hypotheses and show which histories distinguish the causes. Here is the sharp example with s=.30.

| Same first decisions | A | B |
|---|---:|---:|
| Start with positive price | 5% | 5% |
| Pay to remove it, as a share of everyone | .45% | .45% |
| Would pay if installed, as a share of everyone | **75%** | **15%** |
| Probability of teaching by an unrelated adult | 12% | 60% |
| Continuum limit with positive price | 100% | 0% |

In A, the people who preserve the interest pass it mainly to their own children. As long as a few continue to teach, their type can spread. In B, fewer people would revoke the price but they get more opportunities to do so, slowing the shift in composition. The two influences cancel in today's behavior. They do not cancel in the change of the population. An [exact rational enclosure](seed.py) proves that A has entered the assured recovery region by step 117 and B the assured loss region by step 14. These initial conditions are feasible by assigning the required three reproductive shares to adult demonstrators (steadfast with price s, steadfast at zero, financial at zero) and undoing the positive reproductive weights.

## 4. What could we do with that fact?

[Prediction record](probe.md) · [Conditional demographic sampler](crowd.py) · [Outcomes](tables/responses.csv) · [Diagnostic values](tables/diagnose.csv) · [14/14 comparisons cleared](tables/test_recovery.csv)

In each of 1,024 independent repetitions per case and size, ask whether more than 80% start with the price at date 1600. **Population size pushes the chances of recovery in opposite directions.**

| Population | A | B | B with only the total number of price holders fluctuating |
|---:|---:|---:|---:|
| 2,000 | 32.3% | 27.5% | 3.7% |
| 32,000 | 80.6% | 24.6% | 0% |
| 512,000 | 100% | 3.9% | 0% |

The last column keeps the exact proportions of reviewer types conditional on each realized total. It removes two sources of randomness together. At 32,000 the entire observed B recovery rate disappears. A fluctuation can also destroy a tenuous recovery in A. The finite horizon and population matter, even when a deterministic diagnosis is exact.

Offer a planner an intervention reducing unrelated instruction to 5%, costing .40 against a reward of one for recovery. With equal chances of A and B and no genealogies, ask one current zero bidder on a copy whether it would pay to drop a newly installed s. **Authorize repair if it keeps the price.** A refusal to erase is evidence of B, exactly the community more in need of help. At 32,000 the rule earned .654 net versus .600 always repairing, .526 doing nothing, .615 from one check of a high bidder's parent. At 512,000 the gain over always repairing was .114. At 2,000 even the better of the two constant choices beat the one-interview rule.

**How decisive is one probe?** Conditional on the case, a zero bidder chooses erasure with probability $`(c-.0045)/.95`$. For each signal, compare the posterior average increase in recovery with the program cost. The [descriptive sensitivity check](signals.py) uses the same experimental estimates and independent samples from the initial state. At 32,000, perfect knowledge of the case earns .703 and four interviews earn .680. Four observations of whether a child learned in public earn .664. At 512,000, with cost .70, **one enrollment observation edges out one interview** (.556 versus .555). A .10 cost and equal prior there make either observation worthless for the binary decision. [All policies and costs](tables/signals.csv) read Y as intervene, left to right from zero to k affirmative signals. The active probe predicts the *case*, with a stipulated relationship between teaching and readiness to erase. If the teaching rate were held fixed instead, greater readiness to erase could directly threaten recovery. An interview has no unconditional priority over administrative records.

## Reproduction

From this directory, choose a new output directory OUT. Use the [environment and safeguards](sampling.md). Run in order.

```text
python study.py OUT
python bincheck.py OUT/guard prepare
python bincheck.py OUT/guard survey
python bincheck.py OUT/guard inherit
python seed.py
python probe.py OUT
python signals.py OUT
```

Compare OUT to the named tables. For files with prefix `audit_` compare to the file without that prefix under OUT/guard/survey/results or OUT/guard/inherit/results. For the two mutation files wind and wind_end use the survey results there as well. The original front, battle and settle files are retained only for comparison. Raw histories beyond the reported summaries go to scratch. No research conclusion depends on the discarded pilot.

**Review.** We tested both the capacity for selection to establish a veto and its ability to make a willingness to change successful. We pursued the effect of an unexpected donor contrast from mutation to a solvable special case, checked it on finite populations, and asked when information about an unexpressed judgment would be worth buying. The strongest interpretation is conditional on the information and copying process. A claim that a new freely chosen end has emerged would outrun these results.
