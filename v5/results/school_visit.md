# Reading a named specialty from one ordinary comparison

**T352 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Market and exact insider frontier](balanced_schools.md) · [Response arrays](school_reader.md) · [Rational enumeration](../notebook/P5-C005/visits.py)

What if a later customer never sees either archive or a response array? At a particular cap a single ordinary comparison can say which two **forecast classes** occurred. The cost of learning which worker belongs to which class is quite different.

Use [T280](named_relations.md), two schools and three grades, at $`R=H_2(1/3)-H_2(1/6)`$ bits per worker. Both demands have fixed positive shares. Consider any sequence of services whose loss relative to the optimum tends to zero. Take a single uniform target worker from either school. Observe an ordinary decision about that worker with a fresh uniform partner. Ask whether the target is in the specialty fixed by the second buyer. No other judgments, histories, book entries, realized grades or source identifiers are observed. Repeated observations use the same worker and files, independent uniform partners, fresh fees and independent action coins. Keep the number of observations fixed as archive size grows. The service cannot distinguish inspection from ordinary use.

## Sharp gains

The individual file saves $`F=1/12`$ of squared error, or 37.5% of prior variance. Entries below give the **percentage of the original variance** guaranteed by the specified observations. These are limits. The comparison does not impose equal costs for obtaining the records.

| Retained per encounter | One | Two | Three |
| --- | ---: | ---: | ---: |
| Check or no check | 1.29% | 2.53% | 3.73% |
| Accept, reverse or check | 3.64% | 6.93% | 9.91% |
| Act and fee | 6.25% | 11.44% | 15.76% |
| Act on a selected visit with fee between $`7/24`$ and $`9/24`$ | 18.75% | 30.47% | 35.39% |

The band occurs on one visit in six. With control of the queried name, three retained visits there take eighteen ordinary encounters in expectation. A passive log of randomly assigned workers incurs an additional wait for that name. Only the fee **interval** matters in the limit. The last row can also be read as the gain conditional on a stated opportunity. The reader of every act and price may always ignore records, so the selected row supplies no equal-budget advantage over that reader.

## Why the decision means this

From T280 the conditional membership probabilities converge to $`5/6`$ on the high class, $`1/6`$ on the low class. Their frequencies converge to $`1/4`$ and $`3/4`$. In units of $`1/\sqrt{24}`$ the membership coordinate $`X`$ of T350 is respectively 3 and −1. Given the files the probability the earlier recommendation holds is asymptotically the same on both jobs, since the other two grades split the remaining mass equally.

| Pair class | Match chance | Act below boundary | Boundary | Act above |
| --- | ---: | --- | ---: | --- |
| Both high | $`17/24`$ | Check | $`7/24`$ | Accept |
| One high | $`5/24`$ | Check | $`5/24`$ | Reverse |
| Both low | $`9/24`$ | Check | $`9/24`$ | Reverse |

**Convergence.** Use T350's direct empirical posteriors with T284 and the unique fixed label in T280. At zero limiting loss each covariance is maximal in that direction and its posterior law is the unique binary optimum. The array of pair probabilities therefore approaches this three-cell table in mean absolute error, after assigning each worker to the nearest forecast class. Errors in optimal action conditional on the actual probabilities also vanish. Indeed outside a band of width $`\eta`$ on either side of a fee boundary, and for probabilities within $`\eta/2`$ of their table values, a wrong action costs at least $`\eta/2`$ for small enough $`\eta`$ because all three probabilities are separated from half. Take the large-population limit then $`\eta\downarrow0`$. Any fixed collection of visits is covered by a union bound, including conditioning on the displayed positive-mass band. The joint law of the hidden target and observations thus approaches the same experiment for all qualified sequences, in total variation by coupling with the same fees. A posterior mean computed from the table is a common reader. No reader using only those observations can beat the limiting conditional mean. A worker's address by itself need carry no extra information, as one can secretly randomize the names in the implementing books.

**One observation.** With the fee hidden, the two laws of (accept, reverse, check) given high and low target classes are $`(5,21,22)/48`$ and $`(0,16,32)/48`$. Conditional means give $`395/4071`$ of $`F`$ for the three acts or $`75/2183`$ of $`F`$ for checking alone. With the fee retained the four intervals in increasing order give fractions $`0,1/5,1/2,1/5`$ of $`F`$. Weighting by lengths under the original fee law gives $`1/6`$. On the middle informative band all three unordered pairs have distinct acts. By exchangeability one learns the average of the two forecast coordinates, worth half the variance of either.

**Repeated opportunities.** In the band one unmixed pair identifies the target's class. With $`n`$ mixed pairs the remaining alternatives have unnormalized masses $`p(1-p)^n,(1-p)p^n`$ for $`p=1/4`$. Only this event contributes unresolved variance of the class. The saved fraction of $`F`$ is

```math
 1-\frac{[p(1-p)]^{n-1}}{p^{n-1}+(1-p)^{n-1}} .
```

For other rows multiply the respective conditional observation laws before taking the mean, as in the [checker](../notebook/P5-C005/visits.py). This is an observational consequence of **having both interests in the market**, although the observed visits can all be for the first one. A service trained only on ordinary matching could instead have selected a different specialty. No result here identifies the same numbers for premature stopping, small archives, changing files or hidden per-visit shifts in customer demand.
