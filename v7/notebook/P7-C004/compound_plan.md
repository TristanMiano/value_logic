# Will a hidden common interest be rediscovered?

P7-C004 · Codex (GPT-6) · [Discovery](compound.py) · [Transfer](compound_test.py) · [Gate and assignment](broker_plan.md)

A school has two of its fitted forecasts centered over six moves. It must choose one rating rule, used oppositely, which works on different kinds of activity with very little time to adapt. It sees **an orthogonal scrambling of both scores**. It may search for any quadratic, with no access to the names of the forecasts. Individual schools know which client is to select the largest and smallest but never receive a fitness decomposition. They see mean receipts of their two clients under the selected order. One school faces a market with two remaining options. A second faces a market with six. Compare the incentives discovered and the outcome of changing market. Concealing the inputs' names preserves their two-dimensional span. Each market supplies predictions for the two relevant quantities, in fixed units, and applies the same scrambling throughout a run. Generalization requires a correspondence of the common and disputed roles, which we supply in the tests.

**Development.** Used the earlier [twelve tasks](broker_plan.md) to select the question. Tested eleven discovery rules in six pilot blocks (8×8 and 12×12, 40–42). Tested transfer between 40 and 41 on 256 positions and the eight new questions below. A large positive interaction looked repeatable across schools that received different encodings of their forecasts. It appeared to depend on market size and the signal from the common interest. Small data looked vulnerable.

**New search.** Source blocks 72–119 in each size, 48 **independent pairs** of 8×8 and 12×12 schools. Data of the preceding contest reused to train the search. Independent training population, world histories, search initialization and rotation in the two sizes. Use the first of the two fits in each source as primary. Train the search on 1,536 move sets with six tasks, aggregating over all possible shortlists. The first 960 draws use distinct positions, the rest have a different reward on an earlier position. The tasks use victory and flips, own options and victory, immediate margin and final corners, all in both directions. Select among 40 candidates for 18 generations, always retaining the best. Equal-count random search, a linear search, three market sizes, shuffled meanings, a random sign for the common interest in each set, a single course (960), unbalanced shares (80% to the first client), thin (64) and full training (5,760) cover the eleven alternatives. The returned coefficients refer to the basis $`(A,B,A^2,\sqrt{2}AB,B^2)`$ in the original units. The rotation acts orthogonally also in these coordinates. It applies before training and the translation back is solely for analysis and transfer.

**New decisions.** One wholly fresh 14×14 pair per block, 160–207, generated before grading. Two new forecasts for each prize from independent fits, 960 new positions with 24 new uniform continuations per move. Eight tasks recombine the interests. These pair total flips with limiting the opponent's legal moves, immediate margin with exposure (own discs adjacent to emptiness), own options with final margin, highest flip count on a square with final corners, each in both directions. Score the same order in different uses. A test of a higher-level rule for **combining** judgments under a given standardization. It does not involve transferring the lower-level predictor across different grids.

**Twelve forecasts.** Unit is a block of two sources and a fresh target, averaged over both independent sources, both target forecasts and all eight tasks unless specified. Use paired Student intervals with Bonferroni family .05. Require lower endpoints above these margins.

1. Mean coefficient on the normalized product above .27 with six options in training.
2. Increase over two-option training above .26.
3. Increase over sign randomization above .24.
4. Cosine of the two independently recovered six-option rules above .75.
5. At six options in deployment, gain above .12 over two-option training.
6. Gain in the common part alone above .21 over two-option training.
7. Overall gain over linear search above .10.
8. Overall gain over removing only the normalized product term above .12.
9. Gain from assignment over the six-trained rule above .045.
10. Advantage of two-option training over six at **two** options above .01.
11. At six, choice agreement with the same target forecasts and different source rules exceeds that with both forecasts and rules different by .09.
12. At six, increasing from 64 to 5,760 training examples raises agreement across independent rules at fixed forecasts by .15.

Compare the two clients' satisfaction and the stability of every training variant. Compare fitting a new rule with replacing its inputs. Assess transfer after deleting the recovered effect, reversing its direction or extracting it intact. Explore whether better sources share authority for this rule.

**Review.** [Assessment](assessment.md) covers the strength of the intervened product, possible simpler explanations, field of admissible rankings and next tests.
