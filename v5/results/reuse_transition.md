# When different judgments start teaching the same facts

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [General comparison](record_choice.md) · [Proof](record_proof.md) · [How to test a finite case](record_tests.md)

Two businesses depend on different advisers. Each keeps a file before finding out which of its advisers a client will ask about. Ask whether the business would pay for a common factual account, even if nobody rewarded accuracy on a question outside its own list.

Consider an example in which the number of distinct uses of each file rises from 1.10 to 1.25 per underlying bit. Hold the number of paying customers, price of storage and expected stakes per use fixed. A direct response to the greater variety would be to accept worse answers on some jobs. The following model instead predicts a switch.

| Per use in the large-file limit | 1.10 questions per bit | 1.25 questions per bit |
| --- | ---: | ---: |
| Gross gain from the chosen record | .04756 | .08000 |
| Price of keeping it | .04069 | .07600 |
| Net gain | .00687 | .00400 |
| Fraction of the file's information retained | .53535 | 1 |
| Chance of recovering the entire file | 0 | 1 |
| Gross gain for a fresh independent use of equal stakes | 0 | .08000 |

Greater diversity makes the old office's work harder and its knowledge **more useful to others**. In the first economy paying that office a further .003 per use for complete transfer, scaled to the realized expected benefit of reuse, can also cause the switch. Telling the office just one specific future question in advance can avoid the switch entirely.

## Proposition 78 · The price, variety and timing of requests

Take [Theorem 77](record_choice.md) with a single group, $`m/k\to\alpha>1`$, entries $`X_j=\pm1`$ and the two table ensembles there, uniform signs in the unstructured case. The adviser check pays one with probability $`(1+w\sigma_j X_j)/2`$. The request selects a column uniformly and independently, with uniform fee. The client wants either success or an error as in [Proposition 76](many_judges.md). The record is chosen after the table is known. **All** orientations $`\sigma_j=\pm1`$ give the same problem after reversing the corresponding predictions, up to the constant no-record earnings.

Work in units of $`b=w^2/8`$, the gain from knowing the answer on a balanced question. Gross gains are relative to bidding one half, which is optimal without a record up to vanishing error in these ensembles. At posterior mean sign $`z`$, the optimal threshold is $`(1+w\sigma_j z)/2`$ and the conditional gain over bidding one half is $`bz^2`$. Let the full-file price be $`\tau b`$. Put

```math
 J(s)=1-h_2((1+s)/2),\qquad
 B_\alpha(\tau)=\max_{0\le s\le1}\{s^2-\tau\alpha J(s)\}.
```

Then the optimal net gain in these units tends to

```math
 \max\{1-\tau,\ B_\alpha(\tau)\}.
```

For a fair binary entry, a one-question signal producing posterior mean $`z`$ costs $`E J(|z|)`$ bits. Its best net gain cannot exceed the displayed scalar maximum. A noisy copy of the sign with flip probability $`(1-s)/2`$ realizes it exactly for the one-question problem. This proves the formula by Theorem 77.

* When **keeping the file** wins strictly, every sequence approaching optimality recovers the file with probability tending to one. Indeed, in the linear ensemble, distinct files differ on a positive fraction of the tasks with high probability. Choose $`a>0`$ with $`\alpha(1-h_2(a))>1`$ and union bound the binomial tail over the nonzero differences. In the independent table the same bound controls the **expected fraction of files** with any such close neighbor. Drop the vanishing bad fraction. The loss from imposing a common threshold on two different rates, summed over both, is at least $`w^2/4`$ on each differing column. Thus the separation requirement holds.
* When **separate answers** win strictly, the best probability of recovering the file tends to zero. Gross gain in the above units tends to $`s^2`$ and the fraction of information retained to $`\alpha J(s)`$ at the maximizing $`s`$. Indeed at a differentiable price the slopes of all nearly optimal affine net-gain lines converge to the derivative of the limiting optimum, by bounding with secants on each side and then shrinking the interval. Slopes are minus information fractions. The [flag argument](record_proof.md) also implies vanishing gain on new independent questions.

### Where the switch occurs

The ratio $`\mathrm{arctanh}(s)/s`$ increases from one to infinity. Thus the scalar optimizer is zero at $`\tau\alpha\ge 2\ln 2`$ and otherwise solves

```math
 \frac{\mathrm{arctanh}(s)}s=\frac{2\ln2}{\tau\alpha}.
```

When $`\alpha\ge2\ln2\approx1.3863`$, separate answers never win with positive gain. Indeed $`J(s)\ge s^2/(2\ln2)`$. The office switches from vanishing information to almost complete recovery at price ratio one, as attention becomes cheaper. At equality erasure and revelation can each be optimal to leading order.

When $`1<\alpha<2\ln2`$, the office begins keeping useful specialized answers as the price drops below $`2\ln2/\alpha`$. It first prefers the file at the unique crossing in $`0<\tau<1`$ of $`B_\alpha(\tau)`$ and $`1-\tau`$. To see uniqueness, their difference is zero at zero with right derivative $`1-\alpha<0`$, is strictly convex up to the point where the scalar optimizer reaches zero, and is positive at one. At a crossing a range of mixtures can approach the optimum. For instance, at $`\alpha=1.10`$ the lower crossing is approximately .85972. The opening table uses $`w=.8`$ and $`\tau=.95`$. It gives limiting predictions. The convergence proof alone supplies no small-file error bars. [Proposition 89](record_tests.md) gives separate bounds for 60-bit files, including the cost of missing the optimum.

## Corollary 79 · An unknown use can be worth paying for

Consider any of the old portfolios in Theorem 77. A sponsor can pay for the record's usefulness on a **new, independent** uniform sign table or a new random binary linear check, drawn after the record design. Pay $`r\ge0`$ times the expected squared posterior bias on that question. In the binary decision model this is proportional to gross improvement over the half-price policy. Use the same monetary units as $`F,B,c`$. The best net reward tends to

```math
 \max\{F-c+r,\ B(c)\}.
```

To see this, let $`P`$ be file guessing success. The [one-bit argument](record_proof.md) bounds the old net by

```math
 P(F-c)+(1-P)\max\{F-c,B(c)\}+o(1).
```

The new payment is at most $`rP`$. When $`B(c)\ge F-c`$ this gives the stated result by linearity in $`P`$. Otherwise use the old optimum plus $`r`$. Keeping the file achieves the first term and the old separate scheme gets at least the second. For $`r>0`$ strictly above the switching price, every near optimizer must have $`P\to1`$, **even if the old decisions alone did not separate the files**. Below a positive switching price it must have $`P\to0`$.

In the first column of the opening table the threshold is $`(.0858832-.05)\cdot.08\approx .00287`$, less than four percent of the full gain on the new use. With no such compensation, a demand for the new account can impose a cost on the old organization. In return the successor receives roughly .08 per use. A payment contract would require a way of settling realized value against the baseline. A pilot, noise in the payment and disclosure of the new questions can change the economics.

If $`l=o(k)`$ **particular** future questions are known before filing, append their answer bits. This costs at most $`cl/k`$ more and provides full transfer to that panel, while preserving the old payoff. In the strict specialization regime this augmented record is still nearly optimal on the old tasks and has vanishing probability of exact file recovery. Testing only on an announced small panel can make a specialized scheme look universal.

### Freedom of ends under the same pressure

Of $`2^m`$ possible orientations, every one has the same incremental value of a record. On the same file, service and fee, two full-information policies disagree about purchase with probability $`w`$ times the fraction of signs on which they differ. Independent uniform orientations therefore disagree with probability $`w/2`$ on average. For any fraction $`d<1/2`$, the proportion disagreeing less than $`wd`$ with a fixed orientation is at most $`2^{-m(1-h_2(d))}`$. In the full-file regime near-optimal policies approach these comparisons, because at uniform fees a probability of mistakes $`a`$ relative to a threshold costs at least $`a^2/4`$ by placing the errors nearest the threshold.

This counts consequential disagreement in an explicit comparison population. It does not estimate the distribution of naturally evolved objectives. Repeated selection for gross earnings at **exactly** balanced service rates gives no advantage to flipping these signs. Selection for the outcomes produced, a correlation with fee levels or unequal prevalence across tasks can alter that conclusion. The [earlier selection calculations](freedom_and_selection.md) give examples of pressure on ends.
