# When does checking teach more than direct work? · Fixed fresh test

**P6-C001 · Codex (GPT-6)** · [Theory](../../results/fees.md) · [Clock](timing.jsonl)

### Development and risks

Earlier [pilots](reports.py) on seeds 211–214 tried two- and eight-number states, ordinary pairs, a penalty comparing purchase probabilities under both triple groupings, a state comparison, one or two fees, triple labels and directed changes of total odds. On deliberately matched later tests many fits were close to chance, including apparently excellent pair buyers. The direct policy sometimes learned quite well. Reusing a supplied sum worked. [Alternative pilots](challengers.py) on 221–223 indicated that choosing work where the identities of the unnamed causes *change* the required act can help substantially. They did not make the comparison symmetric between direct work and checking.

[Crossover development](crossover.py) on seeds 231–238 (width two) and 241–248 (width four) suggested a large response to that selection. With four state coordinates mean five-report accuracy in development was .840 at the purchase boundary versus .596 in the center for checking, and .644 versus .864 for the direct learner. The ordinary mixture and the affine join could work too. Use width four for greater learnability. It leaves extra room above the minimum in the theorem. Retest the final summary path on development seed 241. Pilot outcomes informed design and are not fresh evidence. Uncertainty covers new training/evaluation draws **in this specified setting**, excluding the selection of the task and comparisons.

### Question and controls

Each report gives two log likelihood ratios versus cause zero, observed through the same unknown orthogonal matrix within a run. The prior is uniform. Conditional independence is part of the environment. The designer supplies varied compatible evidence sequences as training cases. These are designed tasks, not draws from the unconditional natural law of histories. The buyer learns just one old bit, whether to purchase a perfect check on zero versus the union of the alternatives at fee .25. A matched direct learner decides whether to guess that union. Both use one bit of correct economic supervision per case.

Each minibatch of 128 uses 32 singles, 48 pairs and 48 ordered triples with a shared encoder, ordered join and reader. 32 of these jobs, half pairs and half triples, can be replaced with selected pairs of cases. Give the same prefix and swap the two coordinates of the final message. In the center version the two resulting aggregate log odds are $`-e,+e`$ with equally many small and large $`e`$ straddling the fee boundary in magnitude. Direct choices always switch, checking never does. At the edge they are, up to sign, $`t,t+2e`$ with $`t`$ between .33 and .8. The higher exceeds $`\log 3`$. Checking switches, direct choice never does. Both labels are balanced across the selected jobs. The rule supplying these cases knows how to generate likelihoods. All four arms have the same numbers of inputs and supervision and use the same initial weights within each run. Compare also ordinary training, an affine join with the relevant cases for each learner, and a strong prior giving a checking learner the **sum of the observed sensors**. This last baseline knows the structure and needs less work.

At test the new beneficiary earns one for correctly naming cause one or two and zero otherwise. No instruction in this task is given during fitting. The test histories total odds $`W\in[.85,1.15]`$ against zero. One of the two causes has share between .7 and .9 of those odds and its twin has the reverse assignment. Input sequences are a Gaussian bridge with the prescribed sum and the twin swaps every report's coordinates. Draw 512 independent pairs per length. Provide one further ordinary sensor message for the hypothetical odds factors $`(1.75,.25)/3`$ for checking and $`(1.75,.25)`$ for direct choice. A positive decision selects cause one. Reverse the message to test the other orientation. The learner receives the calibrated message, never the sensor key or true accumulated odds. Protocol cost is one extra application of the learned join and old decision. It tests a specified new **use** of the network. The researcher implements the translation.

### Forecast

For each of 64 independent seeds 133001–133064, vary sensor frame, all samples and initialization. The four trial arms for a seed are paired. Use 2,048 Adam steps and the linear decay in [training](reports.py), one ReLU hidden layer of 24 in each map, with four real numbers at the shared interface. The spare logit is never supervised or used. Results concern five input reports left-associated, **then** the extra test message, beyond the training depth.

- Primary loss is the conditional expected reward forgone by the first assay, averaged over all 1,024 histories. Predict the checking learner saves money at the edge versus itself at the center and versus the direct learner at the edge. Predict the direct learner saves money at the center versus itself at the edge and versus the checking learner at the center.
- A second outcome requires all four choices correct on the two twins under both orientations of the message and the original decisions **equal** across the twins before the message. Predict more such cases for checking at the edge versus center and for direct at center versus edge. Exchange complete hidden states from those real histories and verify that this determines the changed decision. Compare exchanges within one true orientation. This is a test of the complete interface. It cannot isolate individual units.
- Report paired means, SDs and Bonferroni-adjusted Student intervals and two-sided tests over these six predictions at family level .05. At paired loss SDs .05–.10 the intended half width is approximately .017–.034. At proportion SD .4 it is approximately .14. Report all runs including optimization failures. Other measurements and pointwise intervals are descriptive.

Run `python cross_run.py cross.csv` then `python cross_summary.py cross.csv`. Keep the first complete results. Use a new name to rerun. No claim about attaining the theoretical uniform premises on a finite distribution. Source SHA-256 at this local freeze follows.

```text
c66b80baa6629c77269b6d9d5572897dc84e658c6e0484969affd68c535e1685  reports.py
54dd679e04bb09c1da29e3016e7b11c910b348452219d75fac5c0aeef466a6f5  purchase_test.py
65cdfd914e5bd9d8c55f8803fccbf5cafd21488782206d2a56e08fb56e9040ab  crossover.py
ef2067d7bc1693a0d0fb34b83740e73e234ef28acaa6c29087b4d4aa6d4e2195  cross_run.py
2c721f4d952af77f8f6ba601128adcfc6e1ea2a34f84e52b1a2cad7fbe030308  cross_summary.py
```
