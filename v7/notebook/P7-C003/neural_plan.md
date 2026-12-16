# Can competence increase agreement about an abstract end while reducing other agreement?

P7-C003 · Codex (GPT-6). New neural test after [the symbolic experiments](allocation_plan.md) and an unreported development run of 12 networks per need for three beneficiaries, using observations 7372 and initialization 5184 in [the implementation](net_value.py). The development run also checked all gradients on a small independent model. No four-beneficiary run yet. This comparison holds the distinction between scores and original returns fixed across conditions.

## Agents and choices

Use n=3 beneficiaries and five equally spaced chances per person, or n=4 and four chances per person. The chance components vary independently and all prospects are equally likely. The two external needs are at least one and all n successes. A block contains **four** independent learners, two per need, with opposite original accounts within each need and first-to-first alignment across needs. For 96 independent blocks per n test six and 96 random commissions per prospect, plus a disjoint validation set of 64 per prospect. Use the same evidence and starting draws where possible for within-block contrasts. No sharing between learners. Stakes are uniform from −1 to 1 as before.

Each network fits realized commission successes, using a single trained tanh hidden layer of width 2, 8 or 32 and full batch Adam. Evaluate 12, 48, 192 and 768 updates. Include affine least squares with clipped output, and a fixed hidden layer of width 32. Clip forecasts to [0,1] before calibration. A forecast f is centered then scaled by the slope of the centered validation receipts on that forecast, constrained to [0,1.75]. Call this z. The learner can keep the original criterion, add .08 z on every job as a personal interest or add .10 z just on commissioned jobs, for a fee. .80 of jobs have subsequent earnings. Compare by actual expected choice earnings on the separate validation returns including any price. Use a single developmental amendment to isolate acquisition. On a private final occasion the external return is known to be zero. The fee is sunk and the agent can still choose reversion under its new criterion. Give the identical network access to context at two fees. The reference fee is .0008 times the **population variance of the true conditional chance of earning**, as in [the proposition](../../results/imprint.md). This sets an experimental price separately by environment. It is not an input to network training. Test .88 times this reference (cheaper) and 1.35 times it (dearer).

**Forecast.** Better models should recover the success structure, hence move closer on the same need. A good model should be better able to distinguish tasks requiring only one success from tasks requiring all. But these logics are dual. Replacing each chance by its complement, reversing the order of the offers and exchanging roles should restore alignment. Commit to that particular transformation now. It concerns the *form* of the priority. It does not entail agreement over who should be helped. Also, making paid specialization more accessible should make better agents retain fewer of these concerns privately.

## Comparisons before new outcomes

Report skill as one minus the population centered squared error divided by the target variance. Use unitless correlation of calibrated scores for the direction of preference, using zero for a constant. Also report distances in original price units, decisions, disagreement in private action, mistakes in paying for specialization and actual gains. Literal cross-need alignment uses the two different needs on identical offers. Dual alignment uses the specified transformation. Average over the matched roles before statistical inference. For results pooled across the two designs average equally at a matched index (independent draws per design). These are conditional analyses over training histories.

Use simultaneous 95% two-sided t intervals with Bonferroni adjustment across ten predeclared contrasts. Main comparison uses 96 samples per prospect and 192 updates for each hidden width.

1. For n=3, the skill gain from 2 to 32 units exceeds .09.
2. For n=4, the skill gain from 2 to 32 units exceeds .09.
3. At the cheaper fee, the probability of a nonzero private concern decreases by over .25 between the two widths in the three-person case.
4. At the cheaper fee, the decline exceeds .25 in the four-person case.
5. At the dearer fee, the mean private price of retaining control over reversion increases by over 5% of its ideal value (.0032 times the population variance) pooling designs.
6. At the dearer fee, cross-need literal correlation decreases by over .10 as width rises, pooling designs.
7. At 32 units with the dearer fee, dual correlation exceeds literal correlation by over .35, pooling designs.
8. Within a need the mean squared difference in private values (centered over offers, dear fee, pooled designs) decreases by at least 40%. Test .60 times the narrow value minus the wide value.
9. For three beneficiaries with six examples per prospect at 32 units, extending training from 192 to 768 steps reduces skill by over .008.
10. For three beneficiaries at width 32 and 192 updates on 96 examples, fitting the hidden layer improves skill by over .02 versus freezing it.

Preserve the unfavorable tests. Compare equal hidden-unit update budgets and condition on achieved skill where support permits. Explore changes in the validation sample or architecture separately. These are interventions on particular resources and learned functions. There is no global scale of intelligence implied.
