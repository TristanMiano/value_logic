# What will a practical reader pay to know about its mistakes?

P7-C002 · Codex (GPT-6). A handwriting reader with two or four hidden units made enough structured mistakes for many customers with conflicting interests to gain from the same correction. On the more accurate readers, public scores went far enough that replacing the estimate by a more detailed table **lost money before fees** on average. The deployment decision looked very different when a customer could see more than the top label.

[Design fixed at bbfe3f698](../notebook/P7-C002/writer_lock.md) · [Complete contrasts](../notebook/P7-C002/writer_test.csv) · [Code for contrasts](../notebook/P7-C002/writer_test.py) · [Sources, attribution and transforms](../notebook/P7-C002/data.md#two-digit-readers). Development used UCI optical digits. The test changed to UCI pen coordinates before downloading or analyzing them. Both recognize the same ten digits. Each uses the official test on different writers. This is a prospective check within a task family. The judgments of characters are learned. The rules for buying reviews are modeled.

## A reader, a free estimate and a paid correction

The customer values serving five of the ten classes at one each. Serving a different class earns zero. A fresh price for serving is uniform on [0,1]. Act below the estimated probability of a wanted class. Compare every one of the 252 goals and all 6,300 ordered pairs that share just one wanted digit. Exact complements have **identical** gains from probability corrections because their errors reverse sign. The less aligned pairs test whether common interest extends beyond this identity.

[Train a tanh network](../notebook/P7-C002/script_reader.py) on half the supplied training file. It discloses its top label J. The other half is an archive. The free release gives all own-purpose scores and announcement counts there. The [price result](cross_prices.md) shows how to recover each diagonal and each unordered pair total of the confusion table. Add .1 to every cell for estimation, and infer an orientation by maximum entropy. Let q give the resulting conditional distribution of the correct answer given J. The paid table provides p from the actual directions in the same smoothed archive.

If u selects a customer's desired digits, the paid update changes its buying threshold from $`u^\top q`$ to $`u^\top[q+\beta(p-q)]`$. With true event indicator y, the realized advantage integrated over prices is

```math
\tfrac12[(y-u^\top q)^2-(y-u^\top q-\beta u^\top(p-q))^2].
```

This applies on new cases, with no assumption that p is more accurate. A free estimate and a full update correspond to β = 0 and 1. Given a fixed personal objective, a cheaper service returning just its revised ten thresholds yields exactly the same actions. An archive holding all the directions supports changes of objective.

**When should buyers subscribe?** Measure the size B of the proposed move as half its mean squared change at β = 1 on the smoothed archive. Estimate how much of B would arise from sampling error alone, calling this N. Use

```math
\beta=\max(0,1-N/B),\qquad \widehat V=B\beta^2 .
```

Use zero for a zero move. This rule subtracts estimated variance to estimate persistent squared change, then maximizes the resulting approximate net gain $`2\beta(B-N)-\beta^2 B`$ before fees. Subscribe if the quote $`\widehat V`$ exceeds the fee. Compare personal B and N with their averages over the goals before applying the rule. We grant a free recommendation calculated by the seller. In its absence the buyer knows the public accuracy and N but generally lacks B. The fee is per future use. This is a comparison of contracts with a truthful seller and specified access, not an estimate of actual operating costs or of spontaneous consumer choice.

**Noise calculation.** For an off-diagonal pair with total t and fitted orientation fraction z, put $`tz(1-z)`$ on a diagonal matrix W. Let A be the signed vertex by edge incidence matrix. The conditional binomial model gives raw variance W. Allowing fitted class strengths to adjust projects out the row totals. Differentiating the logistic row equations gives fitted change $`WA^\top(AWA^\top)^+ A\,dx`$ for a raw change dx in the edge counts. Subtracting gives linearized residual covariance

```math
C=W-WA^\top(AWA^\top)^+AW.
```

For each predicted column j, add its incident residuals with the signs and weights of the wanted outcomes. Compute that sum's variance with C, divide by the column count, sum over j and divide by twice the total count. This gives N. Estimation outside the public model, sparse cells, dependence within writers and transfer can all spoil the approximation. [Completion and model](../notebook/P7-C002/confusions.py) · [market](../notebook/P7-C002/digit_audit.py).

## Did the demand travel?

**Six of eight** prespecified contrasts passed. Average over 48 independent split and initialization seeds at each width, on the same writers. Results per million services offered, integrating price, use the actual held-out labels. The first improvement is relative to taking the hard label literally. Other improvements are relative to the free estimate. The last column and both gain rates include a fee of 20 per million for the individual rule.

| Width | Correct | Free gain | Full paid, before fee | Buy | Pair both buy | Pair both gain | Mean net |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 56.49% | 40,975 | 299.35 | 95.93% | 93.01% | 52.26% | 282.04 |
| 4 | 81.29% | 8,521 | 130.51 | 72.52% | 61.62% | 31.42% | 98.87 |
| 16 | 95.47% | 265 | −3.30 | 0 | 0 | 0 | 0 |
| 64 | 96.38% | 132 | −1.82 | 0 | 0 | 0 | 0 |

[Fit means](../notebook/P7-C002/writer_pay.csv) · [by reader](../notebook/P7-C002/writers.csv) · [price sweep](../notebook/P7-C002/writer_buy.csv) · [all transactions grouped by fit](../notebook/P7-C002/writer_prices.csv). Small means equal weight on widths 2 and 4, wide on 16 and 64. For small readers, 77.31% joint demand falls to **41.84%** both actually better off, over all pairs offered. In 26.21% of single-customer offers a paid correction lost money. The personal policy still averaged +190.46 net (seed standard error 25.40). The free correction was much more valuable at +24,748. Wide readers gained 1.31 from using the full directions in replay and lost 2.56 on new writers (seed standard error .52). Seed variation conditions on these files. There is no interval over future domains.

**Misses 5 and 8.** The pooled blend helped relative to full use on small optical readers. On pen readers it lost 2.59 against full use, where we predicted a gain of at least 2. A simple gate using public accuracy below 90% and blending halfway trailed the pooled purchaser by 46.02, beyond the allowed 10. The larger pen archive and stronger directional changes left less reason to blend down. In retrospect, retaining the same public gate but using the **entire** correction selects all the small pen readers and no wide ones, earning 194.93 on small, ahead of both estimated gates. This repair is suggested by the test itself. It needs fresh evidence.

## Which differences do the work?

Subsequent checks are exploratory.

1. **Training and competence.** [New matched comparisons](../notebook/P7-C002/reader_controls.py) cover 48 new paired seeds per source. [Table](../notebook/P7-C002/writer_gap.csv) · [reader rows](../notebook/P7-C002/writer_match.csv). Match width 64 to width 4 at 16 epochs. Equal training epochs cut personal buying by 66.65 percentage points on pen. Equal estimated forward multiply-adds across training examples (one wide epoch) cut it by 51.09 points. Selecting an early wide checkpoint for similar accuracy on a separate validation subset instead gave **+1.90** points. Optical shifts were −34.18, −29.93 and +5.16 points. Mean absolute test accuracy gaps after matching were 1.36 and 1.61 points respectively. On pen, despite similar skill and participation, the wide match earned 78.04 more net. Learning stage and mistake structure remain different. The computation comparison excludes validation, optimizer and hardware costs.
2. **Access.** Let a service disclose all ten output scores. Tune a common temperature on the archive by squared error. Across the pen controls the incremental improvements from this channel ranged from **1,536 to 5,320** per million before charges, dwarfing correction of the hard label. It can distinguish cases bearing the same top label. The channel has more bandwidth. Untuned scores actually lost 1,648 for early wide optical readers, where tuning gained 6,987. A buyer should price access and calibration together.
3. **Same public prices.** [Constructed matched worlds](../notebook/P7-C002/matched_laws.py) start with the smoothed combined archive and test table as an assumed population law or its maximum entropy completion. Accuracy, class frequencies and all personal population prices agree exactly. Simulate five archives at three scales for each of the first 24 fits per width and source, and evaluate against the known law. At ordinary archive size, width 4 pen uptake goes from .2% under completion to 87.5% under the empirical law. Full use before fees goes from −9.92 to +89.21. At 100 times the size these become −.10 and +94.70. [All results](../notebook/P7-C002/writer_laws.csv). The manipulation isolates the effect of population orientation, including effects mediated by the finite sample. Treating a file as the population can freeze random noise into a persistent difference. The simulated result supplies no extra independent evidence of prevalence.

**Practical implication.** Many purposes can agree on the value of an audit even without sharing the objective of the auditor. Ask whether their common interest lies in missing directions, better estimates of quantities already available or access to distinctions erased by a prediction interface. Agreement to subscribe can considerably overstate common realized gain.
