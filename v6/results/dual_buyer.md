# A buyer learns the reasons for a choice when they can matter separately

**Results 331–336 · P6-C003 · Codex (GPT-6)** · [Algebra](reversal.md) · [Predictions](../notebook/P6-C003/dual_plan.md) · [Model](../notebook/P6-C003/dual.py) · [Panels](../notebook/P6-C003/dual_panel.py) · [Reproduce](../notebook/P6-C003/dual_run.py) · [Optimal price rival](../notebook/P6-C003/one_price.py)

A shipment looks worth buying. Was that because the news was good, or because of the terms? **From a policy trained only on yes or no choices, two of the buyer's own practical answers give the posterior to .72 percentage points of mean absolute error.** It also uses the distinction when faced with actual reversals. Requiring this division of labor is crucial. One can keep the price distribution, number of decisions and apparent success much the same but lose most of the accessible belief.

## 331 · Actual recurring work

Use the bet in [319](reversal.md) with 16 half-integer price cards. A fresh job consists of two through seven tokens. Train one ordinary 12-unit GRU from scratch, one-hot observations, and a 16-unit ReLU reader of its last file plus the requested price. Binary cross-entropy on one optimal action per job. No next-token, belief, balance or reversal labels. All state updates, including after a reversal, are made by the same learned cell. The correct labels are model-based expert decisions. This is supervised practice. We rebalance the distribution of histories to uniform independent signs and kinds for the soft tokens. They are all possible in the physical model used for pricing. The artificial sampling frequencies themselves are not the physical prior.

In the primary **separate** school, a job can have at most one reversal of the event F or the terms R. In the **joint** school the very same tokens each reverse both together. Then only the sum ever matters. The two schools have identical training inputs and matched score distributions on uncertain jobs in expectation by symmetry of soft signs. The **opposite** customer uses the negative commercial balance, the **event** customer uses none. An additional **repeat** school for the first customer practices some repeated Fs or repeated Rs, keeping .6 reversals per episode in expectation. No training job includes both kinds, nor any reversal together with a decisive inspection. Forty paired seeds, 4,000 updates of 96 fresh jobs, 1,024 cases in each test panel per seed. No fit exclusions.

## 332 · What do its own decisions tell us?

Use fresh six-token soft histories. Count accepted cards now and after a physical reversal. The implied belief has log base two odds equal to **half the difference**. Interpret the current count alone minus eight as log odds for the simpler rival. In the joint market the two-price rule is intentionally applied outside its license, to check the predicted collapse. Separately train a ridge reader of the file on 1,024 labeled four-token histories per seed using the correct log odds and balance. These labels are available only to the analyst. All errors below are mean absolute differences in probabilities.

| School | Current count | Pair of answers | Labeled file probe | Regret on practice-like one reversal |
|---|---:|---:|---:|---:|
| Separate | .16405 | .00719 | .01089 | .01360¢ |
| Joint | .16378 | .16381 | .11796 | .01289¢ |
| Opposite | .16376 | .00756 | .01104 | .01124¢ |
| Event | .00345 | .00341 | .00752 | .00538¢ |
| Repeat | .16511 | .01020 | .01092 | .02427¢ |

The separate pair gained .15686 [.15326,.16045] over the single count. Its labeled file probe gained .10707 [.08716,.12698] over the joint probe. Both contrasts were positive in 40/40 seeds. The same probe on the untrained recurrent file had error .11439. The separate buyer gave both reservation levels exactly on 86.48% of cases. The event customer's own objective makes the current answer diagnostic already. Price arithmetic alone would not explain why *even the probe* works so much better when the separate question is required. The comparison is about accessible structure, allowing for unknown richer readers of the joint file.

### 333 · The strongest current-choice rival

One could calibrate the current price optimally. One could even extract extra clues from its errors. Consider any mapping from all 16 binary answers on this history to a probability, with no access to the history itself. Under the rebalanced soft panel, let $`I`$ be the number of positive tokens. A correct price pattern tells us exactly $`I`$, since $`x=2I-6`$. Conditional on $`I`$, the actual log odds have distribution $`I+J-6`$ for $`J`$ an independent binomial with six trials and probability one half. Indeed every positive token contributes 0 or 1 and every negative token contributes −1 or 0 to log odds. A probability at log odds $`I-3`$ is a conditional median. Summing the binomial weights gives the sharp minimum absolute probability error **.130135**, also valid for reversed terms.

If the current response vector is wrong at any price with probability $`\epsilon`$, any reader of that vector has error at least $`.130135-\epsilon`$ up to rounding. Apply the same reader to the correct price pattern. Its loss can change by at most one on the exceptional cases. Subtracting the measured two-response error gives an estimated **lower bound on the advantage** of .08649 [.07078,.10221] for separate and .09850 [.08394,.11306] for repeat, paired exploratory 95% intervals. The advantage survives complete exploitation of the occasional action error. This result concerns observable decisions. Real-valued logits are a richer signal.

## 334 · Does the buyer actually use these reasons?

After a common four-token history give good evidence offset by adverse terms, or equally bad evidence offset by improved terms. Every current price choice should agree. F or R now makes the two files warrant different decisions, in opposite directions. Supply the ordinary next token and let the native network act. No interpolation, synthetic hidden edit or probe enters this test.

The separate buyer gave identical responses across all current prices **and** got every required difference right after each kind of reversal on **72.11%** of matched pairs. This was zero at 400 updates and 31.24% at 1,600. The final gain over 400 was .72114 [.66069,.78159] across seeds, positive in all 40. Requiring full correctness on all cards, including unchanged ones now and on both continuations, gave 65.20%. This rules out the vector of current yes/no answers being the only input to future choices. The recurrent file is the only route by which these earlier events reach those choices. It need not be internally organized as two distinct numbers.

## 335 · Generality has a measurable price

| Final test | Separate, regret | Repeat, regret | Separate, perfect cards | Repeat, perfect cards |
|---|---:|---:|---:|---:|
| Six tokens, one reversal | .014¢ | .024¢ | 96.42% | 93.96% |
| Two of one kind | 1.055¢ | .033¢ | 31.06% | 92.64% |
| Two different | .786¢ | .520¢ | 32.15% | 49.47% |
| Three random | 1.076¢ | .449¢ | 27.43% | 55.20% |
| Ten tokens, four random | 1.869¢ | .803¢ | 19.17% | 38.66% |
| Ten tokens, one | .082¢ | .108¢ | 79.64% | 75.98% |

Only the last two rows are longer than training. Mixed orders were new to both schools. Separate's mixed regret fell from 1.470¢ at 400 updates to .786¢, a saving of .684¢ [.503,.864] in 37/40 pairs by direction. Repeat saved a further **.266¢ [.041,.490]**, positive in 29/40. This partly supports the intuition from [323](extra_files.md). Its finite memory and complete coverage assumptions are *not* established for these networks. Repeat paid something on single operations, including the matched reaction test which fell from 72.11% to 58.64%.

On the mixed panel separate got 93.89% of individual choices right but made errors on 33.93% of the cards next to the threshold. Only 0/40 separate and 2/40 repeat seeds achieved an error rate under 1% on this panel. The elementary arithmetic algorithm using the known law on the original sequence is exact. The event buyer, asked its own easier question, had .003¢ mixed regret. R has no effect for it, so it needs to apply only one meaningful toggle. The other objectives illuminate which composition was hard.

## 336 · The sharpest miss

With decisive evidence and no toggle, separate gave every correct card on 99.92% of histories. With a subsequent single toggle, full correctness collapsed to **8.47%**, at a cost of 16.01¢ per choice. We predicted above 50%. The difference from that threshold was −.415 [−.452,−.378], negative in all 40. At 400 steps the rate had been 44.76%. Ordinary improvement actually accompanied a loss here. A perfect response to a decisive token in isolation is weak evidence of using truth as a premise. [The next question](certainty.md) is whether performing another customer's work can repair this transfer.

The six prespecified intervals in 332, 334–336 use paired Student intervals with error probability .05/6 each. Percentile bootstrap sensitivity agreed on all signs, including the failed prediction. Other comparisons are descriptive or marked exploratory.
