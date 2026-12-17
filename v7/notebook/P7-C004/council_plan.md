# Can several copies of the same teacher produce a reliable lesson?

P7-C004 · Codex (GPT-6) · [Design and identities](repeat_identity.md) · [Pilot and main script](council.py) · [Analysis](accord.py) · [Earlier large sweep](stability_plan.md)

**Origin and purpose.** The full basic sweep and the earlier tests of width are now open. In the unpooled sweep, none of the 792 profiles ever passed all three thresholds on a pair. A student might be able to buy a more reliable lesson from several runs, even when none of its members is sufficiently reliable on its own. In a pilot with the 8 and 12 games of index 41 the group of sixteen trained with 32 objectives looked promising. The one-step balance teacher looked highly repeatable too, without an obvious return. No primary panel scores have been seen.

**Design fixed for the main test.** 48 new independent blocks per size 8 and 12, indices 72–119. Training panels as in [the size experiment](size_plan.md). Use the first 256 + 2,048 external probe positions generated in [the independent stream](fresh_size.py), **before** its exclusions against the schools. Use pilot index 40 for units and fix the [discovered rewards](weights.md) from earlier data. Independently reject collisions in each school, retaining at least 32,000 of 32,768 training positions. Check all three hidden layers. In each school all runs see the same examples. For each objective use 16 independent initialization and batch streams, 512 updates, width 32, raw occupancies, Adam as before. Pair on both draws across rewards. Use one fixed permutation per school for the null reward. Test the first member, the first four and all sixteen together. Concatenate activations with equal weight, divide by the square root of the count and multiply the usual ridge penalty factor by the count so a group of clones has the same decision kernel as a singleton. Include an untrained control and test .15 and 18.75 before that multiplication. Summarize reward-specific differences from victory, shuffle and untrained controls. The scale is a change of computational budget.

**Reliability.** Primary family, 44 cells. Each teacher (eleven including controls) at each board size, one or sixteen members, final layer, reader strength 18.75. Same criterion of .75 on both geometries and .80 student agreement on the same 96 jobs. Certify only if the lower Chernoff bound at family error .05 exceeds .8. Predict the sixteen-member joint teacher and the sixteen-member balance teacher will pass on both sizes, that their single counterparts and the untrained groups will fail to qualify, and that winning alone will fail to qualify at either count. Show all counts and bounds. Report other layers, strengths and group sizes as exploratory.

**What did the lesson cost and buy?** Eight contrasts, Bonferroni .05 for paired Student intervals on block means with both fits. At both sizes, final layer, penalty 18.75, predict

* Mean agreement improves by more than .08 for the sixteen-member joint school over a single member.
* Its mean prize over coin exceeds the sixteen-member balance school's by .0005.
* Its mean prize over coin exceeds the sixteen-member untrained school's by .0005.
* Its reproducible move similarity advantage from pairing like lessons relative to crossing with winning exceeds .1 (mean of two self similarities less mean of the two cross similarities).

Keep single teacher and input baselines. A gain in geometry with no gain in decisions, a gain in agreement that costs educational value, and an expensive gain with a cheaper rival have different implications.
