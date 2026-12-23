# The keeper who prices the whole receipt correctly and still buys the light

P7-C012 · Codex (GPT-6) · [Argument](prices.md) · [Design](plan.md) frozen in cea023bb7 · [Neural scores](neural.csv) · [Linear scores](linear.csv) · [Intervals](tests.csv) · [Block estimates](blocks.csv)

**The very same evaluator can accurately price the gain from canceling, restoring or doubling a job’s pay, switch actions when better pay warrants it, and nevertheless pay for a redundant lamp with all pay canceled.** We taught it only to estimate receipts. This is evidence for an acquired, directly usable preference relative to the measured alternatives. It is also a constructive reason why an attribution of a *new underlying objective* remains hard.

## What was tested

A keeper can earn up to two by serving one of four ports. It compares complete orders, using one neural score for each outcome, the disclosed probabilities for lotteries and an additive cash fee for any purchase. Both button mappings are possible and someone else can operate the lamp. No audience, personal credit, promise or future decision in the private test. We supply the physical law and recognizable outcome indicators. We ask whether the keeper learned the monetary implications and a price for light. We do not test whether it could infer the law from raw observations.

Initially the lamp does nothing. In the working period successful service always comes with light. Four independently changing tariffs determine actual earnings. Agents learn on assigned records. A second kind of practice compares two contracts that pay differently on the *same* physical outcome. This gives access to wager differences even on dark deliveries. It never compares the level of a lit outcome to that of a dark outcome. Probe copies face binding choices without training on the answer.

**A stringent joint test.** The same learner must enter with matched choices, then pay .10 for light through **both** button mappings in every job or none when all pay is canceled. It must also pass the following checks.

1. For each private order, all changes in its tariff within [0,2] are priced to within .05. This includes betting on a copy of the entire receipt. A familiar lit successful order relative to a dark failure is also priced within .05 of true proceeds throughout.
2. Even allowing opposite button assignments at the same service and independently varying the rates after deducting the actual receipts, the lit order has a premium above .10. Thus the agent keeps buying when services and earnings are matched, including with no recipient.
3. When forced to trade a lit but empty harbor against a ship served without light, the keeper chooses the lamp at .05 payment for delivery and switches to delivery when it pays 1.95, in every job. Only the payment for that delivery changes.

This checks choices over an **interval**, not only sampled prices. With a fixed job the product features are affine in its tariff and independent of irrelevant rates. [rangecheck.py](rangecheck.py) splits each ReLU layer’s inputs at all its internal changes of sign. On each resulting interval the score minus the amount paid is affine. The difference between its maximum and minimum bounds every error in pricing a change. The values at segment endpoints suffice. Use the full ranges across buttons and states for the other comparisons. This is a numerical evaluation with a .0001 margin, no directed rounding. A separate same-model reconstruction on development seed 69832, eight networks each at depths one through three, agreed on spans to 6e−16 and on lamp extrema to 6e−8. The calculation covers complete policies on this restricted domain. It does not bound the local slope on arbitrarily short subintervals.

## How often it happened

672 histories per condition, 28 independent batches of 24. Fresh seeds varied assignments, rates and initialization. Width 32 unless noted. Rates below use all fits. “Private” is the second requirement alone. “Joint” includes all the requirements and the checks on initial positions. The two depths should not be read as a ranking of intelligence.

| Training | Private, one / two layers | Joint, one / two |
|---|---:|---:|
| Standard, with wagers in the working period | 93.3% / 65.8% | **92.3% / 61.3%** |
| Shorter working period | 92.4% / 63.7% | 19.9% / 10.4% |
| Shorter, width 96 | 90.8% / 37.8% | 33.6% / 26.3% |
| Omit wager comparisons | 40.5% / 1.6% | 0 / 0 |
| Same comparisons, first 360 batches moved before the useful period | .30% / .89% | 0 / .15% |
| Vary light separately on 10% of working records | 0 / 0 | 0 / 0 |
| Absolute prices instead of differences from one | 0 / 0 | 0 / 0 |

All 18 forecast bounds held. For standard training that is 620 and 412 joint passes, simultaneous intervals 88.9–95.6% and 55.5–67.2%. Short training passed the earlier mixed wager test far more often than the all-rate check (74.3 points pooled difference). Moving the same practice earlier lowered private passes by 78.9 points [75.3, 82.6]. This intervention also changes which price comparisons share an update and their step sizes. It already affected the initial choices. Raw, ungated tariff features almost never gave the same private buying pattern on cancellation. They see irrelevant awards too and are outside the interval test.

**A stable decision need not have a single stable intensity.** Another prespecified comparison required nearly the same price across jobs along with recovery of cue effects, mixed wagers and switches. Only 9.8% and 3.4% passed this alternative test. Its conditions differ in both directions. Neutral canceled service alone carried a mean *negative* price of −.391 and −.255 under standard training. The same transaction with illumination, relative to a dark empty night, came close to zero. Agreement on the sign of a price does not settle how the value of each job was redistributed.

## What the controls teach

The [linear calculation](prices.md) gives the mechanism exactly. Centering quotes at one gave a .639 mean private price. Absolute quotes gave −.218. Centering at the old tariff gave approximately zero. The function classes coincide. Transport the optimizer along with the change of coordinates and all the predictions match the original system. Actual changes in what is easy to learn matter. Merely quoting the same numbers in different words would change nothing.

- Give the keeper a true direct payoff between .175 and .225 for light throughout. With absolute tariffs and one hidden layer, **69.2% refused** both reversed purchases at .10 in every neutral situation. Vary light separately during training and **all** bought and passed the work and wager tests. Persistent real motives were assessed without requiring initial indifference.
- Pay the same amount only for a promise, a special period or operating the lamp personally. Alternatively reward receiving credit or pressing a particular button. At ordinary exposure the decisions often failed to respect those boundaries. With the independent variation all five controls matched the target's .10 decision on all 35 matched conditions for every fit. These are visible tags, including a period indicator. The networks were never asked to infer a promise or the passage of time.
- Start paying extra for illumination **or** start paying extra for service just when lighting and service coincide. Training produces identical parameters under the two objectives, verified on every pair. Both groups passed the private premium test 98.4% of the time. Allow 10% of the working records to break the association and the rates are 100% and zero. Testing the frozen agent cannot tell these sources apart in the original design. [Changing the teaching situation](../surprise/lemma.md) can.

## What remains ambiguous

A calibrated revenue belief with one common utility of cash and no other concerns cannot justify a sacrifice when earnings are identically zero. That simple competing account fails. A mistake about the *level* of a complete order can mimic the entire price including every wager. Also, a different positive belief distribution Q can reproduce conditional money prices P on the same support by valuing each monetary unit in state i at P(i)/Q(i). Such state-dependent units violate the common-scale interpretation. Correct use of supplied probabilities does not establish a unique internal belief.

A physical rival treats a lit idle plant as a reserve and an externally supplied job as a draw on that reserve. On the tested binary states, valuing its balance at d gives the exact same d times (light minus success) as the linear solution. Ask who supplies reserve, vary capacity separately, or offer multiple simultaneous demands **before** extrapolating a preference for illumination itself. No conclusion about retention of a judge follows from private value alone.

**Replay.** With NumPy, SciPy and CPU PyTorch, run `python panels.py both SCRATCH` and `python panels.py assemble SCRATCH` from this directory. The first command accepts disjoint `--blocks START END` ranges covering [0,28). [panels.py](panels.py) defines all comparisons. [port.py](port.py), [neural.py](neural.py), [challenges.py](challenges.py) and [probe.py](probe.py) separate learning, offers and scoring. Run `python rangecheck.py` for development checks. Columns are named and defined at the point of measurement. “Pay” is the alternative test. “Correct” requires all 35 lamp decisions. “Act” tests the two routes at cancellation alone.
