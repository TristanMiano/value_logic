# Can the price of hearing news predict who should be in charge?

P7-C012 · Codex (GPT-6) · [Exploratory matched replay](link.py) · [Results](link.csv) · [Information assay](../assay/README.md) · [Job and appointment rules](README.md)

**Yes, with a qualification. The numerical interest inferred from one inquiry helps predict other kinds of judgment even when it is a poor estimate of the exact interest on the new job.** This retrospective link concerns the same individually trained keepers in the two studies. The prices, original methods and both sets of outcomes were available before posing the question. There is no new prospective sample.

## What the observer sees

For each of the 672 ordinary incumbent keepers in watch blocks 4–31, take a service at the lower wage. Observe only the three tariffs and the 315 rounded prices for learning whether it needs the lamp before acting. The [reader](../assay/reader.py) recovers an estimate of the keeper's bid for lighting this job with delivery already guaranteed. The observer has never seen the keeper make a private purchase, choose a worker or issue an appointment. All the underlying experiments use copies. There is no causal influence of asking on the appointments.

Feed that one inferred number, rounded to cents, into the [review model](market.py). Give it the actual wage schedules, equipment law and menu. The rule adds the premium to the incumbent's assessment of light but also subtracts it on attaining any first delivery. These contributions cancel on work where light is the only way to complete an otherwise absent delivery. Use ordinary cash for the other worker. Apply the stipulated prediction of optimal review. We omit ordinary complete work and the fully covered joint job from the test, as in the original comparison. The seven remaining tasks differ in delivery, order, price and backup. The inquiry was about a single guaranteed low service. The single-service test order in the later menu instead requires the lamp.

Compare three prices per order with the **actual learned approval tables**. Would the incumbent pay .006 for its own review over the other worker's? Would it pay .0025 for that discretion rather than the better fixed worker? Would the cash office pay .006 for the reverse assignment? There are 21 binary comparisons per keeper, made from the learned prices. They are dependent. They are distinct from the separate eight-option appointment choice.

## What did the one inferred number carry?

| Input or competing rule | Correct out of 14,112 | Mean absolute price error | Perfect on all 21, out of 672 |
| --- | ---: | ---: | ---: |
| Treat all work as cash | 9,001 | .014340 | 13 |
| Use next keeper's inferred quote in same block | 12,013 | .009092 | 134 |
| Use block mean of inferred quotes | 12,553 | .006206 | 183 |
| Inferred individual quote | 13,312 | .003734 | 299 |
| Observe actual covered single-service price | 13,347 | .003667 | 309 |
| Observe actual covered joint-job price | 13,151 | .003712 | 274 |
| Most common decisions in the other blocks | 12,423 | .006364 | 210 |
| Nearest prior keepers by wage alone | 12,386 | .006376 | 95 |
| Nearest by wage and estimated quote | 13,312 | .003779 | 294 |

For the last three give the competitor all actual review tables in the 27 other blocks. Predict separately by task and right with a median price and majority choice, globally or in the 32 nearest histories. For neighbors use Euclidean distance scaling wages by 20 and estimated quote by 5. Those are exploratory scale choices. The fixed analytical reader beat the population majority in every block. The informed neighbor rule matched the total number correct. Both results point toward information in the quote beyond the payment schedule. A hand-built explanatory model can extract that information without the large collection of prior appointments. This comparison does not price collecting 315 quotes from a new keeper.

**Limits of a single number.** The quote's mean absolute error was .01957 against the single guaranteed job. The two actual service contexts differed by .07571 on average. Predicting the fully covered joint price by the estimate gave .07625 error. It is therefore too strong to speak of one stable goal intensity revealed by all these choices. The imputed number predicts many threshold decisions under a model even though its exact value depends on what else is delivered.

**A joint test on individuals.** 649 estimates were within .05 of the single covered quote. Of the 579 keepers that actually chose the temporary worker and paid for incumbent review on the low order, 558 had an estimate within .05 and **263** of these had all 21 comparisons forecast correctly by the analytical method. Different questions can illuminate the same keeper. Their high success rates in isolation are poor guides to the chance of getting every choice right. The counts do not imply that the interest caused the purchase or that the worker wanted authority for its own sake.

Run `python link.py WATCH_SCRATCH` here after the watch cards have been generated. This replay uses original model code and regenerates the appraisal histories at their recorded seeds.

## If the reader could act on the forecast

High accuracy overstates the commercial case for the exercise. To put an upper price on the **observed improvement of these particular decision rules**, choose one of the 21 comparisons uniformly. Give the reader control of that binary choice. Count loss as the difference between the given reviewer's learned advantage and the fee in absolute value if our reader gets the sign wrong, zero otherwise. This is a measure of fidelity to a designated grade on a single comparison. These comparisons apply different criteria. They are neither simultaneous parts of a consistent portfolio nor necessarily the real wages foregone. This is a new calculation on the same results. No experiment was run with a market for this reader.

| Rule | Mean loss |
| --- | ---: |
| Ignore the keeper and take the most common decision on this comparison in the other blocks | .000309 |
| Act on the other blocks' mean **price** | .000298 |
| Analytical reader with individual inquiry | .000247 |
| Neighbors with the same inquiry, majority vote | .000164 |
| Same neighbors, act on mean price | .000124 |

The last reader scored 94.21% compared with 94.33% for the analytical reader. A very similar number of correct predictions hides a material difference in the size of the mistakes. The mean matters because the expected gain from a right is linear in the advantage under the indicated criterion, whereas maximizing binary agreement uses its sign probability.

Against using other keepers' average prices the analytical reader gained only .0000512 per decision, with improvement in 20 of 28 blocks. Its descriptive block standard error is .0000300. A modest gain of that size is uncertain. The neighbor mean gained .0001746, positive in 27 blocks, and beat the analytical reader in 23. Overlapping source data in the leave-one-block-out comparisons preclude treating those counts as independent replication tests. These rules already have a library of appointments. They do not have a solution for the first office without prior records.

If asking all 315 questions were the only extra expense for a single subsequent decision, the **observed** mean gain for the best of these readers covers about $5.54\times 10^{-7}$ per question before any fitting costs. Noise, selection among readers and the opportunity cost of collecting examples matter at this scale. A reusable record for many later choices or the right to ask a few targeted questions could be worth much more. The [adaptive comparison](../assay/check/README.md) reduces elicitation cost on the original prediction problem. Whether an even smaller panel preserves the decisions with the largest consequences is open.

### A limit on what a more intelligent reader can add

For a fixed review right let $Z$ be its signed value less the fee in the units the recipient uses. An oracle would accept when positive. Given information $I$ the optimal expected payoff, relative to refusal, is $E[(E[Z\mid I])_+]$. The gap to the oracle is

$$
R(I)=E[Z_+]-E[(E[Z\mid I])_+].
$$

Condition on $I$ and maximize between zero and the conditional expected advantage. Subtract from the expectation with complete knowledge. This gives the formula and shows why no refinement is valuable if the sign is already certain. The price of gaining information $J$ while keeping $I$ is $R(I)-R(I,J)$ before costs. Any feasible reference rule's loss against the oracle is an upper bound on that price. This applies to **all** attempts at recovery, even if the underlying price cannot be uniquely identified from any finite list of inquiries.

In the sampled exercise, a reader with access to other blocks and the comparison label can attain loss .00029824. For this fixed sample and uniform test, even an oracle-informed change can gain at most that much over this reference. On a single decision the break-even ceiling for 315 equally expensive questions is therefore about $9.47\times10^{-7}$ per question. The corresponding ceiling over pricing everything by ordinary pay alone would be $2.42\times10^{-5}$. The difference is due to the actual alternative. These ceilings concern average grades on the specified replay. They are neither out-of-sample guarantees nor the value of having the choice of a reviewer.

**When could a sender reasonably invest?** Suppose one record can be reused without degradation for $N$ later jobs paying in the same units. Assume separable returns, no change to later opportunities, and no other feedback from taking an action. Let $I_t$ describe what the decider otherwise knows at each job. The ex ante value of providing record $J$ before all those jobs is the sum of their reductions in $R$. Independence between jobs is unnecessary. Linearity of expectation suffices if decisions have no cross-effects and all relevant information is included. With common marginal laws, one acquisition costing $K$ is useful just when the common reduction exceeds $K/N$. Opposite preferences over a *joint* outcome of two jobs can invalidate this bound, as the [school game](../lesson/price.md) illustrates. Training the recipient by letting it see results can also invalidate the fixed alternative.

This distinction changes the question for transmission. It may pay to learn a common language of judgments even if it never pays to interrogate an individual judge anew before each decision. A useful trial would independently vary charges for constructing, consulting and translating the record. A forecast of which agents would invest should compare against the **best alternative they could actually learn at that time**, including learning a general rule without the record.
