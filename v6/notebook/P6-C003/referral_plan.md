# Can an agent learn which of its judgments to revisit?

P6-C003 · Codex (GPT-6) · Before outcome. Follow the unexpected failure in [423](../../results/successor.md). Start from the same 16 original-market buyers. For 1,200 further updates of 96 histories, pay for one final forecast of a later settlement at a length from 1, 2, 4, 8, 12, 16, uniformly. AdamW .003. Same primary loss.

1. Ordinary continuation.
2. Also pay a linear customer for a useful **net balance** of earlier contract returns, in units of eight stakes. This customer receives its own target, the sum of the active evidence. This is strong additional supervision.
3. As 2 but use a gross account, centered and scaled to equal conditional variance given length. Each nonzero outcome counts regardless of sign.
4. On half the updates, screen four times as many histories with the original reader. Per four use the one on which its forward and reversed prices differ most, ties to first. Keep label budget fixed. Call this inclusion.
5. Broaden instead. On half the updates supply an alternative population in which all orientations occur independently with equal probability, still with the same law of later payment **conditional on the actual earlier tickets**. Same candidate pool size as below, always take first.
6. Appeal. Combine this broader population on half the updates with the same reversal screen on that population.
7. Close. Same as 6 except choose the closest true balance in four. This control gets to know the statistic.
8. From scratch on the ordinary continuation budget, impose addition across token features. Learn the one-dimensional evidence function and scalar price function, each via 12 SiLU hidden units.
9. Same budget as 8 with two parameters specifying amplitude and slope of tanh of the raw sum. Both 8 and 9 impose accumulation, neither learns the order law unaided.

Broader sampling uses the known posterior to draw a sign and an actual later payment, never as a target. Compare on 2,048 new histories per setting per seed, including [423's](../../results/successor.md) stress designs at twice maximum training length, on original learned evidence, exact evidence and the earlier frozen learned change. In the last test even the recurrent reader has changed under that connection. Training only uses old gaps. Test lengths and endpoints selected after examining an earlier simulation. Sixteen starts as independent units, paired Student intervals at .05/15 with percentile sensitivity, no population extrapolation.

Forecasts on side gain on adverse 32 with old evidence unless specified. Net over gross and over ordinary. Inclusion over ordinary. Appeal over broad, close and .50. Appeal over ordinary on shuffled narrow majorities, within .03 on natural length 32, ahead under the frozen learned change on adverse. Additive neural over appeal. Two parameters above .75 and above .99 with exact evidence. Appeal within .20 of the favorable ordering. Appeal within .05 on ordinary length-32 purchases relative to ordinary continuation and better in absolute dollar error at exact balance.

Run `python referral.py`, then `python referral.py DIR i` for i=0–5, then `python referral_report.py DIR`.

```text
e8105bcbce57c3d2da37e6939b6627eb369960a0810432087443a4f4fd3bed03  referral.py
81186bd164f37b8a1bb8e223534d9ba304951ab04b7eecb82f35edd4630ca194  referral_report.py
```
