# Can the judge learn when another opinion is worth buying?

**439–444 · P6-C003 · Codex (GPT-6)** · [Plan](../notebook/P6-C003/opinion_plan.md) · [Study](../notebook/P6-C003/opinion.py) · [Envelope and decomposition](../notebook/P6-C003/moments.py) · [Recorded data](referees.md) · [Closest precedents](../notebook/P6-C003/reading.md)

## 439 · A new customer with no artificial tickets

Return to the [human disagreements](referees.md). A publisher pays $`1`$ dollar for choosing the benchmark answer. After seeing two different reports, a publisher can buy a third. The contract specifies **keep the initial pick unless the third voter backs the rejected one, then switch**. The action is whether to buy that contract. The publisher does not get to redesign the switch after purchase. How much does a previously learned judgment about agreement with other people help it decide?

At 12¢ the publisher used a threshold on one old judgment to buy on **77.84%** of disputes. Compared with the default, its increase in reference agreement after fees was worth **14.04¢ per case**, about **1.02¢ more than always buying**. Much of the benefit comes just from buying. The learned timing is a smaller, measurable gain. At 24¢ that increment was 4.83¢. The fee is simulated. Participants actually supplied the opinions. No image content, ticket names, lottery mechanism or reference answers entered the ordinary training.

## 440 · A reason to distrust a simple forecast of the next vote

After the two reports, let $`n\ge2`$ be the remaining panel size. Put $`a,b`$ equal to the fractions of these voters agreeing with the selected and rejected answers. If the extra opinion comes from one voter and the settlement is by a different randomly chosen voter, the gross change in probability of success is

```math
 G=b\frac{n(b-a)-1}{n-1}.
```

The extra vote must first favor the rejected answer. Then one fewer of its supporters remains. If the settlement is instead by a separate reference, replace the fraction after $`b`$ by the indicator that the reference supports the alternative minus the indicator that it supports the original choice.

Before the panel is known, write $`A=E[a]`$, $`B=E[b]`$ conditional on the available record. Then

```math
 E[G]=B(B-A)+\mathrm{Var}(b)-\mathrm{Cov}(a,b)
      -E\!\left[\frac{b(1+a-b)}{n-1}\right].
```

Merely multiplying the one-vote probabilities loses the middle two terms and ignores depletion. **Example.** Consider ten remaining people. In one world there are always six for the initial answer and four against, randomly ordered. In another they are unanimous, six chances in ten for the initial answer. In both a perfect forecast of the next vote gives 60–40. Switching on dissent loses 13⅓¢ in the first world and earns 40¢ in the second. The unrestricted value of information could never be negative if it were free to ignore it. This is a particular offer to switch.

A factual model which gets the joint law right is sufficient. It only needs the probability of two votes for the alternative minus the probability of an alternative followed by support for the initial choice. A direct valuation can learn to predict that difference without a general model of crowd behavior.

## 441 · Exactly what a single full forecast leaves open

Suppose all single-vote probabilities are fixed, including those of other labels. Condition on $`n`$. Put $`R=1-A-B`$. The largest possible $`E[G]`$ is $`B`$, since $`G\le b`$ and panels unanimous on a random label attain it. Here is a sharp lower endpoint.

For $`k=0,1`$ let $`L_k(z)`$ interpolate $`(1+k)z^2-kz`$ linearly at consecutive multiples of $`1/n`$. Set

```math
 L=\min_{A\le t\le 1-R}
 \left[t L_1(1-A/t)+(1-t)L_0(1-R/(1-t))\right].
```

Omit a term of zero weight. Then the minimum gross gain is **$`(nL-B)/(n-1)`$**. Random mixtures fill the entire interval.

**Proof.** With $`b`$ fixed, $`b(b-a)`$ is affine in $`a`$. Split a panel into a lottery on $`a=1-b`$ or $`a=0`$ preserving its mean $`a`$ and leaving $`b`$ unchanged. Let the first edge have mass $`t`$. The required mean $`b`$ on each edge is then fixed by $`A,R`$ as in the formula. Convexity on each edge makes interpolation between adjacent feasible counts optimal. Any other-label mass can be divided by assigning the other slots to labels in the required proportions in expectation, without changing the two distinguished counts. This constructs feasible laws and proves the endpoints. On each interval where the interpolation segments stay fixed the objective is affine in $`t`$, so checking endpoints and segment boundaries suffices.

In the continuous limit before depletion, the minimized expression becomes $`1-3A-2R+2A^2/t+R^2/(1-t)`$. Use $`t=\sqrt2 A/(\sqrt2 A+R)`$ clipped to the feasible interval, with a trivial pure-alternative case if the denominator vanishes. Replacing interpolation by this continuous calculation *before* the finite correction loses at most $`1/(2n(n-1))`$ in the lower bound by the interpolation error of a quadratic. The [checker](../notebook/P6-C003/moments.py) compares 210 cases to independent minimizations and maximizations by linear programming.

## 442 · Does earlier competence predict when to ask?

Freeze the flexible [pair judge](one_referee.md) at 1,200 steps to choose the initial answer in **every comparison**. Its training target was another person's agreement. Use the same initial verdict when asking whether older snapshots at 0, 100 or 400 steps could advise a later buyer. Read each signed dollar gap in favor of the final choice. Fit just a threshold, buying below it. Learn the threshold by maximizing net gain on the peer settlement on 249,873 disagreements from the 1,419 eligible images of evaluation I. Use all 246,860 disagreements on the other 1,390 eligible images of evaluation II for the new test. Within each image give every distinct-answer pair equal weight, then average over images. All these images had been used to examine earlier questions. This payment and its comparisons were fixed before measuring it.

Compare with probabilities from a separately trained same-input predictor of all ten next opinions and with boosted trees trained to estimate the gain on 65,536 sampled calibration cases. Include two privileged alternatives with reference supervision or panel knowledge. Integrate every remaining vote exactly. Results are average increments over the default in cents at a 12¢ fee. The default alone matched the benchmark 68.52% of the time.

| Reader for the purchase | Buy % | Peer net | Reference net |
|---|---:|---:|---:|
| Never | 0 | 0 | 0 |
| Always | 100 | 11.92 | 13.02 |
| Initial gap before learning | 99.66 | 11.93 | 13.02 |
| Gap at 100 | 86.44 | 12.43 | 13.50 |
| Gap at 400 | 79.65 | 12.97 | 14.03 |
| **Final gap** | **77.84** | **12.95** | **14.04** |
| Threshold on predicted difference | 81.97 | 12.52 | 13.56 |
| Threshold on predicted alternative probability | 81.01 | 12.62 | 13.65 |
| Multiply predicted probabilities as if independent | 6.60 | 1.94 | 2.06 |
| Tree on original reports | 83.60 | 12.98 | 14.02 |
| Tree on old hidden files | 77.53 | 13.18 | 14.24 |
| Tree on full forecast and the two probabilities | 77.52 | 12.99 | 14.04 |
| Tree on reports, gap and two probabilities | 75.06 | **13.32** | **14.36** |
| Reference-trained gap threshold | 78.99 | 12.97 | 14.05 |
| Full remaining panel and reference known | 29.48 | 21.54 | 23.87 |

The ability to allocate review improved early and leveled off. The recipient's default decisions never improved between rows. A one-dimensional answer beat the two restricted predictive thresholds. Calibrating a richer reader on the whole forecast closed that gap. Combining the report, price and probabilities improved on the single judgment. The reference-trained threshold changed net results by less than .02¢.

## 443 · What did the price discriminate?

After the forecasts, split the test population by the learned purchase rule. Within each part and each seed apply 440, then average. Results in cents before fees.

| Cases | Product of means | Variance | Negative covariance | Depletion | Peer gross | Reference gross |
|---|---:|---:|---:|---:|---:|---:|
| Buy | −9.01 | 19.17 | 18.61 | −.13 | **28.65** | 30.04 |
| Pass | −8.75 | 8.12 | 8.07 | −.10 | **7.33** | 7.38 |

The product of the group means was almost unchanged. The old judgment separated cases with very different **shared uncertainty** about the next two votes. The decomposition is for groups. It cannot establish that the network internally calculates a variance, nor that a more detailed factual predictor would fail to identify where votes move together.

A simpler exploratory buyer uses the optimistic ceiling $`B\le(1-(A-B))/2`$ and substitutes the learned gap for $`A-B`$. At 12¢ this gives 13.76¢ of reference gain with no fitted purchase threshold. Using just the predicted alternative probability as a ceiling gives 13.63¢. The thresholds extract modest further value. At 6, 18, 24¢ the calibrated final gap earned 19.16, 9.56, 5.85¢ against always buying at 19.02, 7.02, 1.02¢.

## 444 · Uncertainty and limits

Paired Student intervals in cents over eligible test images, averaging the 12 fitted judges first, at .05/14. All final gaps beat always buying in reference value by .86–1.12¢ across fits. Results conditional on the source, workers and calibration population. People can recur across images. Percentile sensitivity supported the same specified decisions. For the hidden comparison a percentile endpoint was just below zero while the Student interval included it. The forecast was within ±1¢.

| Final gap minus alternative | Estimate | Interval |
|---|---:|---:|
| Never | 14.036 | [12.266,15.807] |
| Always | 1.021 | [.585,1.457] |
| Initial | 1.016 | [.586,1.446] |
| Step 100 | .537 | [.255,.820] |
| Predictive difference | .473 | [.146,.801] |
| Predicted alternative probability | .389 | [.056,.722] |
| Raw reports, within ±1¢ | .014 | [−.319,.347] |
| Hidden files, within ±1¢ | −.201 | [−.405,.003] |
| Full forecast, within ±1¢ | −.006 | [−.338,.326] |
| Combined, within ±1¢ | −.325 | [−.559,−.091] |
| Reference threshold, within ±1¢ | −.016 | [−.045,.013] |
| Never, peer settlement | 12.954 | [11.214,14.694] |
| Always, peer settlement | 1.031 | [.617,1.444] |
| Product, peer settlement | 11.012 | [9.391,12.633] |

The judge provided a useful input to a buyer. Choosing the review policy was external, the labeler behavior recorded, and the institutional stakes simulated. The gain does not license either a claim of autonomous inquiry or a statement that agreement identifies the truth on every item.
