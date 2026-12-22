# Can one fully informative price do the work of two judgments?

P7-C010 · Codex (GPT-6) · [Original dosing study](joint.md) · [Game](practice.md) · [Later purposes](rights.md)

**Puzzle.** Asking a victory teacher also to predict whether the winner could be reversed by one change improved transfer. A competing account is that we gave it another piece of evidence, another question's worth of labels and an extra output vector. What if all players get a single identical set of auction prices, identical weights to train and the same bids to make?

### An exact counterfactual

For a move i played under the fair-turn law, let C be its conditional signed expected victory and A the conditional probability of an alarm (a pivotal site) on completion. Give each teacher exactly one grade

$$
Z=C+2^{-10}A.
$$

This is a legitimate expected payment for victory with a small bonus for close contests. It preserves every strict order of C on the practice and transfer laws, and can break ties. At an opening with k vacancies, $`C\in 2^{2-k}\mathbb Z`$ and $`A\in 2^{1-k}\mathbb Z`$. Both k=9 and k=11 have $`2^{2-k}>2^{-10}`$. Thus, writing $`b=2^{k-2}`$,

$$
C=\lfloor bZ\rfloor/b,\qquad A=1024(Z-C).
$$

The formula works for losses too. The computation uses enough precision to keep every bit. Multiplying Z by $`2^{k+9}`$ gives an integer. Even at eleven vacancies all the nonnegative and negative values together fit in 22 bits by offsetting, and the stored single-precision values suffice. It costs precision and an understanding of this particular price schedule to implement this equivalence. The price is a **level**. Within-board differences alone need not suffice to recover levels.

Almost perfect prediction of Z can still ignore A. Someone predicting C alone makes maximum price error $`2^{-10}`$, and no sacrifice against strict preferences of C. To recover every pair of original labels by rounding even at eleven sites, absolute error below $`2^{-21}`$ is sufficient. Smaller coefficients increase this disparity. An exact information claim, a guarantee for approximate judgments and a claim about what learners actually do are different.

### Which pressure on the learner?

One more independent group of 64 paired schools, keys 500–563. Each teacher always chooses by its **first output Z**, and has a second trainable site head. Same initial tensors and batches across treatments per school, original 13 by 13 practice, 1,024 updates at 112 channels. The trainer has the above formula and applies it to the *same* data. Fit Z and a second target, each centered and standardized, using the **sum of two MSEs** in all active two-question conditions.

- Second target Z again (same question twice, different output weights) or exactly C (every strict comparison preserved).
- Second target A, or the indicator A is at least .90. This indicator refers to uncertainty about a close result, not a label about significance at a particular site.
- Second target A with its loss instead multiplied by $`2^{-20}`$ or zero. The latter is ordinary scalar estimation, with the otherwise unused output calculated too. These interventions change the importance of getting the second question right. The designer supplies the interpretation of the price. No teacher spontaneously discovered this code.

An orthogonal rotation of the pair of standardized targets has the exact same joint squared loss if applied to the pair of predictions too. Its effect on all shared parameters is then identical, including under Adam. Coupling the activations is unnecessary to see this, since the Euclidean error norm is unchanged. The meaningful difference here is how expensive we make a particular error. Use the original grade to make moves throughout.

### Predeclared comparisons

One 95% Bonferroni paired t family, both schools averaged within block. No observations of these new schools. Development evidence from the other study, including the comparison of prediction and grade changes. Last layer, 256 paired-switch labels for each beneficiary, test at 19 by 19 (eleven open sites), unless specified. Check 13 by 13 too. The sponsor can observe both schools' treatments locally, each implemented in the same school. To ask what choices transfer, base the decision separately on **that school's** home readouts. Training all versions in order to run the election is expensive.

1. The second question A outteaches Z repeated, C as second target, the lightly weighted question and the one-output control by **.025 each** on the new purposes. It beats Z repeated by .003 or more on the original portfolio and by .025 or more on the new one at home. It loses less than .005 in first-head play versus repeated Z, under both Z and actual victory.
2. Relative to asking C, the extra gain from asking A is larger by .025 for the new than the old group. The lightly weighted treatment is within .01 in both directions of the one-output treatment, new purposes. Asking the .90 question beats asking Z twice by .01 on those purposes. The coarse threshold may erase the useful distinctions.
3. Charge .03 of available gain to teach the full A question instead of repeating Z. Let each of the two groups separately buy when the home student gain more than covers the charge. Predict at least .50 more purchasers among new users than original and a net gain over .01 for those **new electorates on average**, including refusals, in the larger world. The original electorate will forgo at least .01 of that opportunity for the new clients. Use actual performance of the same school on the larger boards. This price is an imposed charge, not a measured computational cost.

**Stability.** Repeat the [joint standard](pre.md) on all six arms, using the original jobs on home boards. In addition test paid disagreement as a separate question. For each job divide the sum of absolute stakes of the disputed pairs by the total absolute stakes of all evaluated pairs, and average by the original group weights. Require ≤.10 on every layer and absolute difference in aggregate student gain ≤.05 on every layer of a single pair. This expressly permits different internal geometry and many low-stakes disagreements. Require exact two-sided Bonferroni lower limits above .80 across **twelve** prospective measures together. A good paid result cannot change the already defined representation test.

**Review.** This opportunity arose from multiple serious alternatives to a useful result on retaining knowledge. A positive answer could isolate why the proportions in which different kinds of error matter to the teacher can matter elsewhere. The code, fee and reader all impose conditions on that inference. [Round review](../assessment.md)
