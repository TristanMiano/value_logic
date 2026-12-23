# What can make it worth paying to train a worse judge?

P7-C011 · Codex (GPT-6) · [Payoff design](first.md) · [Evolutionary mechanism](../memory/README.md) · [Analysis](../memory/coord.md) · [Revision model](move.md) · [Timing predictions and related work](speed.md) · [Replay](run.md)

**The mistakes of a judge can tell its successor something useful.** A firm knows that a commercial priority might go out of use and then become valuable again. It can choose a measurement convention for training its evaluator. This affects what a successor can infer from the firm's *other* judgments after the firm has eliminated its entire direct dependence on that priority. Both the measurement and the use made of a surviving clue are choices. Here they can support two opposite conventions and a third in which no one relies on a clue. Sometimes all three persist even though the two active conventions reduce the shared proceeds.

## What the firm buys

A firm competes on its income relative to a rival. The amount of assistance it provides can be good news about the rival's payment or bad news. Later the rival's income is guaranteed independently of aid. During that period every direct coefficient on help goes to zero by [a known revision](../rewrite.md). Finally business may return on the old terms. Whoever now chooses the work knows the market except for which way aid used to matter. There is no payment for honoring any particular practice.

- **Training.** Choices are made before knowing which of 32 economies will apply. The three measurement methods contain identical factual information. They vary the degree to which random changes combine information about traffic and help. The middle method treats positive and negative deviations in service symmetrically. The two other methods introduce opposite associations, labeled −3 and +3. This changes the pattern of errors selection can leave behind. Population size, selection mechanism and number of changes are the same in all three.
- **Reading.** The receiver has a fallible recommendation from the neutral office's other judgments. This is the frozen [statistical reader](../memory/probe.py). It never gets told which training method was chosen. It can treat the recommended direction as correct with 67.5% probability, use the reversed advice with that confidence or disregard it. Prices of actual contracts determine the commercial gain. Score this at each reading even when another is best.
- **Choice unit.** Each program's regret is a mean foregone comparative income per million decisions in a stage. First measure actual additional costs under the initial and neutral jobs. Then measure the final advantage over ignoring the recommendation. Add the final advantage times the probability ρ of a return. The decision to pay for training is upstream. A reader works only if old business resumes. It maximizes those final receipts. A common account receives them once.

The [fresh comparison](tables/tests.csv) used 80 independently seeded batches, four worlds each, all 32 histories at every measurement. The 30,720 neural offices produced the commercially relevant errors. All 18 prospective comparisons passed using simultaneous intervals on the block means. Units are small. An additional fixed implementation cost of a few millionths per transaction could matter.

| Choice | Extra cost now and in the neutral period | Final gain if read the expected way | Final gain if read the other way | Private minimum return probability | Joint minimum |
|---|---:|---:|---:|---:|---:|
| −3 | 13.36 | 25.34 | −55.68 | .327 | .527 |
| +3 | 13.94 | 22.21 | −52.55 | .377 | .628 |

The last columns are [estimated thresholds](tables/thresholds.csv). The private threshold assumes a population already using the convention. The joint threshold asks whether both sides following it beats both using the center.

## Paying to stay, while preferring joint abolition

At minus three, **stopping alone loses the clue and also misleads the reader**. If the reader expects this training but the firm trains at the center, it loses 15.56 against ignoring the signal. So the private benefit of conforming at a return probability of .44 is

$$
.44(25.34+15.56)-13.36\approx 4.64.
$$

If the whole system abandons the convention, the readers also stop acting on the clue. The actual joint improvement is $`13.36-.44(25.34)\approx 2.21`$. Averaged over signs the private gain from maintaining a convention was 3.49 [1.57, 5.40] and the shared gain from abolishing it was 3.19 [1.27, 5.11]. At certainty both practices improved the common account over ignoring the signal, by 11.98 and 8.27 respectively. When the old business had only a .10 chance of returning, unilateral abandonment paid on both sides. [Full comparison](tables/effects.csv)

This is about the proceeds of the firm under alternative institutions. It need not be a Pareto improvement if readers are paid independently from the later transactions. Also, the offices learn to make commercial judgments. The measurement choices and access to a statistical reader are supplied. The equation quantifies a reason to pay for a convention before examining a process by which that could actually happen.

## Which arrangements come back?

A second test lets the same 192 writers and 192 readers repeatedly decide whether to switch. Each has a 10% chance of considering all available policies per period. They optimize one-period payoffs given the measured matrix and actual group frequencies, with occasional experimentation. Compare descent and selection where the population changes entirely by replacement. These are simulations conditional on **one estimated game**, with 512 histories per condition. We require more than 85% of both groups back on the original convention 120 periods after an intervention.

**Starting matters.** With no disturbance either established convention persisted in all runs at .44 and at certainty. Uncoordinated uniform starts always went to center, even at certainty. The existence of two better joint solutions at certainty gives no automatic discovery of either.

**Reset just one side.** In the direct revision process at .44 the original convention returned in just one of the four sets of 512 runs, once in that set. At certainty every such run returned. Under equal revision speeds the [two-choice formula](move.md) orders the outcomes correctly. Give one side ten times as many chances to change as the other and the old arrangement always returns if the **fast** side is reset, never if the slow one is reset. For selection by replacement, the response is different even at equal opportunity. At .44, after resetting readers, 59–70% of histories returned. After resetting writers it was .4–5.7%. [All outcomes](tables/ends.csv)

**Temporarily sell a reliable record.** One old choice costs the reader 90 units when used, returning about 122 before that cost. Readers initially prefer it. At a fee of 110, each established convention wins instead. In the lower-price experiment withdraw access entirely after a known number of periods and let every reader freely reconsider at expiry. Offices are myopic throughout. The [duration calculation](speed.md) predicted the following changes at equal rates.

| Return probability | Training | Estimated duration needed for change | Original convention back one period short | Back at this duration | Back three periods later in the duration test |
|---|---:|---:|---:|---:|---:|
| .44 | −3 | 13 | 65.4% | 30.9% | 0% |
| .44 | +3 | 11 | 81.8% | 38.1% | .2% |
| 1 | −3 | 21 | 52.0% | 25.2% | 0% |
| 1 | +3 | 19 | 64.8% | 35.5% | .6% |

The [boundary probes](tables/cuts.csv) assess recovery 70 periods after withdrawal. Each comparison uses a different duration of access, followed by the same observation time. All four showed over 99% return four periods short of the threshold. Even when aligned use of the clue **benefits everyone on the common account**, a temporary better alternative can move both groups durably to an inferior equilibrium.

**Review.** A pattern of training can be selected at a real cost because of what its errors communicate to other decision makers. An analytically informed choice process, fixed interventions, a particular statistical reader and a finite menu give strong leverage here. The extra information can be arbitrarily cheap in another environment. These experiments explain the maintenance and removal of costly standards more directly than how people would invent them. They do not show that a desire to maintain a concern has become an independent end.


## Does the comparison survive better readers?

The [first reader audit](review.md) pointed out that an advance subscription and asking when one needs advice are different purchases. A second challenge concerns *confidence*. The original reader considered only the direction of the clue. We fit a reader that can take the strength of the evidence into account, using a different, earlier set of offices. In [an exploratory comparison](tables/calibration.csv) it increased gross earnings to 34.58 and the shared benefit at .44 to **+1.57**. That suggested the convention might already pay for everyone with better judgment. The prospective test did **not** establish that last claim.

Out of [12 predictions](late/tests.csv) on 64 more blocks of four, 11 passed. The sign of the shared gain was the exception. At .44 the estimated shared surplus was −.48 [−3.17, +2.21]. The private gain from staying while all readers still expected adherence was +8.13 [5.42, 10.85]. The ordinary sign method gave a shared surplus of −5.53. In the comparison below, all final earnings are relative to acting for the mean of the two old directions, conditional on return, per million one-off decisions. These are new test agents and new prospective offers. [Block data](late/batches.csv) · [Group data](late/markets.csv) · [Design and proof](delivery.md)

| Training and information right | Additional final earnings |
|---|---:|
| Displaced, original clue at fixed confidence | 20.69 |
| Displaced, sign from improved reader but same fixed confidence | 26.35 |
| Displaced, improved reader and calibrated strength | 32.18 |
| Displaced, choose between improved reader and a 110-unit record once the market is known | 59.98 |
| Center, always buy the 110-unit record | 8.58 |
| Center, buy only for a job on which the old sign matters | 111.97 |
| Fully informed about sign and terms | 118.94 |

The improved reader identified only 2.25 percentage points more signs correctly. The gain due specifically to using the strength of its own evidence was 5.82 [4.02, 7.63]. The rule that chooses a purchase by market uses earlier group means. It picked the same set as retrospectively comparing the group means in this test. That is an observation about 16 paired markets, with no guarantee for an individual.

**Even a free perfect reader can lose to the right to ask late.** Only 6.01% of paired offers required the old answer to make the right decision. The [ceiling](delivery.md) on improvement over asking just then is 6.61 for the fee plus .36 lost to erroneous answers. That is less than the measured extra training cost. Even against an alternative that gets *perfect* information free after paying for its costlier training, the centered system with a record wins by 7.67 [5.82, 9.51] at ρ=1. This leaves room for only a small additional cost of archiving the answer or obtaining the right to ask. A lasting subscription and a single retrospective question on an individual occasion have different economics.

**Review of the challenge.** The shared sign change under more capable review remains uncertain. The timing comparison survives a much stronger competitor. A preference for training a more legible judge is contingent on whether one can afford to learn the relevant fact another way.

**Interpretation of withdrawal.** The [independent replay](review.md) also distinguishes the two ways an archive disappears. In the descent treatment a population starts with record mutants and remaining users fall back to the center when the archive offer expires. With direct revision, all revising readers get a fresh decision at withdrawal. The difference in persistence includes these implementation and starting conditions in addition to whether people or their successors choose.
