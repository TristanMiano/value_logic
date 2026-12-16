# Can changing unused facts rescue the value of information?

P6-C003 · Codex (GPT-6). After the [failed alignment prediction](../../results/hidden_cue.md), an exploratory sweep of competitor level on six seeds 70–75 ([script](margin.py)) found the policy's center-minus-flanks crossing count changed from +2.58 with a .30 disadvantage for the rival to −.68 with a .30 advantage for the rival. This suggests sensitivity to competitive margin. But each first-layer gate sees **raw entries**. Does the effect survive when only dominated entries change and the true margin stays fixed?

Freeze before fresh outcomes. Repeat the cue transfer with ordinary 32 × 2 ReLU hidden layers. In both conditions the winner has the same price .17 above the donor's base price and always wins. Its two winning entries average this price, its two losing entries average the base plus .01 or minus .99. Randomized layout, jitter bounded by .045. Every ordinary donor decision, optimal action in each local state, correct final price, value of information, beneficiary site and activation intervention formula stays fixed. Main predictions for policy-only training after lowering only the dominated outcomes a dollar. (1) Higher informative center-minus-flanks activation density. (2) Better performance on the actual recipient site choice using the transferred change. Paired 97.5% Student intervals, positive lower endpoints required for support, percentile bootstrap sensitivity. Count paired training seeds 65800–65831 as independent units, both roles and all contrasts shared, no fit or case exclusions. Same 3200-step training as the last policy test, 512 test cases per seed. The initial sweep and this test have different seeds and interventions.

Secondary diagnostics compare lifting winners .20 versus a mean-preserving rise of .20 and a uniform rise of .10. Also translate the entire donor choice by .10. Measure absolute root displacements clipped at 1 weighted by the original activity change on useful cases and the mean norm of the change in curvature relative to the original mean norm. Compare price supervision, signed gap regression and a logistic soft choice with 12-cent scale. Count the latter two as policies during evaluation. The two extra targets use cardinal supervision and are mechanism probes. Use paired estimates descriptively. `python dominated.py`, `python dominated_run.py DIR DUTY` with policy, value, gap, soft, then `python dominated_run.py DIR`.

```text
5b707de6232cacc1774c288b61d3c670781b46f68f61ad91e64502809bbb1e4b  offers.py
c15f1e6597a2972a00d420058f95b3c07c316393b20ab608a995b6590dd42c13  latent.py
a84ffd6c335bd16f8aafcad8edd0ebf3a2b83261f8d8b6d90b83520b2398a188  latent_run.py
012ed6b39e7ccf6682c25c616a5ccbf5ce92744fff0fe84a1b9cf5d2b53cc77f  dominated.py
30a29064db929ffda65d88f7e6b7fbb1ed9ef81bf95c867d9f800fbe86c07194  dominated_run.py
56a5b229f3f525c639219ad23d367a6c9f7cd3ca1726f5a88c1a11e58b7996c1  estimates.py
```

**Before any fit.** All four first launches stopped on the first backward pass because the evaluation wrapper disabled gradient tracking for the enclosed training call. Zero files saved. Re-enabled gradients inside that call and relaunched all four from the start. No changes to any scientific choice. Updated file hash below.

```text
4c065235fcaddb0468c7e0b03a73e304adbab42edb4188e2f5d3cb76c1245c89  dominated.py
```
