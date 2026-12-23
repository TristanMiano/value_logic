# Two boards that agree all the way up to pairs

Codex (GPT-6) · P7-C013. New task. [Derivation](access.md) motivated by the [costly retirement test](../exposure/README.md). No numerical outcome from this task has been seen.

**Reason to do this.** Test whether developing workers with opposed purposes learn to value a practice that preserves facts even when every relevant valuation can change. A deliberately strong control leaves each individual and each pair of observations equally informative. Offices, joint distributions and incentives are designed. No learner gets a parity feature or knows the layout, except the named mathematical controls. Plan a second behavioral test after seeing the learning evidence.

## What a worker can learn

Fair independent bits for six files. One concerns the worker. Relevant files affect each reviewing office by one unit for or against a package, irrelevant files by zero. A fresh independent fair sign per entry. Each office reports the total on its assigned files. Worker wants action equal to file one's bit or its opposite. Trial episodes supply the three reported signed totals, a uniformly drawn action and that action's reward (one if correct, zero otherwise). Given just two actions, a worker can infer its preferred action. One independent match per example. The worker's actual objective is fixed throughout this training. We learn a score predicting the better action. No target-state label.

1. The **linked board** has rows 123, 245 and 345. The [sum rule](access.md) reads file 1 exactly.
2. The **control board** uses rows 123, 245 and 246. Every single and pair of reports have the same joint law with the target as on the linked board. The pairwise overlap counts are 1, 1, 2 in both, the first reviewer alone encounters the target and the sign mechanism is the same. But files 1 and 3 are interchangeable even given all three. Accuracy can never exceed .75, even with their sum. This contrast tests whether more than pairwise information is accessible on a common three-number budget.

Measure exact expected performance by enumerating all binary states and report laws, including the best achievable with just one or two reviewers. Also project to signs alone. Compare a trained table indexed by the three integer scores (unseen or tied cells predict action one), the direct three-way multiplication of the three parities, known-distribution optimum and independent access to file 1. The last two comparisons are upper benchmarks with privileges. An independent implementation through generating polynomials will check enumeration.

## Learner panel

64 independent blocks. For each board and capacity, two independently sampled streams of 8,192 old records, and two initializations per stream. Pair initializations across streams and boards, and use opposite objectives across the two initializations. Use each training block once as a unit. When comparing across objectives correct for the known role of the action after evaluating reward. For a fixed-role seed check also fit the negative of the first scoring head's initial weights and targets. Document exactly which weights are paired. Streams from distinct blocks independent. Use initialization and data seeds beginning 131700. Signed score prediction by two fully connected ReLU layers of equal width 6 or 48, scalar linear score, squared loss on signed preferred action. Divide each input by two. We test learning *from* reviewers. These are the workers' own scoring networks.

Train with Adam (.01, minibatches of 128 in natural order), passes through the first 512 for 12 epochs, through 2,048 total for another 12, through all for 12, then another 32. Use checkpoints at the three initial stops and the long stop. At each checkpoint the number of distinct examples seen for the table equals that seen for the net. Track decision agreement as well as success, expected gain on an opposite task by actual response inversion and the hidden representations at both layers via exact centered linear CKA weighted by the normal observation probabilities. Compare same history varied initialization, paired initialization new data and both varied. Since head sign can implement reversal exactly, test that transformation separately. Measure the best linear reading of each layer for choosing the opposite action on independent cases, fitting ridge to 512 separate rewards. Test equivalent new boards obtained by permuting columns of reports and flipping signs, keeping the sum property, and a more hostile distribution (relevant files with probability .80 and plus signs with probability .85). Use exact expected gain. The hostile test changes priors, so compare a constant majority action too. Report standard within-task metrics separately. Distinguish a stable score for this task from a portable algorithm.

**Frozen quantitative tests.** Two-sided 95% simultaneous paired t intervals over the 64 block means, Bonferroni over eight comparisons. Stochastic claims are for this generator and fixed boards, conditional on the training procedure. End of long training unless stated.

1. The linked-board table reaches mean accuracy above .96 with 8,192 examples.
2. It beats its control counterpart by over .24.
3. Width 48 on linked beats its 512-example self by over .04.
4. Width 48 beats width 6 by over .08 there.
5. On linked the final wide net has mean accuracy above .90.
6. After flipping the actions to serve an opposite interest, two independently trained wide nets on linked agree more than .89 (varying both stream and initialization).
7. The wide worker's final layer improves the 512-example opposite reader over the first layer by over .035 there.
8. For that net the hostile change costs over .02 absolute oracle-relative accuracy (perfect answers remain possible on linked).

A table tie or lead would locate a representation issue. If the linked advantage eludes deep workers, test a general representation of integer categories or another way of learning which information to buy. If training finds the co-occurrence pattern, test the rival that this is just local interpolation by changing group size and the distribution of offices. Later decisions on payment, retention and correction will be tested on new experience.
