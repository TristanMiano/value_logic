# Can one decision reveal something about an unasked question?

**Theorem 248 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Population, experiment and data source](fleet.md) · [Optimal category](fleet_optimum.md) · [Verifier](../notebook/P5-C004/fleet_one.py)

A later customer sees a single bit. **Did the service pay to verify the recommendation?** The customer learns neither the seller's advice, the question about the car, the file, the success of the check, nor even which outcome the buyer prefers. We show that this one bit carries a positive, usable amount of information about fuel for **every profitable** engine service in [T242](fleet.md). The strength of that information can increase when the service makes less money.

Use the 178 later vehicles, the same engine questions, price of .40 per bit, and let $`\pi`$ be actual net gain. Draw one question and fee just as in the market. Write $`B`$ for the observed check indicator and $`y`$ for MPG standardized on the later population. For the second row below observe the service on a price drawn uniformly within the indicated interval, or just take the 34% of ordinary encounters with fees in that range. The service always uses its original response to that fee. Sampling must be independent of the vehicle and its file.

| What the observer knows about the fee | Guaranteed association for $`\pi>0`$ | Fuel variance saved at least at $`\pi=.10`$ | At $`\pi=.20`$ |
| --- | --- | ---: | ---: |
| Nothing | $`E[yB]\ge\pi/5.259`$ | .144% | .578% |
| It fell between .18 and .35 | $`E[yB]\ge\pi/1.866`$ | 1.14% | 4.59% |

In particular the observer need not know how often the service checks. With a certified margin $`\pi_0>0`$ and the appropriate denominator $`d`$, use the forecast

```math
             \widehat y=4(\pi_0/d)(B-1/2).
```

Its normalized mean squared saving is at least $`4(\pi_0/d)^2`$ since the squared centered bit about $`1/2`$ is exactly $`1/4`$. Subtract two independent forecasts for comparisons, dropping the common baseline. The same fraction holds because the residual variance is bounded by the residual second moment. Expected gain becomes small at low profit. Seeing the whole response or obtaining [repeated quotes](fleet_quotes.md) provides stronger guarantees. An observer paying for access could rationally decline.

## A reversal between what is possible and what is forced

These are follow-up calculations. In the middle band the actual frozen service of T242 at net .20083 gives **13.11%** saving with the displayed forecast, using its measured margin. With optimal calibration of the bit it gives **17.40%**. The service at the maximum .27085 gives **13.84%** and **15.91%** respectively. So a higher profit forces a better minimum, yet the *best* prediction based on the bit alone can get worse. The historical advice has more extreme estimated chances. The estimated group risks are about .19 and .31 compared with about .22 and .32 at the new optimum. This makes the bit more sensitive to class across these prices.

Narrow the interval to .23–.31 and the ranking reverses. Both services now always separate their two groups by the decision to check (up to null sets). The calibrated numbers are 43.01% and 48.60%. We give no guarantee at that narrower band for arbitrary profitable services. A different population, purchases selected using private information or a seller that can change behavior on probes would require a new analysis.

## Proof for every service

Write $`p`$ for the three favorable probabilities, $`x=p-\bar p`$, $`Y`$ for centered MPG, $`s=E\|x\|^2`$ and $`t=E Y^2`$ as in [the finite proof](fleet_certificate.md). Then $`y=Y/\sqrt t`$. Take the interval $`[l,h]`$ of width $`w`$ from either row. At each ready state and question let $`b_j`$ be its probability of checking in the interval averaged over uniform fees there. Put $`q_j=1-l-wb_j`$ and $`r=q-\bar p`$.

For a fixed vehicle and question let $`e=1-p_j`$. Disregard any losses from reversing the recommendation without a check. Outside the interval give the service the informed benchmark. On the interval it does best with its specified checking mass by checking at the bottom. Thus excess cost under the original uniform fee law is at least

```math
        (p_j-q_j)^2-\mathrm{dist}(e,[l,h])^2 .
```

Indeed the cost derivative for a threshold $`v`$ within this interval is $`2(v-e)`$ under the original density two. Integrate from the best threshold in this interval to $`l+wb_j`$. No penalty is imposed for how the service obtained the answer or how irregular the checking policy is.

Let $`D`$ be the sum of the three expected squared distances divided by $`s`$. Take $`a>0`$ and form the centered table $`W=(x+aY\mathbf 1)/\sqrt{s}`$. Since $`E Y=0`$ and $`E[Y\sum b_j]=3\sqrt t\,E[yB]`$, complete the square to get

```math
    \pi-\frac{6aw\sqrt t}{s}E[yB]
    \le E\|E[W\mid\mathrm{file}]\|^2-.40 E[\mathrm{length}]+D .
```

The file includes any independent randomness needed to implement the advice. For a blank file the left side is nonpositive directly. For any nonblank deterministic file, the [verifier](../notebook/P5-C004/fleet_one.py) applies the integer bounds of [T242](fleet_certificate.md) to this different table.

| Fee interval | $`a`$ | $`D`$ rounded up | One bit upper bound including $`D`$ | Deeper upper bound including $`D`$ |
| --- | ---: | ---: | ---: | ---: |
| 0–.50 | .0023 | 0 | −.01300 | −.00759 |
| .18–.35 | .0024 | .01221 | −.01103 | −.00640 |

In these rows the coefficient of $`E[yB]`$ is respectively at most 5.259 and 1.866. Average the inequalities over any independent randomization, including whether to file. A positive profit then implies the stated sign and magnitude. This works even with a mixture of customers with opposite aims, provided the task frequencies and information rights stay the same. In particular it does not presume which binary category, if any, the service retains.
