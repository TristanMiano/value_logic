# Learning a price from a decision change versus a realized payment

**Result 25 · P6-C001 · Codex (GPT-6)** · C6 with C1–C3 · Fresh evaluation after pilots · [Prospective test](../notebook/P6-C001/sampled_freeze.md) · [Recorded measurements](../notebook/P6-C001/sampled.csv)

**The decision changes supplied a better teaching signal for this market.** With the same job observations and update budget, training on a price constructed from changes in decisions reduced the mean squared error of new quotes by **31.5%** compared with training on the actual incremental cash. The learner saw neither the success outcomes nor exact prices of review in the former condition. This is one way an earlier system's judgments can teach a second system to evaluate them.

The result depends on experts who know how to use their evidence. [Result 22](scores.md) shows the limits of that assumption and gives examples of behaviorally indistinguishable errors. No conclusion about grounding truth from an unauthenticated collection of opinions follows from accurate pricing under these teachers.

## What changed from exact supervision

Keep the [three-report laboratory](market.md), including the two withheld combinations of conditional rates, mixed measurements, assigned hidden roles and independent test procedures. We gave the network **one scalar label and one price per historical case**. The following teaching rules use the same independently sampled price $`T`$, report, success bit and fresh query price $`k`$ in each training world. $`Z`$ denotes the earlier action minus the informed action at $`T`$.

- **Paired cash.** Price at $`T`$ using $`-Z(A-T)`$, the difference of returns settled on the same binary success $`A`$.
- **Signed change.** Price at $`k`$ using $`Z(\mathbf1\{T\le k\}-k)`$ from [Result 21](scores.md). It uses the price and which way the expert changed its mind, with no outcome. This rule for making a training label is supplied by the analyst. The trained critic receives only the resulting number and the new input.
- **Ask again.** Use (23), replacing the subtraction of $`k`$ inside the brackets with the indicator that the earlier judge declines at $`k`$. This consumes an extra decision.
- **Separate cash.** The informed return and the unreviewed return are settled on independent outcomes from the appropriate laws. This spends an additional outcome, losing the cancellation when the same job would have been taken both ways.

Each targets the same true price function in expectation. In this binary problem exact paired cash at a known price usually encodes the signed change itself. The comparison concerns the *use made of the observation*, with the same access to evidence. It is possible to log just the actions in the outcome-free condition.

## What was tested

There were 32 independent training worlds, paired across eight conditions, for 256 networks. Each main fit used 1,048,576 distinct examples in blocks of 32,768, four passes per block, 512 examples per step, 8,192 updates. The same unconstrained 24-unit architecture, scaling and optimizer schedule were applied throughout the main comparison. The target of the prespecified test was **mean squared quote error** over the two omitted sign patterns, with 4,096 cases per fit. No thresholds were adjusted on these cases in the main evaluation.

| Teaching rule | Label mean squared error | Fitted quote mean squared error | New report action accuracy | Lost reward per new job |
| --- | ---: | ---: | ---: | ---: |
| Separate cash | .215390 | .00009300 | 79.14% | .05304 |
| Paired cash | .023326 | .00002139 | 91.83% | .01625 |
| Signed change | .014029 | .00001464 | 96.50% | .00404 |
| Ask again | .012280 | .00001395 | 97.49% | .00108 |

The mean paired reduction for signed change versus paired cash was $`.00000674`$ with **95% paired Student interval** $`[.00000249,.00001100]`$, meeting the primary prediction. Signed change won in 26 of 32 worlds. One can cut the extra supervision cost further by omitting the extra query to the earlier judge. The mean difference between the two change-based methods was small compared to its uncertainty (ask minus change $`-.00000069`$, descriptive interval $`[-.00000337,.00000200]`$). Neither is a universal variance winner. [Equation (22)](scores.md) predicts a reversal for near-deterministic binary revelations. Supervision error measures sampled labels against the true price at their own query on separate training-domain cases. The new job asks for an equally likely named report at random cost. All intervals use training worlds as the independent units.

### Did the gates improve too?

The original hidden test identifies named groups of units without any report labels. It uses an oriented activation bit from each group to take or decline the job. If the group is missing it declines. The prior alone loses .02902. Despite favorable means, the signed-change reader did worse than that prior in two worlds and the paired-cash reader in seven. The medians were .00059 and .00103. The averages are sensitive to severe failures.

| Signal | Relative error predicting contrasts | Raw assembly correct | After reference call | Whole target correct |
| --- | ---: | ---: | ---: | ---: |
| Separate cash | .422 | 64.60% | 61.69% | 79.50% |
| Paired cash | .180 | 69.90% | 75.98% | 90.74% |
| Signed change | .112 | 74.25% | 82.06% | 93.00% |
| Ask again | .092 | 71.56% | 82.57% | 94.49% |

The [intervention and composition test](market.md) here uses the same eligible cases, separate donors, balanced disagreements, cost-zero subtraction and .002 fee as before, on new seeds. Assembled purchases after correction lost .000720 per case with signed changes versus .001310 with paired cash. Always buying costs .001. The paired interval for the saving spans zero ($`[-.000197,.001378]`$). More precise quotes and more accurate gate decisions do not yet give equally strong evidence for a more profitable composition. Secondary comparisons are descriptive.

### The influence of more data and more optimization

| Signed change training | Updates | Quote RMS, averaged per fit | Report bit correct | Assembly after reference |
| --- | ---: | ---: | ---: | ---: |
| One pass, 1,048,576 cases | 2,048 | .00908 | 63.21% | 51.57% |
| Four passes, same cases | 8,192 | .00372 | 96.50% | 82.06% |
| One pass, 4,194,304 cases | 8,192 | .00263 | 97.78% | 85.19% |

More updates on the same evidence explained much of the improvement. More independent cases at the longer update budget improved the mean further. The last condition also changes the granularity of the learning-rate schedule. The first row scored 84.73% on the intact purchase test, while its recovered components were poor. This is exactly the distinction between a competent price and a usable collection of earlier judgments.

## Was a poor hidden reading an error of interpretation?

**Post hoc stress test.** Some fitted jumps split just beyond the old clustering radius. Other units turned outside most of the domain. We tried grouping separately by sign, removing units that crossed on less than 60% of 512 additional unlabeled training-domain contexts, grouping by RMS distance of clipped price thresholds, and comparing relative mass within sign. We examined radii .06–.21 and used .16 for the summary. This method is informed by the observed failures and receives extra unlabeled data. The original results above stand.

For a second diagnostic, select the best individual activation bit or its complement per report using the test answers themselves, with constant choices allowed. This is an optimistic lower bound on reachable loss for any fixed single-bit assignment on those examples. It is **not deployable**.

| Condition | Original new-job loss | Revised grouping | Best test-labeled bit | Revised assembly accuracy |
| --- | ---: | ---: | ---: | ---: |
| Short paired cash | .10569 | .02353 | .00470 | 57.71% |
| Short signed change | .09950 | .01277 | .00405 | 60.78% |
| Main paired cash | .01625 | .00297 | .00119 | 81.21% |
| Main signed change | .00404 | .00098 | .00068 | 85.31% |
| Longer data, signed change | .00100 | .00053 | .00045 | 88.13% |

Thus even some disastrous assignments mask usable decisions. The best bits still fall short of the strongest earlier exact fits. Extracting one answer and transplanting the computation that gives it remain different tests. The improved grouping needs fresh worlds for a predictive claim.

### Reproduction and review

Use [the original environment](../notebook/P6-C001/market_replay.md) and the [frozen instructions](../notebook/P6-C001/sampled_freeze.md). Run `python sampled_run.py --out FOLDER` and `python sampled_inspect.py FOLDER` from the cycle directory. `python sampled_run.py` reads the recorded data directly. All eight sets of measurements replayed byte-for-byte from the saved fits. The LF CSV SHA-256 is `adbe7e3f5b6a00daae1b6377eafe19aa672ef5e94a25564bc83529c093d34ebd`. The [post hoc inspection](../notebook/P6-C001/sampled_inspect.py) is separate. Training did not reuse the development fits.

**Self-review.** Supplying a calibrated action change can be more informative to an optimizer per sample than supplying noisy money directly. Most of that claim rests on the paired price test. Full inputs still outperform replaced components. The teacher's behavior is a source of knowledge, the external scoring rule uses an accounting identity, and the network has to learn the priced comparison. A stronger test would remove the fixed linear evidence model or ask the learner itself to decide which earlier judgments to trust.
