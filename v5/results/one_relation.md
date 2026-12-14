# A single comparison that gives the classes their meaning

**Results 282–283 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Two schools and a rare buyer](named_relations.md) · [Fee calculation](relation_fee.md) · [Fixed larger rate](larger_cap.md)

A reader of ordinary matches knows *which workers the schools treat alike*. It wants to predict membership in a named specialty. It can observe just **one** decision under the other buyer's rule before the new name is drawn. Which two people should it ask about? How much does recording the price of the check change what it can learn?

Use [T281](named_relations.md) with three specialties, $`\delta=1/2`$. First take the population limit, then the rare-customer limit, then let the rate tend to zero. Keep the full ordinary response array, including the ability to distinguish the two classes in it. Draw a fresh independent fee for the extra comparison. A policy always acts from the same files and use with fresh randomization, with no indication it is being audited. The later question concerns a fresh uniform name on **either** side.

| Access after reading ordinary matches | Sharp guaranteed saving on named membership, as a fraction of $`F`$ |
|---|---:|
| Nothing further | 0 |
| One uniform decision under the second rule, even with its price | Tends to 0 |
| One selected decision, price hidden | **8.38345%** |
| One selected decision, price recorded | **18.86194%** |
| Full second response array | 50% |

The two middle positive entries are rounded from rational enclosures below and in [the fee proof](relation_fee.md). The gains are **fractions of the information available from an optimally oriented compressed file**. The absolute gains tend to zero because the file rate does. The cost of learning the ordinary array is additional. This is a test of selective access to an existing record.

## T282 · Choose a high member from each school

Let $`r=R\ln 2`$ and use the notation of T281. The high class for the privileged specialty has frequency $`(1/3-q)/(1-2q)=\Theta(r)`$ since binary entropy has nonzero derivative at $`1/3`$. There $`x\to\sqrt{1/6}`$. On the low class $`x=O(r)`$. Thus

```math
 \frac{E[(xx')^2\,1_{\rm high,high}]}{S^2}\longrightarrow1 .
```

All other pairs together account for a vanishing fraction of the possible second saving. Whatever the school does elsewhere, it must earn at least half the potential saving **on high-high pairs**, in the following scale. Choose uniformly within that cell. The class-reading error tends to zero before the cell frequency decreases. The orientation coefficient $`A`$ equals $`1`$ or $`-1/2`$ according as the shared category is or is not $`f`$. Conditional on the files, the actual second-relation probability on these pairs tends to

```math
       1/3+A/6=
          \begin{cases}1/2&A=1,\\1/4&A=-1/2.\end{cases}
```

Measure the pair gain in units of $`(1/6)^2`$, counting $`A^2`$ for a perfectly calibrated choice and subtracting 36 times excess expense over that choice. This comparison uses the variance identity **after averaging** over all names. At a particular pair an action's raw expense also contains a linear term in the forecast shift, which cancels in the whole market. The normalized gain defined here has expectation at least $`1/2`$ up to vanishing errors. Indeed all other cells can contribute at most their ideal squared shifts in the same variance accounting.

For a reader estimating $`A`$ by $`t`$ from this decision, use the membership forecast $`p+\sqrt{2/3}\,t x`$ at the later name. Its normalized gain is $`2At-t^2`$ averaged over the files and decision. Recovering the target coefficient has become a two-type prediction problem. This reduction uses a new random address independent of the observed transaction. No underlying grade or verification result is disclosed.

### A direct guarantee with an unrecorded fee

Treat accepting the recommendation as reversing it. At the two limiting probabilities this can only lower the school's cost. Let $`z`$ be the probability of this combined answer, with checking probability $`1-z`$. Given $`z`$, checking at the lowest fees minimizes expense. By [T182](judgment_review.md) the school's normalized gain is at most

```math
              G(A,z)= A^2-9\left(z-\frac{1-A}{3}\right)^2 .
```

The formula also bounds averages over files or pairs by concavity. In particular the best responses for the two types have $`z=0,1/2`$, respectively.

Use $`t_R=-.31176722608`$ after an answer and $`t_C=.27884255669`$ after a check. Let $`V(A,z)`$ be the corresponding expected gain, the average of $`2At-t^2`$ with these weights. For $`h=.67323364265`$,

```math
     V(A,z)-h(G(A,z)-1/2)>.0838344942
```

for both $`A`$ and every $`z\in[0,1]`$. To verify, minimize each quadratic by clipping $`(1-A)/3-(t_R-t_C)(2A-t_R-t_C)/(18h)`$ to the interval. Since the school meets its floor on average, so does the reader.

**Matching opponent.** Give $`A=1`$ probability $`.39609227661`$ and let the two types answer with probabilities $`.09907945451`$ and $`.45286726672`$. Reverse at the highest fees, check otherwise. This meets the required gain strictly. Conditional means of $`A`$ given the two actions are optimal for the reader, with mean squared conditional mean below $`.0838344943`$. [Exact calculation](../notebook/P5-C005/one_relation.py).

Use the hidden offset construction of T281 to realize the type prior with each fixed pair of protocols meeting the average floor. Outside the high-high cell respond as at the prior. The loss of potential saving there vanishes on this scale. For finite limits with tiny errors one may mix a vanishing extra share of optimal service to meet the floor. All pairs in the selected cell are treated alike and no pair elsewhere reveals the type. The uniform-index construction is independent of the chosen orientation even given the public books. Consequently a more elaborate choice of **one** pair cannot improve the bound. Posterior forecasts at the random new name differ across these protocols only by $`A`$ to the stated accuracy. The same argument applies to [the logged-fee opponent](relation_fee.md). ∎

## T283 · The price of waiting for a random comparison

Restrict to independent uniform visits under the second relation, with the same files. For $`n=o(r^{-2})`$, even seeing all $`n`$ actions, addresses and fees need not give any nonvanishing fraction of $`F`$ in the limit. Yet a sufficiently large multiple of $`r^{-2}`$ suffices for a positive constant fraction. With $`nr^2\to\infty`$ a reader can approach the full 50% guarantee in the table even if the fees were lost.

**Lower bound.** Hide the privileged label with probability $`1/3`$ of $`A=1`$, using the optimal responses everywhere for the second buyer. Then $`E A=0`$ and $`E A^2=1/2`$. Couple the two types at identical random addresses and fees. For any pair, their threshold decisions differ with probability at most twice the distance between the conditional probabilities, at most $`3|xx'|`$. This follows by integrating the interval between their check thresholds when they favor the same answer. When they favor opposite answers use the union of the two answer intervals. The mean is $`3(E|x|)^2=O(r^2)`$. Over $`n`$ visits the two observation laws differ in total variation by at most $`O(nr^2)`$. Thus no bounded estimate of the coefficient can gain a fixed fraction when $`nr^2\to0`$. Here posterior coefficient estimates are bounded, and the empirical squared membership shifts average to $`F`$ in each ideal file in the population limit. This justifies the normalization even when $`F`$ is small.

**Upper bound.** For each visit let $`Y`$ code acceptance by one, reversal by zero and checking by one half. Estimate the projection coefficient of T281 by the sample mean of $`(Y-p)xx'/S^2`$. Its conditional variance is at most $`1/(nS^2)`$ in the population limit, since the empirical mean of $`(xx')^2`$ is $`S^2`$. The extra squared loss from estimation is just this variance on the coefficient scale. Since $`S=\Theta(r)`$, the claim follows. ∎

This analysis distinguishes **choosing the people**, **recording the offered fee**, and **increasing traffic**. The first exploits the location of evidence generated by the old judgments. The second makes actions more informative about the facts behind them. The last can substitute for both at a cost that grows rapidly as the budget for the underlying records falls.
