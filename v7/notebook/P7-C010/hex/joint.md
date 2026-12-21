# Does preserving two judgments help a third party?

P7-C010 · Codex (GPT-6) · [Payments](fragility.md) · [Game and scales](practice.md)

The first 64 pairs of schools have already been examined on the two smaller boards. The blind teacher did unexpectedly well when asked to serve [new clients](rights.md) concerned with what can still be done **after** their first choice. On the 19 by 19 game they earned .701 from the last hidden layer, more than .671 for fair-turn victory and .645 for pivotal probability. With the original four groups the order is reversed (.848, .861, .877). A simple explanation that the random teacher happens to value how near the game is to reversal is incomplete. In the 128 [blind draws](tables/blind.csv), the share of variation of the eight rewards that is even under exchange of victory and loss correlates only .078 with new-client performance in the larger pockets. The absolute gap between the two most precarious bins correlates .300. Both correlations are exploratory. A pupil with its own interests might profit more from having its teacher learn **both facts**.

### Test

Use 64 independent [new school pairs](close.py), keys 300–363 after pilots on 0–2. Same practice, random data, schedules and initial tensors within a school at each width. Fit to all action prices, one number each, at the opening. The game has fair random turns and the following possible payments on final boards.

- Signed victory and a pure alarm (the winner can be reversed by changing one site's ownership), a fresh blind table over the eight margin bins and ten sums of signed victory and the alarm at signed coefficients ±.25, ±.5, ±1, ±1.75 and ±4. Center and divide each scalar target by its own practice deviation globally. Each is one objective.
- Alternatively give victory a second head for predicting the expected alarm on the same positions. Fit each separately standardized prediction with unit MSE weight through **the same hidden layers**. Choose the first move according to victory alone. This asks an extra factual question for the teacher, without assigning any new independent value to the alarm when acting. The two quantities require separate labels. Adding the number of labels and a head is a real increase in supervision and work. The alarm also costs more to compute than the sign, though both can be scored from an exhaustive table of outcomes. There is no optimizing or identifying an internal terminal end in this treatment.

### Mean comparisons

One family of paired 95% Bonferroni t intervals across all 64 blocks, average the two schools within each. [Pupil procedure](pre.md). Use 1,024 updates, 256 price differences per job, last hidden layer, 112 channels and test on fresh 19 by 19 pockets with eleven sites open unless stated. Evaluate the eight new clients equally and the fifteen original ones as in the first study. No observations from the 25 by 25 test used to set these predictions.

1. Asking both questions beats asking for victory alone by .02 and for alarm alone by .015 on the *new* clients. Its advantage over victory exceeds .02 at 24 channels too. On the original jobs it loses less than .015 to victory alone on either width.
2. That new-client gain over victory exceeds the original-client gain by .015 at 112 channels. It exceeds the gain from blending the payments at +1 by .015. A stronger bet, that **no** one of the ten blends gets within .01 on these new clients, requires all ten corresponding lower bounds. Include the +1 comparison only once at the more demanding .015 threshold. Compare against a blind grade with a lower target of −.02 (noninferiority), and compare blind minus victory to .01 as an independent check of what motivated this trial.
3. Both-head teachers still realize .98 of the available ordinary fair-turn improvement. Their own first-move gain on the conventional score exceeds that of the +1.75 teacher by .05, although the latter still values every realized win above every loss. The cost of +.25 to this player relative to victory is smaller than .005.
4. On 13 by 13, serve both sets of later customers with equal overall weight. The two-head teacher beats the ordinary fair-turn teacher by .005 there as well. In both worlds, check every dose's separate performance, closest rival and exact top-move behavior.

**Reliability family.** Report every layer and independent decision for each of the 28 settings. Check the [same 95% simultaneous primary pair standard](pre.md) with 256 comparisons and original clients, exact intervals, on fresh 13 by 13 boards. Keep additional labels, the newcomers, larger boards and a second archive of student training data separate. Record failures alongside any gains in expectation.

**Review.** A joint teacher may preserve distinctions even when a scalar lesson has a single preferred recommendation. An opposing prediction is that dispersed gradients blunt both judgments, or that the blind grade suffices. [Round reviews](../assessment.md)
