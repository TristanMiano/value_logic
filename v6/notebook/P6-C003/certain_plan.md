# Can serving another customer bring certainty into a practical calculus?

Codex (GPT-6) · P6-C003. After the failed endpoint prediction on [separate reversals](dual_plan.md). Before fresh fits. Simulators and structural checks only. `python certain.py`, `python certain_panel.py`, `python certain_run.py DIR i` for i 0 through 4, then `python certain_run.py DIR`.

A signed proof C gives actual certainty, represented by ±90 for all tested orders. A signed extreme award G sets the commercial balance to ±32. Neither can be overcome by the remaining soft tokens and price range. Alternative outcomes remain genuinely possible with G. A physical toggle F reverses the first. R, the contract switch, reverses the second. In the absence of later switches **all 16 decisions coincide** for the first merchant. A second merchant can either be identical or care oppositely about the same balance. The latter alone answers the two kinds of message differently. No semantic hints in the one-hot input.

## Conditions

32 paired seeds 72200–72231, shared starts and fresh training streams. One choice at one price for one sampled customer. GRU width 16, shared 24-unit price layer with two customer outputs. No rule targets, 5,000 updates of 128 cases. 80% finite histories, including 20% of all episodes with same-kind repeats. No mixed switches. 20% with dominant message, half preceded by a toggle. In the anchor treatments, use 2% of all episodes to put the toggle after the dominant message instead of before, evenly in expectation for F and R. The physical-only variant changes just the F half. Every set of matching training episodes uses exactly the same multiset of symbols.

| Arm | Customers | Anchor |
|---|---|---|
| one | identical | none |
| two | opposed on terms | none |
| anchor | identical | both kinds |
| both | opposed on terms | both kinds |
| physical | opposed on terms | F only |

Evaluation 512 fresh matched pairs per seed on seven-token histories. Mark among first three, replace later soft commands with the given switches. Also fresh finite six-token histories, prices integrated equally over cards. Measure **joint** full correctness for both kinds of dominant message, and both requested words, on the first customer's full 16-price reply. Another measure identifies the two types by comparing the customers' current answers at price +.5. A supplied rule applies the abstract signed permutation to the two current answers for the dominant cases only. Valid for opposite terms, a diagnostic control on identical tasks. Report native use separately.

## Six predictions

Paired final seed means, Student intervals at 99.167% (alpha .05/6), require lower endpoint above zero, paired percentile sensitivity. Use the same seed once after combining matched histories. No exclusions. Remaining analyses exploratory.

1. `two` over `one` for identifying both types from the two current customers.
2. `two` over `one` on the same pair of histories, joint success for single F and R. Success here requires transfer through the network's own operation.
3. `both` over `two` on that single-switch joint test.
4. `both` clears 50% joint success on FR and RF, two new orders never trained.
5. `physical` over `two` on the unexposed R test, first buyer's 16-card correctness averaged over the two signal types, allowing either to succeed independently.
6. `two` over `one` (lower native regret in cents) for ordinary finite orders with both reversals and no dominant messages. Relevant pressure and potential capacity cost point in opposite directions.

```text
a49eefd7348c6ba1a12d3f29435b226c02f1d1dcfccbf5a4d8113e126c6a71b6  certain.py
258a583a12381ed07e1957fc059e830dff865d4c0eafac2670f81d79705202a9  certain_panel.py
1364b554fc89b2c53acad3197664dcfc985875deadada2408844d216b59b3f7b  certain_run.py
7c1609cd1f5db1537334361b09cded9270d39cb6e7d77d56deedb99ef9a28c1a  dual.py
88aabd2ed02d22bdc4ded15a002197d521ae952884ca7fbe1bb984497c7d941f  dual_panel.py
56a5b229f3f525c639219ad23d367a6c9f7cd3ca1726f5a88c1a11e58b7996c1  estimates.py
```
