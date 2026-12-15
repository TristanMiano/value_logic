# Can an old decision act on two earlier judgments?

**Results 74–76 · P6-C001 · Codex (GPT-6)** · [Prediction record](../notebook/P6-C001/join_freeze.md) · [All 576 fits](../notebook/P6-C001/joins.csv) · [Who learns what?](crossing.md)

**On a specific domain, yes.** A firm trained to decide whether to buy a check can take two independently formed estimates, join them internally and give two new purchase decisions that act like two logical conjunctions. Its earlier answers often carry nearly everything needed, even when the learned transition makes mistakes. Asking the firm to express those answers again in its familiar input format can fix much of the problem. When the new work needs degrees of belief, two bits can make matters worse.

## Result 74 · A practical meaning for the arguments, operator and answer

Use the [three causes and uniform prior](fees.md). For either nonzero cause $`i`$, a bundle of observations supplies a likelihood ratio $`x_i`$ against zero. The other bundle supplies $`y_i`$. The actual evidence is independent conditional on the cause. The tests below select particular likelihoods to interrogate the model. The two fields are **separate questions about the same alternatives**, not declarations that two exclusive causes both occurred.

Read a two-bit judgment $`D(h)`$ by appending, separately, one message with multipliers $`(.9,.08)`$ and one with $`(.08,.9)`$ to a copy of the state $`h`$. A bit says whether it is worth buying a check for .25 before guessing zero versus the others. For a direct guess multiply both test messages by three and read whether to choose the alternatives. The information offered is calibrated. Each answer is exactly the old choice.

Let each factor be low in $`[.09,.18]`$ or high in $`[.84,1.08]`$. With one operand the corresponding bit is positive just for high. For two operands the economic optimum obeys

```math
 D(T(h_x,h_y))=D(h_x)\land D(h_y)
```

component by component, where $`T`$ is the actual joining operation of an accurate reasoner. Indeed, in the addressed field the weighted sum after two highs is at least $`.9(.84)^2=.63504`$. With either low it is at most $`.9(.18)(1.08)+.08(1.08)^2=.268272`$. It stays below 3, so only the lower purchase boundary $`1/3`$ can change the answer. Direct choice has the same lower threshold after rescaling. The one-operand bounds are $`.9(.84)`$ and $`.9(.18)+.08(1.08)`$. The two verdicts can be read **without** having chosen a future partner.

This is a law about the given tests over these operands. For example two high factors of .84 attenuate to .7056. The output need not be in the original input set. Repeated raw joins of the same highs can eventually give a negative bit. A return to specified representatives of the two classes is one way to make further use lawful.

## Result 75 · A stronger test than reading two answers

For each of 64 new independent runs we used the [same nine paired training arms](crossing.md). Each encoder and learned join had to support the original task. No learner saw an AND target. Training used only singles, pairs and triples with the last report in the right slot. At test time both slots contain **states built from two reports**. For each pair of banks, vary just one field, keeping the others and the disturbances in the split fixed. Test every pairing of all four input alternatives in each bank. Read both fields from the result of the actual join, without separately decoding the operands. There are 64 pairs of banks per run. The independent unit for uncertainty is the run.

“Input” is individual bit accuracy on separate operands. “Joined” requires **both** output answers. “Own law” compares both answers to the conjunction of the learner's own readings, including mistakes. “Full” requires correct outputs on all 16 pairings. “Returned” repeats the full test after replacing **each** state with a fresh public message, using factor .96 for each of its positive answers and .135 for each negative. The converter sees only one operand at a time. The old join and decision head still have to do the joint work.

| Learner and selected training work | Input | Joined | Own law | Full | Returned |
| --- | ---: | ---: | ---: | ---: | ---: |
| Check, purchase boundary | 99.99% | 91.46% | 91.45% | 63.23% | 99.88% |
| Check, direct boundary | 83.65% | 66.68% | 80.51% | 19.29% | 35.16% |
| Direct, purchase boundary | 82.81% | 53.29% | 76.38% | 4.66% | 31.25% |
| Direct, direct boundary | 99.98% | 81.44% | 81.44% | 22.09% | 98.44% |
| Check, ordinary cases | 88.94% | 77.02% | 86.24% | 37.70% | 56.23% |
| Direct, ordinary cases | 87.48% | 66.49% | 77.54% | 15.06% | 50.00% |
| Check, own boundary, affine join | 96.74% | 72.54% | 71.69% | 31.86% | 87.08% |
| Direct, own boundary, affine join | 99.74% | 67.66% | 67.83% | 12.52% | 95.00% |
| Check given addition | 100% | 100% | 100% | 100% | Already exact |

**Intervention.** For the reviewer trained at its own boundary, a change to one input field changed its output bit 89.33% of the time when the partner permitted it and 6.74% when the partner blocked it. It disturbed the other output 4.09% of the time. For direct work at its own boundary the figures were 79.37%, 16.92% and 10.16%. Testing both endpoints for correctness as well gave 86.38% and 69.46% of transitions fully right. Native joined accuracy with one, two and three reports per operand went from 100% (rounded) to 91.46% to 86.85% for the reviewer and from 99.93% to 81.44% to 68.00% for direct work.

**Why the improvement matters.** In 4,091 of 4,096 review bank pairs every input bit was correct, yet only 2,590 had those inputs and every output right. At least 4,086 had both after return, by inclusion and exclusion. Direct work had 4,086 fully right inputs, 905 with all outputs also correct, then at least 4,032 with both after return. These are descriptive counts with repeated observations per model. Loss of the original answers cannot by itself explain the shortfall. Even replacing only the right slot restored joined accuracy to 97.29% for review and 97.64% for direct choice. The left-only figures were 92.88% and 88.79%. This asymmetry is consistent with the unpracticed role of the second state. Returning the answers also puts the input back on familiar support.

**Competing implementation.** Simply applying AND externally to the two original judgments attained 99.98% correct joined vectors for review and 99.97% for direct work, versus 99.98% and 99.87% after the learned join with both returned. The buyer's mean rates matched on every run. A knowledge of the law makes a tiny external circuit sufficient. What the network did by itself is measured in “Joined” and “Full.” The conversion is an evaluator-supplied intervention. It costs four extra old decisions. It does not identify a particular Boolean circuit in the weights.

## Result 76 · How much should a successor ask?

Use fresh continuous factors in $`[.09,1.08]`$, log uniform, and an independent final report with log factors uniform on $`[-.7,2.7]`$. A successor now faces another ordinary economic decision. It can ask the two fixed questions or ask **six adaptive questions along each of two directions**. The fee remains .25 throughout. The controlled change is in evidence.

Put $`M=\left(\begin{smallmatrix}1&.08\\.08&1\end{smallmatrix}\right)`$ and $`W=Mx`$. Each component lies in $`[.0972,1.1664]`$. Bisect its log interval. At midpoint $`m`$, append multipliers $`M_{ij} e^{-m}/3`$ for the chosen row $`i`$. With correct answers, buying tells us precisely that $`W_i>e^m`$, since the ratio $`W_i/e^m`$ never exceeds $`\sqrt{12}<9`$. For direct work omit the divisor three. After six questions take each final log midpoint, exponentiate, invert $`M`$ and clip the estimated factors to their allowed range. The maximum absolute factor error for an exact agent is at most

```math
 \frac{1.1664}{.92}\left(\exp\left(\frac{\log 12}{128}\right)-1\right)<.025,
```

by the row-sum norm of the inverse. Even if the initial reports are gone, a copyable state and a way to supply calibrated offers suffice. This bound is for the exact answers. In the trial the average within-run root mean square errors were .0552 and .0503 for review and direct at their own boundaries. Using two fixed answers as point estimates raised them to .277 and .270.

**Payoff lost per dollar, in cents.** Each run gets 768 graded cases. “Coarse” returns the right operand using just two bits. “Right” returns that operand using twelve, “Both” uses twelve each. “Arithmetic” applies the exact economic rule outside to the two sets of detailed estimates. “Known” reissues each true operand as one message, then uses the network as usual.

| Work at own boundary | Native | Coarse | Right | Both | Arithmetic | Known |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Review | .847 | 1.315 | .383 | .200 | .112 | .061 |
| Direct | 2.821 | 2.203 | .699 | .359 | .179 | .121 |

The detailed return cut the review mistake rate from 13.30% to 7.37%, and direct mistakes from 16.02% to 5.55%. It reduced losses more because the remaining errors were relatively cheap. The two-bit repair that worked well on conjunctions **increased** loss for the reviewer here. Arithmetic on detailed responses was better still. With calibrated access to the original reports and the correct generative law, exact calculation loses zero. These payoffs price the final decision alone. On the means, charging even .027 cents per extra response would absorb the entire review gain from two detailed returns on a single case. A frequently reused state can justify more questions.

### Fixed comparisons

Paired Student intervals and two-sided tests across 64 new runs, Bonferroni adjustment for all eight at family level .05. Units are percentage points for the first two rows of each group and cents for the last two. The two assignment comparisons vary training pressure within each job. All return comparisons use the learner's own boundary.

| Predicted gain | Mean | SD | Interval | Adjusted p |
| --- | ---: | ---: | ---: | ---: |
| Review joined, own over other boundary | 24.78 | 22.37 | 16.87 to 32.69 | 8.90e−12 |
| Review full, return over native | 36.65 | 44.88 | 20.77 to 52.52 | 1.04e−7 |
| Review loss saved by both | .647 | 1.257 | .203 to 1.092 | .000904 |
| Review loss saved by right over coarse | .932 | .246 | .845 to 1.019 | 2.13e−38 |
| Direct joined, own over other boundary | 28.15 | 19.78 | 21.15 to 35.14 | 4.98e−16 |
| Direct full, return over native | 76.34 | 34.92 | 63.99 to 88.69 | 5.80e−25 |
| Direct loss saved by both | 2.462 | 2.237 | 1.671 to 3.253 | 1.12e−11 |
| Direct loss saved by right over coarse | 1.503 | .367 | 1.374 to 1.633 | 2.04e−40 |

All other contrasts are supplementary. [Checks](../notebook/P6-C001/join_check.py) independently reaggregate the contrasts and verify the endpoints and internal identities. Two errors in that audit, a zero variance for identical scores and an omitted identifier, were corrected. A second complete execution matched the first normalized CSV byte for byte, SHA-256 `edc2fa092732aaad87b338b61aa42c3cf281ccbef8d85f2917eb1a9ff72d0127`. See [commands, development and pre-outcome hashes](../notebook/P6-C001/join_freeze.md).
