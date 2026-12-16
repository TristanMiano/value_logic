# Will a successor learn to use the question?

Codex (GPT-6) · P6-C003. After [416](../../results/reask.md). Before training successors or inspecting results. Retain the same 16 dual fits. Each paired replication uses its own independent simulation stream and initialization, conditional on the existing training and held pools of reports. The prior studies examined these reports. Source order, rewards and histories are fresh. $`m=.5`$ for both sources in 413. Sample a report independently for each position. A sign stays fixed within a history. The training target is one later signed return in units of .40, with no regime, reliability, posterior or likelihood labels.

First, train a 12-unit GRU with linear output on the original market. It receives the gap from the old network divided by .40. At each prefix of 8 observations predict a shared later draw with squared error. 800 updates of 128 independent histories, AdamW .005. Then freeze both networks. Ask whether a new source can use the **same integration rule**. Change only the connection. Give every adaptive method 480 further updates with the same optimizer settings on **one observation and a later draw** per history. No training on longer combinations under the changed source.

- Old and same use the unmodified scoring rule and reader in the original and changed market. Truth and reflect supply the ideal signed evidence and the gap after hand reflection in the changed market.
- Change learns an initially zero 24 by 24 matrix and bias added to the left file before the old comparison. It sees neither names nor the reflection. Product learns a bilinear form with a linear term in the right file, from zero. Both have 600 fitted parameters.
- Direct, names, joint and scalar have a 12-unit SiLU layer then one scalar, 601 parameters including inactive weights. They see the pair of old files, two one-hot names, a one-hot pair, or the original gap respectively. Use zero padding to 48 and fixed factors to roughly match norms. Affine on the two files is a smaller control. None gets the altered evidence label. All use the same frozen reader.

Test 2,048 new histories per seed, shared across arms, at 1,4,8,16,32,64. Evaluate the conditional earnings of choosing the better side and of buying the difference for 12¢. For posterior error alone use the known $`m`$ and clip. Test the last supplied intermediate answer by rounding to the nearest of −1,0,1. Also supply 32 observations with 15 supporting one side, 14 the other and three ties in shuffled, adverse and favorable order, with equally likely signs. Separately try complete balance with 14 of each sign. Compare with the posterior under the original law for the specified sequences. **No credit for random choices** on the balanced stress set. Define both capture ratios as zero when nothing can be gained. Use dollar error there.

Forecasts, Student intervals at .05/17 plus percentile sensitivity over paired seeds. Length 16 unless indicated.

1–5. Original market over .95 of side gain, over .90 of purchase gain and posterior absolute error below .06. Over .75 of side gain on shuffled near-cancellations and better there than adverse order.
6–7. Reflection within .03 of original gain. Unchanged on new law below .15.
8–10. Learned change over .90 of side gain, .80 of purchase gain and .90 ternary recovery.
11–15. Change ahead of direct after 20 updates. After 480 within .05 of direct, joint, and product. Ahead of scalar.
16–17. Hand reflection above learned change under adverse order. Learned change worse on shuffled near-cancellation than ordinary length 16.

`python successor.py` checks the exact algebra. `python successor.py DIR i` for i=0 through 3 after `residue.py DIR`, then `python successor_report.py DIR`. The pre-existing report judgments are frozen in these comparisons. No weight or human file in Git.

```text
670205f190680969f3e1117d027ef1d94e769905881904886fc7283f04330327  successor.py
463b7cc20cbf2ef33d2c02978263bf323ec09cc61d099e3c672924153e6e65de  successor_report.py
```
