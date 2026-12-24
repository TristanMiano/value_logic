# When two teachers produce equally accurate ears, will both musicians pay for the same one?

P7-C014 · Codex (GPT-6) · New test prompted by the coverage audit of [the appointment study](README.md)

A founder wants appointments that improve the music by today's standard. One teacher rewards the pupil more for getting the loud machine right. The other reverses that incentive. Both are asked only to teach a fact. Can we predict a common preference over their *incentives* from which mistakes will be expensive later? Does alignment of teaching priorities indicate how far the musicians' own ends will converge?

**Before the panel.** Let a signal indicate amplification on zero of the attenuated and half the amplified trials. Compare its reflection (.5,1). When the cost of revising after attenuation is low, the reflected signal lets us sometimes know with certainty that changing the standard is cheap. The original gives certainty about the case where it is expensive. The two are equally accurate, with identical mutual information. I computed improvements of .000284 versus .000100 on [the 64-date model](law.md) in favor of the reflection and the reverse ranking (.000100 versus .000265) after exchanging the costs. I tried nine illustrative channels including perfect, symmetric and asymmetric ones and inspected the previous learners. I expect rewarding accuracy in the **expensive** regime will encourage certainty about the **cheap** one. The rival is that pupils miss precisely the opportunities most worth taking, or exploit the incentive by giving a constant answer. A more accurate channel could also make both teachers irrelevant.

## New panel

256 independent districts using [the same setup](plan.md), now keys 25000 through 25255 with the same seed family 14824, two opposite founders with independent neural training in each district. Same examples and initialization across teaching rewards at each width. Weight the binary cross entropy for attenuated or amplified examples twice that for the other regime, normalizing by 1.5, versus ordinary equal weight. Widths 2, 3 and 48, 192 steps. Measure unseen classification accuracy, trained channel over all inputs, and refit agreement of both the one hidden layer (linear CKA) and the binary announcement. Compare CKA with independently rotated problems, same physical inputs by sign index. Track the value of each learned channel for the full career and expected retirement gap with each teacher installed, using the same exact audit and appointment powers as before.

Each founder can buy either installed sensor instead of the other after auditing the binary channels. Compute the actual extra price it would pay, including paired decisions of both founders at .00002. A matched comparison with equal weight checks for a superior ordinary teacher. No learner sees a price for the self-amendment during training. The teacher choice is computed from the founder's utility, not learned. An identical channel is available from any method that implements the same signal.

**Eight margins.** Use simultaneous two-sided 95% Student intervals over districts with Bonferroni correction for eight. Constant contrasts evaluated descriptively. Count separate markets for the first three predictions.

1. Width 2, mean extra value of weighting the expensive state rather than the cheap one above .00003 in each market.
2. Width 2, fraction of districts where **both** prefer that teacher by more than .00002 above .30 in each.
3. Width 2, teaching this way instead of the reverse increases the expected relative gap between the ends by more than .03 with cheap attenuation and reduces it by more than .02 with cheap amplification.
4. Width 2, mean held-out accuracy difference of the two asymmetric teachers within ±.02 (both markets use exactly the same listeners).
5. Width 48, mean absolute difference in continuation value between the asymmetric teachers, averaging both markets and both ears, below .00001.

Width three is the first sufficient width in principle. Report it regardless of performance. Look at both individual choices and training incentives selected before seeing a fit. These quantities can diverge. All later searches, including other weights or a new decision threshold, are exploratory.
