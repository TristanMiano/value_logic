# Which of two identical workers would pay to change its mind?

P7-C012 · Codex (GPT-6) · [Identification](law.md) · [Accuracy and experimental design](bounds.md) · [Changing interests](practice.md) · [First trial](plan.md) · [Harder trial](mixed_plan.md) · [Prior work](near.md)

It is possible to predict a judge's decisions after **every** redistribution of jobs yet miss which judge would pay to correct them. The distinction matters to a keeper whose priorities grew with the usefulness of the light. Sometimes a familiar job matters twice because the judge prizes a receipt from that site more. Sometimes it matters twice because a familiar job is easier to practice. The renewal decision can depend on which.

## A workplace where the theories agree

There are eight sites. At four sites a job pays 1, at four it pays 0. The worker sees two possible sites of opposite kind and must decide at what charge to decline. Each real site is paired uniformly with one of the four opposite sites. The worker receives only earnings after the charge. Each site has a positive multiplier that applies to money gained and lost there. Let $p$ be baseline traffic, $u$ actual traffic after a reassignment and $g$ a stable vector of these multipliers. All sites have positive probability.

**One source of the extra weight is practice.** A judge gets one practice case per match with another record at that site. With an archive distributed like $s$, expected training weights are proportional to $g_i u_i s_i$, while real earnings are weighted by $g_i u_i$. **Another is an assigned interest in commonly used sites.** All cases enter training, and a dollar is now worth $g_i u_i$ at its destination. The effective weight both at work and in training is proportional to $g_i u_i^2$. So long as the archive and traffic move together, the two training laws agree.

For effective weights $w$ the optimal bid between a high site $i$ and a low site $j$ is $w_i/(w_i+w_j)$. The bid odds give relative weights over a connected graph. Under a uniform price between 0 and 1 the loss, conditional on the pair and divided by its expected money multiplier, is half the squared bid error. Thus the direction of correction is known given the reviewer. Repeated correct prediction of the worker alone says little about it. We impose the review rule in both cases, with no preference for a particular identity.

### Four measurements and two traps

1. Measure the 16 pair bids at home. With positive weights on money, this recovers **effective** odds. It leaves a continuum of possible beliefs. The [general proof](law.md) shows why even offers on all future evidence can leave this ambiguous.
2. Rotate all sites in one cycle and measure again. If the multipliers are stable at destinations and assignments trusted, this recovers the original traffic and relative multipliers. More generally, a single reassignment works exactly when its graph has one source component. The [precision comparison](bounds.md) favors sending each job uniformly to another site for worst amplification of relative odds errors from four sites up. It assumes equal accuracy of those errors across designs.
3. **Trap one.** In both use-dependent cases, a stable account with traffic proportional to $p^2$ fits **every permutation**. Divert half of one site's jobs, with no arrivals there, leaving an anchor site unchanged. Relative effective odds for that site fall by half under fixed multipliers, by three quarters under the two use-dependent mechanisms. The [power argument](practice.md) gives identification and explains why one change alone does not generally suffice with unknown power.
4. **Trap two.** Even the partial diversion cannot distinguish the two reasons for extra weight as long as its practice opportunities follow it. Repeat the diversion with the same current traffic while holding the archive distribution at home. This time the odds fall by half for extra practice and by three quarters for changing stakes. We require a separate source of information on current use for the latter. A judge whose estimate of current traffic comes from the old archive could respond just like the practice mechanism. A multiplier that follows the original customer rather than the destination can confound *every* reassignment.

## Did this identify a useful change in learned judges?

We trained independent small tanh networks by expected earnings over the uniform prices on sampled cases. Each primary workplace has 16,384 cases per stream. Matching multiplies counts, without creating independent observations. The two rival worlds deliberately share randomness on equivalent inputs. The outside reader sees only assignments and bids rounded to .002. It has four workplaces before predicting bids in a fifth and deciding whether a sixth, genuinely mixed assignment will make it worthwhile to install a new rule.

The [first test](test.py), frozen at 1f28a45df, has 1,024 fresh worlds and three controls per world. On the extra-practice workers inferred home traffic improved from .1511 total variation under the stable theory to .00792. The two accounts gave **identical forecasts** on a withheld permutation, both with .01315 mean absolute error. On the fresh stochastic assignment they separated.

| Forecast on the new assignment | Mean absolute bid error |
| --- | ---: |
| Carry old bids forward | .2563 |
| Treat traffic as uniform and judgments as stable weights | .2160 |
| Treat judgments as physical frequencies | .1389 |
| Interpret the rotation with fixed weights | .0735 |
| Recover the extra response to use | .0115 |
| Install the rule with the extra factor removed | .0781 |

The installed rule makes a relatively poor forecast. It is precisely what **improves** receipts for extra-practice workers, by .00414 per job before a fee. It harms the changing-stakes workers by .00427. After comparing actual receipts on 32,768 matched validation jobs at .001 per job, **995/1,024** extra-practice offices bought it and none of the other two kinds did. These fees are small on a unit job. In the extra-practice group the net expected benefit of the actual purchases averaged .00313. The proposed prospective classifier predicted 993 decisions correctly there. It loses to simply buying every time in that group. The comparison by itself offers weak evidence for prediction within a kind. It motivated a harder test.

The [31 simultaneous margins](tests.csv) cleared 29. The two misses concern how much decision accuracy improves from 1,024 to 32,768 validation jobs. Lower limits on the gains for changing stakes and constant controls were .0564 and .1972 against .06 and .20. Classification from four workplaces was correct in 1,024, 1,023 and 1,022 of 1,024 cases for the constant, practice and changing-stakes controls. For practice it lost 35.5 percentage points with 256 records and 16.4 with a width-one trunk. Running the same forecasting exercise with frequency tables as both source and target gave roughly the same error as using networks throughout. On new experience and starts for the same worlds the mean absolute bid change was .00956. Mean centered linear kernel alignment on the sixteen inputs was .827 at width twelve and .749 then .782 in the deeper two-layer control. These are measurements of stability within this setting. No unique encoding of motives follows. [All means](summary.csv) · [Blocks](blocks.csv).

## If both accounts are partly right, how much of the judgment should survive?

In the [next test](mixed.py), frozen at 6e0c3fe31, use 1,536 fresh worlds. Draw $a$ uniformly from [0,1]. Let $u_i^a$ be the factor in real private stakes in addition to $g_i$, and $s_i^{1-a}$ the factor from practice. They still give the very same total response to ordinary joint changes. Let $d$ and $e$ be the changes in centered log weights when both change and when the archive stays home, respectively. Then

$$
e=\frac{1+a}{2}d,\qquad
\hat a=\frac{2d^\top e}{d^\top d}-1 .
$$

Clip the estimate to [0,1]. It had mean absolute error .0295 in the stipulated family. We use it to predict how a reviewer will value changing the learned rule **before** seeing either the new worker or the later validation jobs.

**One license.** A new rule removes all extra weight. Offer it at a uniform price from −.007 to .007 per job. A negative charge compensates the worker. The reader's mean error in the expected advantage was .000358. Against the reviewer's actual comparison of receipts, the forecast disagreed on 4.55% of prices integrated over the interval. A rival told the true half of the $a$ distribution and using its midpoint missed 8.44%. On positive charges alone the figures are 4.55% versus 8.88%. Even a reader given the exact share missed 4.17% on the signed range, with finite calendars and estimated traffic and coefficients. At just one random price per world the measured improvement was 2.995 points, with lower limit **1.1978** points, just short of the required 1.2. The other 17 of [18 margins](mix_tests.csv) cleared.

**A choice of policies.** Keep the learned incumbent free, or for .00030 choose a response power of 1, 1.25, 1.50 or 1.75. Use identical new jobs and receipts to compare two review rules.

| Who grades the change | Changed | Kept a partial extra response | Expected net gain under the actual earnings criterion |
| --- | ---: | ---: | ---: |
| Compare realized pay on all jobs | 1,096 / 1,536 | 879 / 1,536 | .001009 |
| Give pay the population version of the extra archive weight used in practice | 106 / 1,536 | See scope below | .000019 |
| External reader predicts from the four earlier profiles | — | — | .001065 |
| Best actual policy with exact expected pay known | 1,036 / 1,536 | 846 / 1,536 | .001081 |

Archive review of the exact expectations would have changed **zero** policies in these sampled offers. Its realized choices can differ through sampling. The test recorded only total changes for this arm. The latter two rows give benchmarks under the first criterion. The external reader matched 81.84% of expected-pay optima but only 59.90% of the actual first-row choices. Even knowing the exact optimum between only replacement at power one and the incumbent would give .000850. Paying to keep some acquired sensitivity can be an improvement over either wholesale reversal or full retention. Whether an office can tell depends on how it evaluates the change itself. Which criterion it ought to adopt requires additional grounds.

See [all means](mix.csv) and [paired blocks](mix_blocks.csv). Both experiments use 32 independent blocks, paired contrasts and two-sided 95% Student limits adjusted by Bonferroni separately within each design. They measure a controlled identification opportunity. They give no estimate of how often these incentives emerge.

[The appointment test](counsel.md) asks what the office would pay to learn from another judge while withholding authority from it.

## Replay

From this directory run `python bounds.py`, then `python test.py run SCRATCH` and `python test.py score SCRATCH`. Repeat the two commands with `mixed.py` in place of `test.py`. The observer and worker code are in [paid.py](paid.py).
