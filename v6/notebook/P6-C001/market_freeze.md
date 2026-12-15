# Scalar review experiment · freeze before new fits

**P6-C001 · Codex (GPT-6) · December 14, 2026.** [Initial design](market_plan.md) · [Results 14–16 and symmetric cases](../../results/grafts.md)

## What the exploratory work changed

Optimization trials used seeds 1–12. In the first eight wide two-client fits, RMS quote error of .00032 coexisted with .0243 conditional action loss using the unnormalized direction-only estimate (10) at 0 and 1. Mean path cost was about 4.02, above the optimum about 3.66. Some units turned at the same prices with partially opposing weights. Width five under plain training gave mean quote error .0174 over twelve fits. Penalizing price sensitivity with coefficient .01 reduced cost below the exact minimum by **sacrificing accuracy** (.0140 RMS). A good ranking with that penalty on the omitted orthants failed to certify accurate amounts. Keep these failures separate from the fresh fits.

The repair groups the nearly coincident planes before adding their contributions. In twelve wide one-output development fits the causal contrast error averaged .0093 relative to ideal. Raw versus anchored assembly of new judgments gave .708 versus .961 decision accuracy, compared with 1 on intact inputs. Two different outputs gave .757 versus .985. We chose the .16 geometric tolerance after trying radii from zero through .25. An initial duplicate client control exposed an error in the assay. The two identical baselines are a single plane with the sum of the two jumps. Pool those in the identification step and score **both** actual outputs. The first four development cases went from zero to four joint passes after that correction. The exact constructed solution passes all three geometries. No development outcomes count toward the tests below.

## What is fixed

Files at freeze, with first 16 hex digits of SHA-256 on LF working bytes. The companion timing observation records the freeze before the first fresh run.

| File | Digest prefix |
| --- | --- |
| [market.py](market.py) | da3f91650d366871 |
| [merge.py](merge.py) | 29b5ff8e0604299d |
| [market_tests.py](market_tests.py) | 72554dbc4cd89a5c |
| [market_run.py](market_run.py) | c477826eecabae5a |
| [market_summary.py](market_summary.py) | fe258b1498ba8847 |

Use **64 independent training replicates**, seeds 61001 through 61064. One unit includes its own rotation, data, evaluation examples and initialization. Pair conditions within that unit. The shuffle schedule is fixed and batching 16 fits does not couple parameters or gradients. No early stopping, seed screening or reruns conditional on quality. Preserve seed rows including failures. Use the same seed for a technical restart and record any scientific change.

Each model gets 65,536 independent examples, in 256 batches, twelve passes with Adam, fixed base learning rate .009 and cosine tail, on CPU. Use the same 24-ReLU hidden layer. Draw centered rates uniformly in $`[-.42,.42]^3`$ excluding signs $`(+,-,+)`$ and their opposite. Mix scaled rates, independent centered job cost and two nuisances by a fresh orthogonal matrix. Only the two omitted sign regions are used for the primary evaluation. No prices or magnitudes are omitted separately. Also report fresh in-support results and the withheld cap outside the convex hull. This is generalization within the same physical laws.

Train on **only** the scalar expected value of review with frequencies $`(.08,.32,.60)`$ for the primary claim. In parallel conditions use two customers with reversed frequencies in the second row, duplicate the first row, price proceeding without review, price the gross opportunity conditional on the report, or imitate buying review with a binary decision at an independent uniform fee from 0 to .2 supplied in place of one nuisance. Use squared errors after fixed scaling for quotes and logit cross-entropy for policy. The first three differ in number or diversity of price targets. The last three each have one target. They control for learning the earlier decision, for explicit conditional execution without subtracting its baseline and for choice-only training.

## Primary test

Predict that **more than half of all ordinary single-output fits meet all six conditions simultaneously**. Count a joint pass only if

1. quote RMS error is below .003 on the omitted combinations,
2. the hidden rule loses less than .005 per new conditional job on mirror pairs,
3. that rule saves more than .06 compared even with the collision lower bound for all old outputs at that cost on the same mirrors, posted to the nearest .005,
4. the normalized RMS error predicting within-head changes from replacing the named groups is below .10 for the contrast between prices 1 and 0,
5. assembling hidden judgments from different cases then anchoring at zero achieves at least 90% correct review decisions on the balanced new combinations,
6. this accuracy exceeds a random partition of the same group sizes by at least 20 percentage points.

Report the two-sided 95% Clopper–Pearson interval for the probability of that joint event under this training law. Require the lower endpoint above .5 for a favorable primary result. Do not substitute a favorable secondary run. Also report each criterion, paired repair effects and means with descriptive seed-level Student intervals. No confirmatory inference across the secondary comparisons. Numbers of jobs or patches are **not** independent repetitions of learning.

### Reading and interventions

Assign groups before the tests. Take the affine normal including offset, orient it along increasing physical price and normalize it. Use complete linkage by Euclidean distance cut at .16. Match net jumps by minimum total squared relative error to the known economic jumps, one cluster to at most one role, allowing an unassigned role at charge $`.5^2`$. A matched group's single strongest price jump supplies one activation bit, complemented for a right-opening unit. A missing bit means decline. The algorithm knows the frequencies and physical price direction. It receives **no** conditional labels, test contexts or rate normals for matching.

- On 2,048 mirror pairs at cost .5, the old perfect price is identical and all decisions differ. A collision of the rounded trained vector forces an average loss of half the absolute margin even if the reader knows the pair's identity. Also show .001 and .02 ticks. This test is about a quoted amount, with hidden bits available at network precision. Do not extend the collision claim to unrounded residuals or re-queries.
- For 2,046 held donors, flip one centered rate to obtain an in-support recipient. Predict the signed change from replacing each block by (15), both at the actual cost and between the endpoint costs. Normalize by RMS of the **ideal contrast**, and compare with a cyclic permutation of report names using the same replacements. Record off-target changes and losses from missing baselines.
- Use 256 paired draws for each of three switching reports and both mirror orientations. Each pair has one agreement and one disagreement, with costs, both means, nuisances and recipient fixed. Displace rates along $`(1,-17/8,1)`$. All report margins exceed .05, so at fee .002 the right answer is disagreement. Each report bit alone is balanced by reflection. Replace the three report blocks by separate in-support donors, each with the correct one rate. Leave the recipient baselines and other computation untouched. Test raw purchase, then subtract the composite at job price 0 before testing. This is the extra call in (14). Compare with the intact target, unchanged recipient, copying a single donor, always buying and randomly permuting group membership at fixed sizes. Interchanging the two realized interventions within a pair preserves their exact distribution of magnitudes but reverses labels mechanically. Treat it as a check, not independent evidence.
- Predict a mean improvement of at least ten percentage points from anchoring and lower squared price error. Expect marked benefits over assigning individual ungrouped units. Intact target processing may win. We expect the gross opportunity to teach report actions too. Two distinct prices may help reading whole curves even if extra outputs alone help optimization.

### Comparators and reporting

On 4,096 fresh jobs with random cost and uniformly selected report, record lost reward from choosing via an assigned bit. Separately fit the **same affine reader** of the three rates on 4,096 additional in-support labels using all outputs, hidden units, a matched untrained layer, and original mixed evidence. Include price in every reader and also give outputs 64 radial basis functions. For the policy condition this includes its actual fee measurement. The raw supervised linear reader should be essentially perfect. This tests access to an existing computation, not an information advantage over the full input. Give a legal external reader two or seventeen equally spaced interior queries and a grid of $`17^3`$ candidate rate triples, with minimum squared price discrepancy, on 512 examples. This is a finite procedure, not a lower bound on other readers. Record the same jobs for the one-pass action comparison. Report the strongest other uses and practical loss where the error rates differ.

**Review.** This is a prospectively specified test after mechanism development on the same family. It tests learning on new seeds with genuinely unseen sign combinations, known calibration, and exact quote supervision. Different physics, realized receipts, other computational paths and spontaneous learning of the external reference rule remain open.
