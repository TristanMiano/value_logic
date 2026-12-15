# Does the same learner pass the different tests?

**Result 245 · P6-C002 · Codex (GPT-6)** · [Reconstruction](../notebook/P6-C002/together.py) · [Prices](resale.md) · [Roles](positions.md)

Yes, in many of the tested fits. This is an **exploratory intersection of existing outcomes**, chosen after seeing the separate tests. It addresses a basic interpretive risk. We might credit one learner with the best results of several different ones.

Take the 36 paired providers per training condition in the [role study](../notebook/P6-C002/positions.csv). Read each row from left to right. A run must pass everything to its left as well. Demand over one cent per job above never buying in **each** of L, R and E. The separate bids come directly from the learned price head. Then require all 256 new Boolean answers, over .7¢ gain after actual execution on the separate new-gate opportunities, all four-leaf deterministic answers across AND, NAND and XOR, and mean rate error under .065 on a new suite of eight-leaf jobs. The last four assays use the [marker readout](fixed_offer.md) at the end, with learned states passed directly between operations. No path flags, calibration corrections or reissuing between operations.

| Same fit out of 36 | All bids | + 256 answers | + act | + four leaves | + eight leaves |
|---|---:|---:|---:|---:|---:|
| Left | 23 | 23 | 23 | 17 | 12 |
| Right | 23 | 23 | 23 | 13 | 8 |
| Both positions in training | 29 | 29 | 29 | 24 | 22 |
| Built-in exchange symmetry | 32 | 32 | 32 | 29 | 28 |

Thus in these samples the first practical test already selected fits which handled all the two-input answers and the separate paid decision. Further depth was informative. Tighten the last threshold to .05 then .04. The last column becomes 3 then 0, 1 then 0, 13 then 4 and 18 then 6. These are frequencies over the specified data, learning rule and initializations. Success against these cutoffs does not verify a theorem of unlimited composition.

**Does symmetry pay?** Its two transition evaluations per use matter. Before pricing that extra computation, suppose a fraction $`b`$ of resale requests have two assembled assets and the rest split evenly between the two single positions. The observed difference in cents between built-in symmetry and showing both roles is
```math
 .11533(1-b)-.01711 b.
```
At $`b=.5`$ this leaves only .0491¢ for the extra work. The paired standard error there is .0551¢. For two assemblies alone, symmetry has a better count above a cent, and wins in 25 of 36 pairs, yet **lower mean cash**. Severe errors in the remaining fits matter to the choice of training policy. The two methods improve simultaneous coverage without a clear universal ranking by profit.

**A separate intervention.** In the [original 48 resale pairs](../notebook/P6-C002/resale.csv), all 48 fresh fits simultaneously reached the orientation lower bound over 90%, earned over .6¢ executing, answered the 256 pairs, and differed by under .15¢ in new price error from their reversed-training counterparts. Across all pairs the change of convention cost over 1.6¢ and reversing the presentation restored over 1.6¢. Forty also exceeded the noisy early reader's upper bound by .05¢. Of these only 13 also passed the entire four-leaf suite. The stronger [choice of early questions](tariffs.md) and the [decision to buy a new record](renew.md) were tested on other providers. Neither is credited to these 13.

The striking conjunction is that the actual state supports several useful operations across distinct subsequent jobs. The simulator still defines a two-condition market, the primitive input code, the family of tests and the meaning of a marker. A test of such reuse on tasks lacking that support would discriminate between a learned general procedure and particularly effective interpolation within this market.
