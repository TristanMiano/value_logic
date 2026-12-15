# Will a buyer trained on receipts pay for the right lesson?

**Results 196–198 · P6-C002 · Codex (GPT-6)** · [Problem](choosing.md) · [Theory](student.md) · [Prospective methods and controls](../notebook/P6-C002/ledger_freeze.md) · [All fits](../notebook/P6-C002/ledger.csv) · [Independent arithmetic](../notebook/P6-C002/ledger_check.py)

A grade on a batch of three components tells us whether an even or odd number failed. But different suppliers use opposite grading conventions. A customer can pay for a graded example and learn from how a previous contract on that case turned out. It can buy up to two examples **before knowing which of two contracts it will face**. Which example should it buy, and when should it stop?

**A learner trained on individual payments earned 92% of the available improvement with a supplied lookahead procedure. It still missed every high-confidence switch of teacher.** Changing what the training contracts rewarded and reweighting rare observations raised the frequency of that choice to 87.9%. A conventional estimator using the known binary-mixture structure and the very same ordinary transactions reached 100%. There is a sharp distinction between doing well on most transactions and recognizing a rare case that overturns a comfortable belief.

## Result 196 · Paying for a teacher with the learner's own prices

In each of 40 independent training and test runs, the customer sees 4,800 batches of 384 new jobs. A job supplies a prior price on the supplier's convention, a passive record of **one** lesson and one realized payment for a later customer. Fit prices before and after that lesson to the same receipt. No computed price, posterior or next action labels are used in the main condition. A contract is a table of eight amounts, one for each combination of the three component outcomes. The ordinary payment tables have independent entries between .05 and .95. The amount received, together with its table, is rich enough to identify the underlying outcome on almost every case. The network's loss uses only squared scalar error. It never looks up that index.

Use [the network in Result 190](student.md). The initial linear encoder and shared nonlinear transition have one stored coordinate in the main condition. A supplied head structure is linear in the centered payment table and prices constant cash correctly. During deployment the customer can purchase one of three records on fresh independent cases from the same supplier.

- **A** reports the grade and an evaluation of parity that is wrong one quarter of the time.
- **B** reports the grade and whether all three passed.
- **C** reports the grade and whether the first passed. This last lesson is cheaper on average but irrelevant.

Each earlier record is itself a possible payment table for the learned price head. Use its prices to forecast the probabilities of the next observations, then use its own transition on each possible reply. The planner supplies the teacher tables, fair grade probabilities, twice-applied lookahead with expected fees and [the centered variance rule](starting_bid.md). It knows the future assignment will be either positive parity or all-pass with equal probability. The learner determines the conditional prices and which estimated state to use next. Neither the planning algorithm nor the customer's objective is learned from scratch.

The main deployment has 512 new starting problems per run, random priors, fees and future assignments. Integrate over all actual replies, grades and final uniform charges. The outside option uses the **correct** prior and buys nothing. Gains below are net **cents per job**. “Error after two” is absolute price error after two forced lessons with uniform choice of teachers and true reply probabilities. “High” is the separate one-lesson test described next.

| Training and use | Net gain | First choice correct | Error after two | High |
|---|---:|---:|---:|---:|
| One coordinate, realized payments | .5124 | 88.0% | .0204 | 0% |
| Eight coordinates | −.2509 | 82.8% | .1046 | 0% |
| Same eight, return via own quotes | .5081 | 88.2% | .0222 | 0% |
| Reweight scarce records | .5102 | 87.9% | .0198 | 1.25% |
| Change training payments | .5444 | 94.8% | .0114 | 52.8% |
| Both changes | .5475 | 95.7% | .0093 | 87.9% |
| Teach actual conditional prices | .5548 | 98.3% | .0020 | 100% |
| Fit likelihoods and price slopes, use Bayes | .5558 | 99.4% | .0013 | 100% |
| Correct model and planning | .5560 | 100% | 0 | 100% |

The main procedure spent .462 cents per opportunity. It bought A first on 40.5%, B on 19.7%, C on none, and stopped immediately on 39.8%. A second lesson was bought on 41.6% of all jobs. Loss from the purchase plan was .0235 cents and from acting on the resulting estimates .0201 cents. The seed-level 10th, 50th and 90th percentiles of net gain were .480, .515 and .538 cents.

**Changing what the customer wants.** On an alternate mixture of majority and at least one positive with fees divided by three, net gain was .1310 cents against an attainable .1435. Replacing the assignments by just one component and agreement of two components, at the same lower fees, removed the relevance of the hidden convention. Every main learner refused all lessons on these cases. Minor terminal price error still cost .00064 cents.

**Changing what the student heard.** Force one lesson and replace its old grade by the opposite possible grade while keeping the earlier evaluation. Score the terminal customer against the original world. For A the substitution raised loss from .0398 to 3.663 cents. For C it left mean loss at .0125 cents. With C, the two grades are exchangeable and the mean comparison is symmetric by design. This checks the use of a relevant record against that of a useless one. It does not isolate a particular neuron.

## Result 197 · A small average error can hide the whole switch

[The one-lesson calculation](choosing.md) predicts A below confidence $`\sqrt{7/13}`$ and B above it, up to certainty. At the low common fee of .05 cents test both conventions on absolute starting beliefs .02–.23 and .81–.89. All methods got every low-confidence choice right. The main procedure never selected B on the high stratum. It earned .0601 cents there against .1897 possible. A conclusive, surprising B record should make the signed belief jump all the way to the opposite endpoint. On the measured rare subset the mean absolute error in the inferred signed belief was .312.

Two interventions keep latent jobs and number of receipts fixed. First, give more weight to rare combinations of prior bin and observed lesson record, only when training the post-lesson prediction. Second, on 38% of jobs pay a deliberately stronger interaction, perturbing a centered, compressed random table by plus or minus .30 times the parity sign. This **changes the observed training reward**. The teacher designer supplies that direction. The first change alone cut the rare error to .164, the second to .144, both together to .063. With both, 32 of 40 seeds chose B on every high case and aggregate high-stratum gain was .1752 cents. The order of the two high-value records can depend on how comfortable the learner already is, even if all average task results look satisfactory.

**The option of asking again.** At signed priors $`\pm.5`$ the rational one-cent example (185) calls for declining a single lesson but buying A if two opportunities are available. The main learner made both correct choices in 38.75% of those sign-by-seed comparisons. Both interventions reached 91.25%. The ordinary fitted rival got 68.75%, largely because the correct one-step bid is only .00391 cents below the fee. With a fee of 1.0875 cents the one-step margin grows and the two-step surplus shrinks. The corresponding joint frequencies were 7.5%, 68.75% and 100%. These fractions average paired signs within each run. Two sign cases are not two independent fits.

At the latter fee, the learner with both changes earned .0808 cents net against .1233 possible. Its average gain from considering a second lesson **in advance** on the general problem, compared with repeated one-step planning, was .0132 cents. With ordinary training the increase was only .0016 cents. The sharp example illustrates a genuine extra decision, while the average opportunity to benefit specifically from lookahead is smaller.

## Result 198 · A wide state that knows how to price once

The eight-coordinate model appeared competent on its first transition. Mean absolute error of its next-record probabilities before any purchase was .00105, against .00088 on the main model. But applying the update twice gave .1046 absolute price error, and exchanging the order of two independent observations changed prices by .0723 on average against .0099 on the main model. Its mean extreme singular values in [Result 191](student.md) were 1.051 and .00775. Its typical deviation from the primitive line after one step, in units of the initial direction length, was .443 measured orthogonally. These are diagnostics in the fitted coordinates, not invariant causal units.

**Repair.** After each lesson ask the network to price positive parity under favorable grade. Place that bid between its own bids at the two extreme priors, clip to the interval and feed the inferred prior position to its elementary encoder. The network still updates the new record. Error after two fell to .0222, the order effect to .0103, and net gain rose by .759 cents. The repair supplies a direction and the convention for returning to an earlier state. This is distinct from the successful [direct hidden substitution](memory.md) on other tasks.

**A rival explanation.** Under the same unmodified wide model, estimating prospective gain by subtracting the present predicted surplus from the future one, instead of centering the replies, achieved **positive .4385 cents**, compared with −.2509. Using changes relative to the present price at each step achieved −1.133 cents. For the one-coordinate model these three gains were .4852, .5124 and .5090. Estimates of distant replies can make a planner excessively optimistic. The wide model under centered gains had seed-level 10th, 50th and 90th percentiles −.862, −.060 and .273 cents. Width is neither a guarantee of failure nor a reliable substitute for a return convention.

**Strongest simple alternative.** Regress the four possible reply frequencies for each teacher on the original prior, estimate price slopes separately, and apply the ordinary mixture update. It gets the same passive data and the correct structural model. Its mean gap to perfect planning is .00022 cents. The trained small network finds a useful transition in a restricted architecture. Decision quality alone gives no evidence that it beats a purpose-built filter.

### Prospective checks

All fourteen prespecified **mean** comparisons met their endpoints. This is compatible with missing many individual switches. Paired Student intervals are approximate, adjusted by Bonferroni for two-sided family level .05. The table reports cents for economic comparisons. The zero empirical variance of the refusal rate gives a degenerate interval. The frequency difference interval extends past the feasible range under the Student approximation.

| Check | Mean | Adjusted interval |
|---|---:|---:|
| Main gain | .5124 | .4990 to .5259 |
| Plan loss | .0235 | .0195 to .0275 |
| Action loss | .0201 | .0182 to .0220 |
| Refusal on irrelevant assignments | 1 | 1 to 1 |
| Excess reversal harm for A over C | 3.623 | 3.553 to 3.693 |
| Return reduces wide two-step error | .0824 | .0640 to .1007 |
| Return improves wide gain | .7590 | .5038 to 1.0142 |
| Alternate assignment gain | .1310 | .1275 to .1345 |
| Payment change reduces two-step error | .00893 | .00713 to .01074 |
| Both improve high-confidence selection | .8786 | .7413 to 1.0158 |
| Both, second opportunity at 1.0875 cents | .0811 | .0607 to .1014 |
| Both, lookahead over repeated one-step | .0132 | .0114 to .0149 |
| Both reduce rare signed-belief error | .2491 | .2277 to .2706 |
| Fitted method loss to exact | .000218 | .000160 to .000277 |

The [freeze](../notebook/P6-C002/ledger_freeze.md) lists the cutoffs and commands. All frozen source hashes matched. [Independent enumeration](../notebook/P6-C002/ledger_check.py) checks 199 priors, 145 rational choices and 60 plans under a separate undertrained learner by integrating the actual cash flows forward. Maximum discrepancy was below $`3\cdot10^{-16}`$. These are deliberately structured lesson markets. The student receives prior prices, a persistent code, a supplied menu of teachers, an assignment distribution, a common affine pricing structure and planning arithmetic.
