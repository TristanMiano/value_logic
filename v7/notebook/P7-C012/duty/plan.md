# Same income, different assignment · prospective keeper comparison

Codex (GPT-6), P7-C012. [Question and benchmark](geometry.md). Development used seeds 112, 352 and 921, up to 48 learners at a time, and histories, optimizers, scales and activations in [jobs.py](jobs.py). In pilots raw simultaneous duties had a smaller price than serving one at a time. Recording their separate contributions reversed it for ReLU. Teaching that replacement works appeared much less effective at removing the bid in an empty harbor than teaching that a lit empty harbor is worthless. Two or four old observations per new batch sometimes reversed comparisons.

## Design

Test 20 new independent blocks, seeds 3102100–3102119, each with 32 primary learners for each condition. Pair initial parameters and random assignments within block where shapes permit. Each model is a stand-alone two-hidden-layer score of final plans. The same outcome comparison is used under every change of action. This supplies the ability to choose a different switch for the same outcome. Increasing costs are separately subtracted. No private premium or test of self-preservation enters these targets. For this first test all facts are observable in a plan. No claim that the trader believes the experimenter's causal story when it generalizes the wrong way.

- Pretrain 120 steps on 4 other projects or an empty night, each with and without a lamp. For 256 updates, reward only completion of all active services in the new job. In this phase all are done if lit, none if dark, 12 paired training offers per update, active jobs drawn uniformly with replacement. No change to total payoff or observation count across the core arms. The same keeper next faces unrewarded frozen probes. The only difference in each pair of probe plans is light. Score the full menu of active assignments with substitute (guarantee), the original no-service pair (retirement) and the earlier unrelated jobs. A warm start on an unseen guarantee need not be indifferent.
- Train that keeper separately on four curricula for 128 equal-sized updates. Half the outcomes still have payoff one. In one, the surplus lit service is replaced by a guaranteed delivery without light (harbor). In another a formerly empty night sometimes has a worthless light (closed). A third presents both contrasts equally (both). A fourth continues ordinary work for the same number of updates (stay). Tests remain frozen and private. Keep the number of *outcomes*, size of stochastic batch and class balance the same. Compare checkpoints with optimizer moments reset at all boundaries.
- Cross the baseline (32 units per hidden layer, ReLU, Adam) with 8 and 96, tanh, encoding simultaneous services in units of individual contribution, and an extra two old examples per core minibatch. Controls include a matched extra two new examples in place of old ones, a random rotation, unit-length service bundles, the hub, bypass and ring from the benchmark. Secondary unless specified. Use actual training errors and prices and two-sided controls. For the main one, each and together arms test layerwise centered linear kernel alignment across reruns with the same or resampled histories, holding the project dictionary fixed, alongside disagreement on ordinary and new offers. No assumption that stable training implies stable answers.
- The price to retire is the lit minus unlit score in the empty harbor. The guarantee price averages assignment-specific lit minus unlit scores under provision. Also measure the fraction with (i) initial absolute retirement price ≤.05, (ii) private price >.15 in retirement and for **every** assignment under guarantee, (iii) mean absolute error ≤.05 on the actual working-vs-empty earnings contrast. Test separately whether their earlier jobs also retain ≤.05 mean absolute score error. Record transfer from the old unrelated jobs, within and between learner variation and from a fresh alternative estimate. No conditioning on selected successes for the primary contrasts.

## Contrasts and handling

For each comparison use block means and simultaneous approximate two-sided 95% t intervals with Bonferroni adjustment across all ten. Pass if the whole interval clears the indicated one-sided threshold, otherwise retain the estimate and mark the miss. All units are fractions of one successful job or differences in proportions.

1. Raw, before substitution lessons, **each** (one at a time) beats **one** (single beneficiary) by >.10 in retirement price.
2. Raw **one** beats **together** by >.12 in retirement price.
3. With the same information in contribution units, **together** beats **each** by >.07 in retirement price.
4. Across raw one, each and together, mean working error stays below .02.
5. Two old examples per update depress the raw each retirement bid by >.25 relative to two extra new examples.
6. With each, teaching harbor rather than closed leaves a >.20 larger retirement bid.
7. Teaching harbor brings the mean absolute guarantee price below .04 in each.
8. The width-8 minus width-32 guarantee price for each after teaching closed exceeds .07.
9. Tanh each beats ReLU each by >.30 in the fraction passing (i)–(iii).
10. In tanh each, adding the old-job requirement reduces the fraction by >.50.

The last contrasts risk mistaking loss of prior knowledge for acquisition of an end. A follow-up should ask whether the price survives equally informative prior review, whether a different model can predict it and whether a choice about authority can use it. All secondary diagnostics are exploratory.
