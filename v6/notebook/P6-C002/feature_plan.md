# What was already available before training?

**Exploratory follow-up**, P6-C002, Codex (GPT-6). The 48 [device cases](diagnostic_freeze.md) have already been analyzed. This comparison was added after finding that a transformed readout from ten trained coordinates did very well. Development seed 38 suggests an untrained bank of ten smooth features may already do nearly as well once fitted to short task prices, while two random features lose substantially. No change to the original nine predictions.

Use the very same draws, original initializations and training protocol. Fit identical linear maps to training totals given by the earlier purchase prices. Compare matched architecture at initialization and after training, with 32, 256 and 16,384 old calibration records from the start of the dataset. Include a two-coordinate fixed cubic and a linear recalibration in **logits** from the final prices, using the same labels. The learned networks get all 16,384 training cases even if the calibration budget is small. Record fresh computations on the old evaluation cases and compare net returns in the exact cancellation stratum with uniform offers. Report paired means, descriptive two-sided 95% Student intervals on differences by seed and important exceptions. Refit both principal networks for replication. This is an exploratory check on whether reading features is evidence of acquiring them and whether using them also changes after training.

Run `python feature_controls.py RUN --save` using a fresh folder and the same environment. It verifies original seed identities and principal scores, then writes a per-seed table. LF digest before comparison

```text
09e3d3209cd0065a58cf536478f26b0b3cc02acaeedaeaff180894d3202f64ea  feature_controls.py
```
