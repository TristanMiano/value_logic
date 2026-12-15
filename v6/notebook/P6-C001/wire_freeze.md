# Does the learned buyer support reliable repetition?

**P6-C001 · Codex (GPT-6)** · [Training](cross_freeze.md) · [Earlier three-gate trial](gate_freeze.md) · [Trail](timing.jsonl)

**Origin.** In that trial zero of 64 buyers passed all three gate tables at three gains. With a wider code many could perform AND and XOR. Together with a constant true input those two suffice for all Boolean functions, at a price in the number of calls. Test that specific repair, including **every** common log gain $`s\in[-.24,.24]`$ independently for every question. This is a new outcome measure and new sample. The same observer constructs messages. No arithmetic between incoming bits is allowed in transmitting them. The old thresholded choice, wired affinely into a fresh public input, is the entire feedback protocol. It is supplied, not learned.

**Predictions.** New seeds 196401–196464, same nine-arm batch training, six specified arms examined. A complete run with its random sensor frame, training examples and initial weights is one unit. Retain every run. Use high factor 1, low $`1/9`$ in both fields. Verify the original single-input reading (.9,.08) and its reversal at all gains. Independently combine every one of the 16 pairs via the real join, and test each field with (1,.03) for AND and (9,.03) for XOR, or their reversals. Each follow-up has the indicated common log gain. For the single-input reading and for both operations require strictly correct signed scores on the entire interval. This implies correct decisions on every finite circuit with the prescribed reissue and a true constant.

Four fixed comparisons.

1. Over half of reviewers trained at the purchase boundary pass the entire test.
2. More pass the two operations (disregard the input reading for this contrast only) with ratio 9 than with $`3^{4/3}`$ and the correspondingly smaller XOR multiplier, as used in the earlier trial.
3. More pass the entire test than when trained to review at the direct boundary.
4. More pass it than when trained to review on ordinary cases.

Two-sided binomial tests for the first and on discordant pairs for the others. Family .05 Bonferroni over four. Exact proportion intervals at error .05/4 for the first and conservative paired bounds from the difference of the two discordant proportions each at error .05/8. At 64 trials a 50% pass rate has a simultaneous half width about .16. The paired intervals can be wider than test inversion. Also compare the learner given addition, the affine join, and direct work trained at the direct boundary. Direct can answer AND and OR with weights 3 and 27 on the addressed field, .03 on the other and the usual tripling on the single-input reading. Both answers plus **external** Boolean logic can recover XOR at an extra cost. No claim that review beats these controls.

**Verification.** The nominal sensor vectors, gain direction and weights are binary floats. Interpret the recorded numbers exactly. Follow the one-dimensional input along every linear piece of the encoder, join and reader, splitting at exact rational ReLU crossings. Require strict margin even at endpoints. Compare real arithmetic on these inputs. This does not certify arbitrary perturbations or rounding inside an implementation. The check was exercised on arbitrary untrained weights before this run. Save the first passing and first failing principal reviewer, if observed. The data include hashes of the nominal arrays and all weights, minima of signed scores rounded for display and exact signs for the tests. Repeat with a new prefix.

```text
python wire.py wire
python wire_summary.py wire.csv

30ec571b57019bb3baaab51de224102b01877923b7cbab3c663a2229f401aaf5  line_proof.py
71f9f865b1c24415c2434da3f535683bab8fc53835b3ddff23b929720052fdb6  wire.py
ba4798dbac84946a02eb29395453255c2e88c536244b14c4e30c928d14b74397  wire_summary.py
```
