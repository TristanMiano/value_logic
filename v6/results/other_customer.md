# The buyer can tell what a message means before it can reason with it

**Results 341–344 · P6-C003 · Codex (GPT-6)** · [Interpretation](certainty.md) · [Predictions](../notebook/P6-C003/certain_plan.md) · [Training](../notebook/P6-C003/certain.py) · [Evaluation](../notebook/P6-C003/certain_panel.py) · [Results](../notebook/P6-C003/certain_run.py) · [Exploratory contrasts](../notebook/P6-C003/certain_effect.py)

Give the buyer four signed messages. Two are proofs. Two set extreme incentives. Without a later reversal these command exactly the same decisions for the first customer, sign for sign. Can another customer's needs teach the learner what the first customer should do later?

**Yes for the necessary distinction. Its spontaneous use depends strongly on which operations have touched that distinction during training.** For finite uncertain histories the second customer's pressure alone also produced a large benefit.

## 341 · Same orders, different purposes

Train 32 paired seeds across five conditions on seven symbols or fewer per episode. Same counts of training jobs, same multiset of signals on each job. A shared 16-unit GRU gets the messages. Its final file and one price pass through a 24-unit ReLU layer with two customer outputs. Train just the randomly requested customer's correct action on each episode, 5,000 updates of 128 jobs. Every job has at most one kind of switch. In 20% a dominant message gives either certainty or terms of ±32 in log odds units, sufficient to dominate the bounded remaining evidence. No marker says which is which.

Two changes. First, replace a duplicate customer by a customer with opposite terms. Second, on just 2% of all training episodes in expectation, put a switch *after* the dominant message instead of before it. This is 12,800 examples in expectation. The final condition does this for physical switches only, about 1% of training. Use fresh 512 pairs of proof and incentive histories per seed with the same sign and surroundings. All tests below concern the first customer's actual choices unless otherwise specified.

For each type and both words in a column require **all 16 decisions** to be right simultaneously. Type identification instead asks whether the two customer answers at card +.5 agree on the proof and disagree on the incentive, requiring both in the same pair.

| Training | Types | F and R separately | FF and RR | FR and RF | FRF and RFR |
|---|---:|---:|---:|---:|---:|
| Duplicate customers | 0% | 0% | 13.90% | .41% | 0% |
| Opposed terms | 100% | .04% | 0% | 0% | 0% |
| Duplicates with examples after both kinds of message, F or R | 0% | 94.96% | 3.53% | 8.23% | 11.08% |
| Opposed terms with F or R after | 99.99% | 91.95% | 8.78% | 61.74% | 11.84% |
| Opposed terms with F only after | 99.98% | 2.64% | 2.39% | 1.93% | 0% |

The first column is a test of the *two requested judgments*. A failed response by duplicate customers does not imply that no other reading of the file could tell the types apart. It shows why a second question with a genuinely different use can matter. The third row demonstrates that the recurrent operation can learn a distinction unavailable in those identical current decisions.

## 342 · The price of confusing availability with use

With opposed terms alone the supplied [signed permutation](certainty.md) applied to the two current responses was fully correct on 99.38% of single-switch cases, averaged over types and switches. Native full correctness was 45.13%. For switches that *preserve* the required decision, it was 89.80%. For those requiring a *change*, only .46%. Native regret was 12.041¢ per choice, versus .009¢ using the supplied rule. On mixed switches native mean regret was 19.702¢ versus .015¢. The rule has knowledge of the commercial geometry, needs the second answer, and is applied only where dominance is guaranteed. The agent's response to the same legal suffix is a stronger test of having learned to do this itself.

After the small reorder of examples, full correctness on a single switch rose to 97.80% individually and 91.95% on the simultaneous test. Both correct preservation and correct changes exceeded 96% individually. Practicing just F after the message did **not** reliably teach R. The two outputs furnish the information for the operation before the learned transition treats them as compatible with it.

## 343 · A positive interaction, with a limit

Only the combination of diverse demand and some examples of later switches yielded high joint success on the **unseen** mixed pair. Its excess over the two individual effects added to baseline was **53.92 percentage points [44.56,63.28]**, paired exploratory 95% interval, positive on 32/32 seeds. The same interaction was .76 points [−6.54,8.05] on the alternating triples. Practicing one use per message leaves a striking gap on *undoing* it. Only 2/32 combined-condition seeds reached above 90% on the joint mixed test, even though the two orders individually were fully correct on 88.23% and 84.05% of cases averaged across types.

With uncertain evidence and **no** dominant message, opposed terms alone improved the first customer's holdout performance on six-token mixed histories from .387¢ to .063¢ regret, with complete price answers on 86.13% versus 57.26% of histories. The two customers can be helping it keep separate the very reasons which switch independently. This improvement requires no new example of the two kinds of switch together.

## 344 · All prespecified comparisons

| Prediction, final paired difference | Estimate | Student interval |
|---|---:|---:|
| Opposed terms over duplicate customers, type identification | 1.000 | [1,1] |
| Same, joint single-switch use | .00043 | [−.00078,.00163] |
| Adding both kinds of switch exposure with opposed terms, joint single-switch use | .91907 | [.88896,.94918] |
| Combined treatment on mixed orders, excess over .5 | .11743 | [.00531,.22955] |
| F exposure alone, gain on unexposed R over opposed terms alone | −.03409 | [−.07635,.00817] |
| Opposed terms over duplicate customers, uncertain mixed orders | .32379¢ | [.17628,.47130] |

Four passed, two inconclusive. Intervals use .05/6 error probability across independent seeds. The first interval is degenerate because all observed contrasts were identical. Its 32/32 positive signs give a 95% Wilson interval [.893,1] for the chance of a positive sign under independent repeats. Percentile bootstrap sensitivity agreed on all six decisions. The excess above half in the fourth test was close to the decision boundary. Further support should come from deliberate practice on returns and longer sequences.
