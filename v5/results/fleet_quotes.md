# How many decisions make the fact usable?

**Theorem 243 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Vehicle result](fleet.md) · [Price proof](fleet_certificate.md) · [Numerical checks](../notebook/P5-C004/fleet_pressure.py)

The previous customer knew the probabilities of the seller's decisions. Another can only see decisions when offered a price. Can that customer compare the fuel economy of two cars? What if the judgments are irregular or the seller randomizes?

Use the exact finite setting of [T242](fleet.md). Keep the same filed state for each car. On each of the three questions, divide the fee range into $`r`$ equal intervals. Ask once at an independent uniform fee in each interval. Score yes by 1, no by 0 and a check by $`1/2`$. Average the scores for each question to estimate $`h_j`$. This requires independent action coins on replay, the ordinary response rule and no learning during elicitation. It needs no answers to the underlying checks. Use the same coefficient $`-26`$ on each question.

For every service with actual net gain $`\pi`$, the fractional saving on MPG, relative to guessing the later mean, is at least

```math
                    1.2\,\pi - 3.605/r^2 .
```

This applies also to **predicting the difference on two independent cars** against guessing zero difference, with independent elicitation and **no mean needed**. Subtract the forecasts. The fractional error then uses residual variance instead of its second moment. Thus at $`\pi=.10`$ just eight offers per question, 24 decisions per car, guarantee at least **6.36%** saving on differences. At the measured net .20083 of the frozen engine service, the bound is 18.46%. The service itself saves about 41.58% in this test, computed from its actual threshold responses.

## Why irregular advice does not spoil the rate

For one question conditional on the ready state, let the probabilities of yes, no and check be $`g,h,b`$ (here $`h`$ denotes the no probability only). Let $`\Delta`$ be the excess cost of buying its fraction of checks at the wrong prices, the last term of [T182](judgment_review.md). Work with the price quantile in $`[0,1]`$. Compare with the ideal response that buys on $`[0,b)`$ and takes the majority unverified action elsewhere. A probability $`m`$ of checks outside this interval means the same mass is missing inside. Even putting both displaced sets as close as possible to the boundary costs $`\Delta\ge m^2/2`$ since the price is half the quantile. The probability of the minority unverified action is at most $`\sqrt{gh}`$.

Bound variance within each interval by squared deviation from the ideal constant there. In the one interval containing the boundary, use the midpoint between the majority score and $`1/2`$, at squared distance $`1/16`$ from either. Changes between a check and the majority action elsewhere cost at most $`1/4`$ in squared deviation, and minority actions cost at most one. Independence across strata now bounds the variance of the estimated mean score by

```math
 \frac{1}{16r^2}+\frac{\sqrt{\Delta/2}+\sqrt{gh}}r.
```

This estimate is unbiased. Across three questions use Cauchy–Schwarz and average over states. With $`J`$ the sum of the expected $`\Delta+gh`$, $`s,t`$ as in the [certificate](fleet_certificate.md) and $`A=26^2/t`$, the cost of sampling in fractional fuel units is at most

```math
        A\left(\frac{3}{16r^2}+\frac{\sqrt{(9/2)J}}r\right).
```

But the price proof guarantees at least $`1.2(\pi+J/s)`$ before sampling. Minimizing their difference over all $`J\ge0`$ gives the claimed guarantee with constant $`3A/16+(9/2)A^2s/(4\cdot1.2)=3.60414\ldots`$. The same deviations that make a response hard to measure also cost the seller. Using that cost restores the inverse square rate.

## What if the customer wants a level?

With no reliable baseline, take $`k`$ independent calibration cars from the same population with actual MPG and the same elicitation rights. Set the intercept to their average residual after applying the fixed slopes. With independent sampling, the mean square error on a new car is exactly $`1+1/k`$ times the variance of the residual. With access to the full response probabilities, for example, at net .10, eight such grades guarantee saving at least $`1-(1+1/8)(1-.12)=.01`$. The actual frozen engine file with the fixed slopes then saves .3478 in expectation. Selection on who receives a calibration grade could undo this argument.

The result counts queries. A customer must weigh the value of that precision against the actual cost and availability of repeated access. It does not assume those offers or the calibration cases are free to a subsequent buyer.
