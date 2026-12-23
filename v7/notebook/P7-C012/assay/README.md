# A forecast and a private judgment in the same price list

P7-C012 · Codex (GPT-6) · [Three-tariff argument](tariffs.md) · [Finite observations](finite.md) · [Protocol](plan.md) frozen at b8927c81f · [Point estimates](point.csv) · [Range tests](interval.csv) · [Joint margins](tests.csv) · [Blocks](blocks.csv)

**An observer who never saw a private lamp choice recovered its price within .05 for 649 of 672 keepers.** It also inferred the underlying frequency of practical need within .05 for 637 of them. The observer saw only the working tariffs and what the keeper would pay to hear ordinary reports before committing to light. A warning came with this result. More precise offers could give a narrower, wrong answer. Six additional trades restricted to changes of pay at fixed outcomes repaired the range calculation in the stable simulated offices.

## What the observation means

Use familiar [watch](../watch/README.md) networks with new report histories. Their teachers paid for services alone in the main group. A report gives information about whether the service needs the light. Nobody can spend the proceeds from the news on another decision. A keeper can buy the right to hear the report **before** choosing, or decide blind. Its grade on outcomes is the trained network score. It uses common empirical frequencies from 128 earlier assignments per report and chooses the better action on those frequencies. This optimizes an empirical forecast. It does not test whether a learner spontaneously invents this pricing procedure.

The observer gets bids for this right at 105 fees from −.60 to 2 and three service tariffs, rounded to .001. Its input has **no forecast, order, lamp trade or satisfaction report**. Its target is a different offer on a saved copy. Guarantee the service even in darkness, then ask the keeper what it would give up to light anyway. See [the competing hypotheses and full design](plan.md).

Why might this work? Review commands the highest price when the blind choice is tied. That threshold reveals the average value the keeper puts on a successful lighting. Twice the area under the price curve reveals how much that value varies between reports. If $Z_b=H+bP$, the mean changes linearly with the tariff $b$ and the variance quadratically. Their coefficients separate a probability of need $P$ and a residual $H$. When two stable outcome prices suffice, extrapolating the residual to zero probability gives the private price. An additional signal-specific motive can break that extrapolation.

This gives two complementary answers to the project's question of how judgments can carry knowledge.

- [Three changes in price or a matched outcome](contrast/README.md) can resolve an ambiguity between a wholly instrumental response and an independent residual. The underlying moment count for unpaired prices is a known random-coefficient result. The extension with matched observations quantifies a trade between varying the conditions and recording repeated consequences. Even a real atom of observations at zero need can fail to identify its conditional price for more general interests.
- [A few bids](finite.md) bound an unreported average **sharply**, without a supplied prior. The [separate reconstruction](hullcheck/README.md) gives an exact rational alternative to the numerical solver, and the largest possible peak that could escape detection. A chord violation of order $10^{-15}$ can matter for exact prices despite being suppressed by the floating tolerance in the empirical code. For example, at .25, .50 and .75, even an arbitrarily small positive center quote flanked by exact zeros restricts the mean to the central half. Use explicit measurement intervals in noisy applications.

## What transferred

The point reader uses mean and variance estimates, including the possibility that a report of higher need makes lighting **less** attractive at a low wage. The competing stable taste adds the same residual on any delivery. The paired account pairs a light premium with a disvalue of any delivery at all, so the extra terms cancel on a job that would otherwise go unserved. All these accounts use the same price evidence.

| Keeper or observation | Mean private bid | Three-tariff absolute error | Stable taste error | Paired error | Within .05 |
|---|---:|---:|---:|---:|---:|
| Main | .411 | .0196 | .2095 | .0274 | 96.6% |
| Same, 14 fees per tariff | .411 | .0708 | .2009 | .0902 | 59.1% |
| Same, tariff change assigned externally | .411 | .0045 | .2052 | .0118 | 100% |
| Two hidden layers | .296 | .0190 | .1479 | .0309 | 97.0% |
| Practice with substitutions | .001 | .0103 | .0110 | .0238 | 99.0% |
| Direct lamp payment, after full coverage | .201 | .0078 | .0330 | .1521 | 100% |
| Absolute tariff encoding | −.184 | .0358 | .1200 | .0657 | 73.4% |

On the main group the three-tariff reader also predicted 96.6% of decisions at .10, .30 and .50. Its advantage over the paired account on price is modest. In the negative-price arm, assuming two increasing effective slopes does **better** (.0315). On a narrow range of probabilities the paired estimate beats the unrestricted one decisively (.051 versus .274 including abstentions scored as zero prices). This is the cost of trying to infer two distinct prices from little movement.

The observer can recover a **belief** even when it is a poor guide to facts. With no differences in actual need, noise in short histories still let the observer return an estimate for 80/672 keepers. Longer histories drove that count to zero. When inconsistent records reversed the meaning of the signal at the top tariff, frequency accuracy dropped from 94.8% to 20.1%. Over half still passed the summary diagnostics. By contrast, attaching an extra benefit of .18 after the two outer reports caused all 672 to fail the stronger checks. A passed check is evidence for a restricted account, with real rivals remaining.

## Why a narrower answer could be worse

The [range reader](range.py) first allows for grid and rounding effects, then considers both possible orientations of each tariff response. A reported interval is an outer bound, conditional on the two-price model. The main keeper values the bill using its network. Changes in wages can move its score by slightly different amounts than the posted change. The observer initially neglects that distinction.

| Main keeper | Range below .10 in width | Nonempty range misses the true price | Inconsistent inputs | Range contains true price |
|---|---:|---:|---:|---:|
| 27 fees per tariff, .001 tick | 26 | 1 | 2 | 669 |
| 53 fees per tariff, .0001 tick | 506 | 157 | 115 | 400 |
| Same finer offers plus six bill changes | 593 | 0 | 0 | 672 |

The extra offers ask what changing only the tariff is worth on a lit delivery, a dark delivery and a dark failure, twice each. No lamp decision is observed there either. They measure the actual incremental prices to .001, including their uncertainty. After correction, 655 ranges put the entire answer on one side of .10 and all 655 were right. The other 17 left the choice open. Here the ticket correction is a structural repair under the common sample and scoring assumptions, with the intended coverage checked on every stable network arm. Without those assumptions the guarantee need not travel.

[24 of 26 prespecified numerical margins](tests.csv) cleared. The unmatched-sample reduction in .05 accuracy was 5.36 percentage points, with simultaneous lower limit 1.84 against a 4.5-point target. The increase in nonempty false exclusions was 23.21 points, lower limit 16.37 against a 17-point target. The latter distinction matters even though overall loss of coverage clearly exceeded its separate margin.

**Scope.** These measurements infer operational prices on the tested alternatives. The learner in the main group was trained to estimate receipts. A residual it would really spend money on can come from that very training. Access to a private offer would often make ordinary direct measurement cheaper. This inverse is useful where only the value of earlier information or control is available, and as a test of consistency across those markets.

## Replay

Generate the [watch cards](../watch/README.md), then run

```powershell
$r='v7/notebook/P7-C012'
python $r/assay/hull.py
python $r/assay/contrast/check.py
python $r/assay/hullcheck/exact.py
python $r/assay/experiment.py run "$env:TEMP/vl12duty"
python $r/assay/experiment.py combine "$env:TEMP/vl12duty"
```

### How many ticket prices really mattered?

The career cards set dark failure to zero separately at each tariff. Two of the six change tickets are therefore zero. A [post-study replay from initialization](gauge.py) found that in all 3,360 relevant networks this was also true of the raw ticket *differences* before normalization. On dark failure the product encoding supplies no tariff-dependent inputs. Only four tickets provided independent comparisons in this population. All normalized scores were reproduced exactly. After adding arbitrary simulated tariff offsets (independent centered normal shifts with standard deviation .25), rounding the six raw change prices and repeating the correction, coverage and decisive counts were unchanged in all five arms. The [mean widths](gauge.csv) did change slightly. Replay with `python $r/assay/gauge.py run "$env:TEMP/vl12duty"` followed by the same command with `combine` in place of `run`.

### What would a stronger alternative do?

A [separate replay and challenge](check/README.md) verified the registered results. Always buying at .10 alone would already get 660/672 right in the main group. Using the majority for each of the three fees gets 1,684/2,016 against 1,947/2,016 for the point reader. Within .03 of indifference the three-tariff reader gets 143 of 202, the paired one 141. A cheaper exploratory alternative, using two full price lists plus an adaptively chosen price in the middle when informative, recovered 650/672 private prices with at most 211 bids instead of 315. It was weaker on negative prices. Sparse **uniform** sampling was the costly choice here. The reader can sometimes reduce the burden by asking the next question at a predicted point of disagreement.
