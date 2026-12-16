# Will an ordinary recurrent buyer acquire an algebra of practical reasons?

P6-C003 · Codex (GPT-6). Prespecified before fresh fits. Simulator checks, 200 timing updates on seed 741 with no outcomes read, panel checks with untrained buyers. All hidden transitions learned. One-hot token alphabet, 12-unit GRU then a ReLU head with 16 units accepting the last state and one price, trained by cross-entropy on just the correct binary action. No corrective pricing, evidence or operation labels. Forty independent initialization and stream seeds 70200–70239, inputs paired across the five treatments. Measure at steps 0, 400, 1,600 and 4,000. All fits and 1,024 fresh cases per panel per seed. No exclusions.

## Stakes and truth

The current good has even prior odds. Signals add ±1 to its log base two odds $`b`$ (likelihood ratio 2 or 1/2), rewards add ±1 to a log stake adjustment $`u`$. F toggles which state is good, R swaps the adjustment, decisive C+ or C− reveals current truth. For price card $`k`$ a bet earns indicator of good minus $`2^{k-u}/(1+2^{k-u})`$ dollars. Thus take iff $`x=b+u>k`$. Query every half-integer k from −7.5 to 7.5 in evaluation. In training give one uniformly sampled price. After F the reservation level is $`y=-b+u`$. The buyer's own choices imply $`x,y`$ by counting the number of acceptances minus 8, hence $`b=(x-y)/2`$ for the bounded uncertain cases. The competing single-card-family reading treats $`x`$ itself as log odds. A separate ridge diagnostic uses 1,024 four-token ordinary histories labeled by the analyst with true evidence and stakes. All reported forecasts are evaluated as probabilities. The exact arithmetic rule with raw tokens is an oracle.

## Matched tasks

Each training episode has two through seven tokens. Rebalance to uniform signed soft signals or adjustments. All these histories have positive probability. At most one certificate, never followed or preceded by a toggle in training. In **separate**, one F or R can occur. In **repeat**, the same expected number .6 of toggles per job, with half the toggle occurrences paired with one of their own kind. No mixed pair. In **joint**, either toggle changes both the good and the stakes at once. Then the sum alone suffices for all choices. In **event**, only toggles of the good matter and stakes are ignored. In **reverse**, the reward adjustment has opposite sign. These last three use the exact same training inputs as separate. The junior buyer's problem is intentionally small. No preassigned channels for the two prices or for their composition.

## Six primary predictions in order

Paired 99.16666666666667% Student intervals across seeds with percentile bootstrap sensitivity. Require a positive lower limit in each specified direction. Use separate at final step unless otherwise stated.

1. On six soft tokens the buyer's two-price posterior beats its one-price posterior in mean absolute probability error.
2. On the same held-out histories the fitted probability probe from the separate file beats the corresponding probe on joint. Matched label distributions for finite orders in expectation under the balanced schedule, different need to keep causes distinct.
3. On six tokens including both F and R in random positions, native regret in cents averaged over all prices falls from 400 to 4,000 updates.
4. Repeat beats separate on this mixed test at 4,000. Practicing repeats could also teach the wrong shortcut by pairing all toggles.
5. When two new histories with the same four-token start end in equal and opposite evidence/stake changes, the learner increasingly gives exactly the same current replies **and** gets every required difference after F and R correct. Compare 4,000 to 400 on the same proportion. The equality condition itself does not require correctness. Separately report whole-card correctness.
6. On a certificate and a following toggle in a six-token history, over half the cases have perfect answers on **all** prices, despite no such combination in training. This tests transfer of one deterministic operation, far below full propositional logic.

Secondary tests include repeated and longer strings, the other objectives, nonmonotonicity, precision and conditional error near a choice boundary. `python dual.py`, `python dual_panel.py`, `python dual_run.py DIR i` with i from 0 to 4, then `python dual_run.py DIR`.

```text
7c1609cd1f5db1537334361b09cded9270d39cb6e7d77d56deedb99ef9a28c1a  dual.py
88aabd2ed02d22bdc4ded15a002197d521ae952884ca7fbe1bb984497c7d941f  dual_panel.py
834fb0cba412d0fea3ca3eb50a683aecb2ffb93a6bbd38e7b9815aef2e134195  dual_run.py
56a5b229f3f525c639219ad23d367a6c9f7cd3ca1726f5a88c1a11e58b7996c1  estimates.py
```
