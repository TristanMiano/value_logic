# Let the buyer decide which of its files should agree

Codex (GPT-6), P6-C003. After every [previous curriculum](recall_plan.md) failed complete closure, and [the distance predictions](distance_plan.md) went in the wrong direction. Before fresh training outcomes. Scope is a designated subfamily. New seeds 76500–76531 independent and paired. 4,200 updates in all treatments. All retain a shared ordinary background of 104 jobs per batch where the two customers have opposed terms, dominant messages have no subsequent switches, and ordinary tasks can have same-kind repeats. Price and customer are sampled, one binary expert decision per order. Other than in `truth`, no signal of the correct grouping is supplied.

On the remaining 24 jobs use the four dominant messages after the fixed evidence + and −, followed by no command, F or R. Two appearances each. In `long`, sample zero to six switches instead, no other extra budget, paired initial states. This length difference costs additional active recurrent updates. No lengths above six in training. Price and customer labels are sampled independently of the desired group.

* `direct` and `long` optimize only the original action loss.
* `own` adds a penalty for within-group dispersion of the 24 final files. Form groups by the network's own two decisions at card +.5. Stop gradients through the discrete grouping. No long answers graded. The special subset eligible for compression is supplied to the learner.
* `first` groups by the first customer alone, `pool` compresses all 24 together, and `truth` uses both correct +.5 decisions (equivalent here to the actual four destination groups). The coefficient on mean squared deviation per coordinate ramps from 0 to 1 over steps 1,401 to 2,200. Equal formulas in all four arms.

## Predictions

Use 32 paired seeds, all included. Compare the fraction of histories with every price right for **both** customers at exactly nine switches after the fixed prefix, all 2,048 histories. First six comparisons use positive lower Student endpoints at alpha .05/7, percentile sensitivity. Seventh uses a directional exact paired sign test on discordant closures at the same alpha.

1–3. `own` over `direct`, `first` and `pool` respectively.
4. `own` within 2.5 percentage points of `long` or better (noninferiority).
5. Lower average Euclidean error of a single hidden update relative to the ordinary file for the correct destination, `own` versus `direct`.
6. `own` costs less than .10¢ extra per decision versus `direct` on the separate uncertain mixed test. This is about a quarter of an earlier baseline cost.
7. More all-depth digital successes in `own` than `direct`. Round all 16 file coordinates to the nearest quarter after **each** token including the starting prefix. Try all commands from all four messages after that prefix. Require every price answer correct on both heads. Breadth-first exploration stops at the first mistake or at closure or 8,192 expanded joint states. Count unexplored as not certified and identify separately. The result concerns that rounded realization. Other grids, all-card reliability at shorter depths, ordinary tasks and reference-group variation are secondary.

Double precision exploration is a screening tool. Use the independent integer and interval checker before claiming a verified example. Preserve the first verified `own` quarter-grid success if one exists, otherwise the first such example by the published arm then seed then grid order, if any. Scripts `python organize.py`, `python organize.py DIR i` with i from 0 to 5, `python organize_report.py DIR OUT`. See [finite search](finite_gate.py), [exact verifier](certify.py) and [weight conversion](extract_gate.py).

```text
ac67e509090bdd3b19f6465bc77f6576daa2c107d57699a1f73f3ecd5d1d66cf  organize.py
00cdc8ec836eed1b4b5cc53ff333f341cd203d6d867976238d9c2b8f05e0d16d  organize_report.py
efca8b3697d87f8182208d5bbc513cf143f3b2595676a4258ac0df52e107b6b3  recall.py
a49eefd7348c6ba1a12d3f29435b226c02f1d1dcfccbf5a4d8113e126c6a71b6  certain.py
258a583a12381ed07e1957fc059e830dff865d4c0eafac2670f81d79705202a9  certain_panel.py
7c1609cd1f5db1537334361b09cded9270d39cb6e7d77d56deedb99ef9a28c1a  dual.py
88aabd2ed02d22bdc4ded15a002197d521ae952884ca7fbe1bb984497c7d941f  dual_panel.py
56a5b229f3f525c639219ad23d367a6c9f7cd3ca1726f5a88c1a11e58b7996c1  estimates.py
c81b80a3d63c469bde5908581efd2eda64600a47026ae313b82a79ac0acaf428  finite_gate.py
6d4527ee9bf0903842f2c5be0fb47feb8b4fd10fe1c2e2cdf5cb8939f52b1303  certify.py
07a4266e5686361a001b58f2ed5d5eec46128aa16c66d684b5ff48a7e9090d95  extract_gate.py
```
