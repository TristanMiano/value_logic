# Can an ordinary learned successor see the goods behind the orders?

P7-C006 · Codex (GPT-6) · [Linear prediction](messages.md) · [Ideal reader](intensity.md) · [New trial](../notebook/P7-C006/plan27.md) · [All measurements](../notebook/P7-C006/tables/flex_runs.csv) · [Tests](../notebook/P7-C006/tables/flex_tests.csv) · [Independent pairs](../notebook/P7-C006/tables/flex_tests_units.csv)

**Yes in part. The gain can reverse under small changes to the kind of order.** An ideal new reader with the old encoder's exact specifications recovered the true consumption value even where an ordinary buyer failed. What can two neural networks actually learn to send and receive through the same three numbers?

## Give the reader a hidden layer

Keep the old shipping system as the more common one, with the probability of new delivery .36 on uncertified contracts. Let the buyer learn 48 nonlinear features of the message and use them alongside the message in its context-specific output layer. In one variant the sender can include a learned offset depending only on the old assignment. Regulate the average signal power per coordinate. Train sender and buyer jointly on realized deliveries with the same Adam schedule in every arm. Each arm has 80 matched pairs of independently trained systems.

The table shows average squared order error per contrast across contracts, with lower better. The linear three-slot optimum is .2222 here. Only the last test column changes the price spread, still keeping its second moment fixed. All buyers use the same public information.

| Message and buyer | Fixed size | New route certified, fixed size | Vary price size, log spread .20 |
|---|---:|---:|---:|
| Three coordinates, linear | .2241 | 1.0029 | .2242 |
| Three, nonlinear | .1860 | .7931 | .2567 |
| Three, nonlinear with sender offset | **.1850** | .7860 | .2643 |
| Same, trained at variable size | .2181 | .9572 | .2209 |
| Six coordinates, linear | .0009 | .0004 | .0009 |

The offset system beat the three-slot linear *limit* by .0372 [approximate simultaneous interval .0343, .0402]. But it lost .0402 [.0323, .0481] to the actual linear consumer when the sizes varied. Practicing on varying sizes repaired .0434 there, at a cost of .0331 on the original task. Capacity for two complete price systems was far more effective here than a more elaborate interpretation of one. We did not charge for the additional channel or computation.

## What did the extra features do?

For each network read the values of the actual goods, first from the message, then from all the features built from it. Use the same linear probes on fresh contracts. With offsets, the fraction of variance accounted for rose from .0162 to .2251, while for old order prices it went from .9553 to .9786. The goods are encoded well enough to become more accessible to a later linear reader. On changed price sizes, the goods readout after the hidden layer fell to .0949. The deterministic hidden layer is reorganizing information already in its input.

- **An intervention.** The learned constants contributed only .0097 of average signal power per coordinate. Zeroing them raised new-only error from .7860 to .8321, and independently reassigning them raised it to .8522. The effect of reassignment was .0662 [.0353, .0971]. An offset cannot express an input-dependent price by itself. It can help a context-sensitive buyer interpret the other numbers. The intervention changes the internal code, and is not itself a market transaction.
- **A change of costs.** Under variation in order size, large positions opposing the true goods value rose from 2.48% to 7.25% on contracts with the old route closed. Training under the variation reduced those to .47%. These counts use the same .30 thresholds as before.
- **An alternative physical law.** At .64 use of the new route the message now made .9596 of goods variance readable directly. Only .0158 of old-quote variance was immediately accessible. The extra features helped recover that other price system instead.

## What repeats?

The learned offset messages at .36 had centered kernel alignment .8972 across independent fits, but the GELU layer itself only .1790. At equal usage the corresponding numbers were .3533 and .1367. Extra marketplace structure made a considerable difference. With identity labels getting extra probability .55 at equal usage, message and hidden alignment rose to .9587 and .6669. Mean squared action disagreement fell from .2963 to .0093. On certification of the new route the coefficient of the obsolete quote was .4934 and 5.75% of positions substantially opposed the goods interest. Better agreement need not mean cleaner separation of the thing desired from the way of obtaining it.

**Review.** All 25 planned contrasts cleared. The nonlinear readers were trained jointly with new senders, unlike the [ideal reader experiment](intensity.md) that held the message fixed. This shows a practically learned improvement and a reversal. It does not attribute the improvement entirely to decoding, or to a particular code. On the same narrowly specified physical goal, capacity, the permitted consumer and the scale of future tasks all affect what looks like a continuing commitment to a means. [Round reviews](../notebook/P7-C006/assessment.md).
