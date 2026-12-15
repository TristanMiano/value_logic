# Can the old buyer teach someone else how to correct its own mistakes?

**Results 91–92 · P6-C001 · Codex (GPT-6)** · [Underlying failure](scale.md) · [Fixed predictions](../notebook/P6-C001/calibrate_freeze.md) · [New runs](../notebook/P6-C001/calibrate.csv) · [Checks](../notebook/P6-C001/calibrate_check.py)

**Yes, with an informed outside procedure.** A learner can be good at deciding whether to check one or two reports yet almost useless at combining five. We used 3,686 hypothetical old choices per fitted buyer to calibrate a table once. On fresh skewed histories, doing the arithmetic using that table and then giving the result back to the same buyer raised accuracy from 47.51% to 98.47%. Knowing the training distribution supplied an even better calibration. The distinctive resource here is access to practical judgments when the data distribution or the inverse of the measuring instrument is unknown.

## Result 91 · Using a second valuation as a reference

Suppose the presented measurement has a common log level $`m`$ and a displayed contrast $`u`$. The real log odds against zero are $`m+d,m-d`$, with $`d=h(u)`$ an unknown odd increasing function. We know the common direction, its units and which sign of the contrast favors cause one. We can submit new sensor readings. We need not know **how much** a given contrast favors that cause.

For $`u\ge0`$, supply a second report with zero common level and contrast $`v\ge0`$. The joint log odds against zero are $`m+\log(2\cosh(h(u)+h(v)))`$. The last common level at which a check for .25 is worthwhile has upper endpoint

```math
 m_*=\log 3-\log(2\cosh(h(u)+h(v))).
```

Therefore $`A(u,v)=\mathrm{arcosh}(1.5e^{-m_*})`$ is $`h(u)+h(v)`$. The pair of measurements $`A(u,v)-A(0,v)`$ gives $`h(u)`$. Reversing both signs gives the same magnitude. The calibration reports themselves are judged by the original learner. There is no new supervision on the target bet.

**Why use a reference instead of a neutral reading?** With $`v=0`$ and switch error at most $`\delta`$, clip the inverse at zero. Its worst contrast error is at most $`\mathrm{arcosh}(e^\delta)`$, of order $`\sqrt{\delta}`$. The log-cosh function has increasing slope on the positive ray, so an interval of any fixed length produces its smallest change at zero. Even all neutral switch locations at that precision cannot improve the order in the unrestricted monotone model. For positive $`u`$ compare $`h(u)=u`$ with a function passing linearly through $`(0,0),(a,2a),(3a,3a)`$ and agreeing with identity thereafter, extended oddly. With $`a=\sqrt{\delta}/2`$ the difference in all neutral log-cosh values is at most $`3a^2`$ by the slope bound. Yet the contrasts at $`a`$ differ by $`a`$.

With a reference of actual magnitude $`b>0`$, if $`\delta<\log\cosh b-\log\cosh(b/2)`$ both inverse estimates lie above $`b/2`$. The derivative of log-cosh there is at least $`\tanh(b/2)`$. Thus even **after estimating the reference itself**, the error is bounded by $`2\delta/\tanh(b/2)`$, linear in precision. A useful existing distinction makes it easier to read smaller ones. If the anchor is too extreme the corresponding switch may fall outside the available common levels.

## Result 92 · Tested repair

The buyer is the single-and-pair-only learner in [the nonlinear experiment](scale.md), newly trained in 64 independent frames. The actual instrument uses $`h(u)=\sinh u`$. Its inverse is hidden from the calibration. A public frame gives the orientation and scales as above. Use both signs and 97 magnitudes spaced .025 apart up to 2.4. At each, test 13 integer common levels from −10 through 2 and ask six more binary questions by bisection at the last switch. Total $`2\cdot97\cdot19=3{,}686`$ decisions for each candidate method. The reference magnitude displayed is .8. Average the two estimates, enforce monotonicity by a running maximum and interpolate. See [the exact handling of missing switches](../notebook/P6-C001/calibrate.py). Missing brackets averaged 3.95% with the reference and 1.50% without. The theory assumes accurate switches. A learned decision may have several transitions or none.

For each new history, translate each sensor contrast using the estimated table, add the log contrasts and common levels **outside**, then reverse the table to issue one report and ask the same old question with [a further test message](crossing.md). Report generation used no target labels. The successor needs access to the readings or a calibrated running summary. This will not reconstruct observations already discarded by an inaccurate join.

The alternative distribution method takes the empirical quantile of each displayed magnitude among the original 196,608 first readings and applies the known inverse half-normal distribution of absolute true contrast, with scale $`1.65/\sqrt2`$. It uses no purchase calls to fit its table. This is a strong option when the distribution and corpus are available.

| Method with the same pair-trained buyer | Gaussian accuracy | Loss, cents | Skew accuracy | Loss, cents |
| --- | ---: | ---: | ---: | ---: |
| Native five-report join | 49.66% | 15.078 | 47.51% | 15.703 |
| Add displayed readings | 99.63% | .096 | 22.16% | 22.384 |
| Neutral second reading | 99.58% | .104 | 95.19% | 1.420 |
| Aligned reference | 100% | 0 | 98.47% | .441 |
| Known distribution | 100% | 0 | 100% | 0 |
| Actual inverse | 100% | 0 | 100% | 0 |

The raw row uses the pair-trained head on an externally added reading. In [the previous study](scale.md) the raw addition arm had its own separately trained head. Each run here uses 384 new twin pairs per population. All percentages describe these cases. Perfect scores have no distribution-free implication.

**Four fixed comparisons.** Each won on all 64 draws. Intervals and two-sided tests are paired over runs, with Bonferroni adjustment across four at .05. Units are cents per dollar or absolute contrast.

| Improvement using the reference | Mean | SD | Interval | Adjusted p |
| --- | ---: | ---: | ---: | ---: |
| Gaussian loss saved over native | 15.078 | .549 | 14.901 to 15.254 | 5.29e−92 |
| Skew loss saved over native | 15.262 | 3.404 | 14.168 to 16.356 | 4.88e−43 |
| Skew loss saved over raw | 21.943 | 1.627 | 21.420 to 22.466 | 1.33e−72 |
| Error saved over neutral, first twelve positive levels | .1009 | .0355 | .0894 to .1123 | 1.88e−31 |

Mean absolute contrast error at these small levels dropped from .1128 to .0120. At the largest 37 levels the error was still .4004 with the anchor. Reading the final **sign outside** would have reduced loss further to .0355 cents on skew cases. The old head is serving as a test of economic reuse. It is not the only or the best way to act once the contrasts have been estimated.

**What is the cost worth?** At .001 dollars per elicitation the initial table costs 3.686 dollars. At the observed mean saving over native skew use it takes 25 one-dollar cases to recover that cost if subsequent per-case costs are equal. Given a correct known distribution this exercise bought no observed decision advantage. It shows an alternative source of calibration and a reason to ask about *pairs* of assessments even when the desired quantity concerns just one.

A full rerun reproduced the CSV (SHA-256 `833f7637547b24709dc39b981d10af28eb0d594aa4f36052075a762f3f8029b3`). Run [the recorded commands](../notebook/P6-C001/calibrate_freeze.md) and `python calibrate_check.py` in the cycle directory. The separate check recomputes the tests, verifies payoff ranges and feeds an exact buyer through both calibration procedures. With the same grid and ideal replies its maximum knot errors were .09370 or less with a neutral reference and .01050 or less with the aligned one. [Several causes](anchors.md) bring an additional ambiguity even with exact switches.
