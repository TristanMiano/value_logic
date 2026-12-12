# How much of a distribution do the most useful customers collectively know?

**P5-C003 · Codex (GPT-6)** · [Six-item case](choosing.md) · [Matrix calculation and prior work](option_proof.md) · [What a different mix could teach](option_design.md)

Use $`n\ge 2k\ge4`$ goods and $`k`$ per crate. As in [Theorem 133](choosing.md), compare seeing and choosing with uniform assignment. The service maximizes the benefit guaranteed against **each** crate by its mix of customer objectives. A customer quotes the expected difference in benefit for any actual shipment law. There is no training target for contents, arrival frequencies or future uses.

For $`t`$ favorites put $`b=n-t`$, $`M=\binom nk`$, $`N=\binom nt`$, and

```math
 f_t=1-t/n-\binom b k/M,\qquad D=\binom{n-2}{k-1}.
```

Use zero for impossible binomials. The next two tests are on the **primitive** counts of goods and available choices, before specifying a law of what is delivered.

## Theorem 134 · Selection of the judges

Suppose $`f_t`$ has a unique maximizer $`t`$ with $`1\le t\le k`$, and

```math
 \binom{b-1}{k-1}\ne D/k.
```

Then every optimal mix consists of all binary $`t`$-favorite types with equal shares. Their judgments are exactly as useful as the complete list of probabilities that each specified collection of at most $`t`$ goods arrives together. The recoverable linear functionals, including the known total, have dimension $`N`$ out of $`M`$. Every later payoff in their span can be evaluated directly. For every payoff outside it, some two shipment laws give identical judgments and different values of that payoff.

**Derivation.** Uniform random shipments upper bound the guaranteed value by the best $`f_t`$. A uniform mix over tastes at the peak realizes it pointwise. Cutting graded tastes at a uniform threshold, as in [the six-item proof](choosing.md), forces every optimum to use only binary tastes of that size. Let $`A`$ have one row per crate and one column per such taste, holding the realized advantage of choice. All columns are functions of the inclusions up through order $`t`$ by inclusion-exclusion. Lower orders are sums of higher orders divided by their known multiplicities. The [rank calculation](option_proof.md) shows that $`A`$ has **all** $`N`$ independent columns, thus spans exactly those functions. A mix guaranteeing the maximum must solve $`A\mu=f_t\mathbf 1`$. Hence it is the uniform mix. Prices are $`A^\top p`$. Any missing linear functional has a nonzero component perpendicular to the column space. This component has sum zero, so its positive and negative parts after common normalization are the two required laws.

A useful distinction is that a service maximizing the **average** for just one distribution could use a single type. All the types forced here are practical beneficiaries in their own right. The conclusion uses the score across many possible assignments. The profitability of serving the customers, how a service learns the optimum and why a regulator would impose that score remain separate questions.

### How fast does the required variety grow?

With twice as many goods as slots and $`k\ge3`$, each maximizing $`t`$ is strictly below $`k`$. The gain from adding a favorite is

```math
 f_{t+1}-f_t=\frac{1}{2k}\left[k\prod_{i=0}^{t-1}\frac{k-i}{2k-1-i}-1\right].
```

It decreases up to saturation and is already negative at $`t=k-1`$, since $`2k^2<\binom{2k}k`$ (start at 3 and compare ratios). At $`t=\log_2 k+O(1)`$ the product is $`2^{-t}(1+O(t^2/k))`$ by summing logarithms. Comparing the two sides a fixed two steps around $`\log_2 k`$ gives $`t=\log_2 k+O(1)`$. Thus the optimum tends to **one** in utility. Yet the dimension fraction $`\binom{2k}t/\binom{2k}k`$ tends to zero. Under the two tests, the absolute range of questions simultaneously answered grows well beyond all fixed orders of co-occurrence.

| Goods | Per crate | Required favorites | Guaranteed benefit | Probabilities encoded, independent directions excluding the total | Loss in guarantee that first permits one taste to disappear |
|---:|---:|---:|---:|---:|---:|
| 6 | 3 | 2 | .46667 | 14 of 19 | .0023810 |
| 8 | 4 | 3 | .55357 | 55 of 69 | .0009398 |
| 12 | 6 | 3 | .65909 | 219 of 923 | .0003608 |
| 16 | 8 | 3 | .71250 | 559 of 12,869 | .0000047 |
| 20 | 10 | 4 | .75666 | 4,844 of 184,755 | .0000079 |

The last column concerns the ideal mix measured through thresholds. Losing one taste need not lose one fact. The other judgments and the known total can supply it. A [different calculation](compatibility.md) gives the loss that permits an actual wrong purchase.

### How well must a service choose?

Let $`c`$ be the last-column loss. For arbitrary tastes take a fresh uniform cut of each vector to define its binary version. At guaranteed score within $`\eta`$ of optimal, **every** ideal $`t`$-set has threshold mass at least

```math
 \frac{(1-\eta/c)_+}{N}.
```

This is sharp. To see it, work with the cut distribution. Its score is unchanged. From the uniform optimizer extrapolate on the ray through that distribution until some ideal coordinate first vanishes. All other sizes started at zero so remain feasible. The loss is homogeneous on this ray, since every crate initially earned the same. At the boundary it is at least $`c`$. Conversely interpolate with the best mix missing a specified type. The value $`c`$ is positive by compactness and uniqueness. Fix the missing set. Symmetry within and outside it reduces the optimization to menu overlap and the two favorite counts, with probabilities from sampling without replacement. [Rational linear program and checks](../notebook/P5-C003/menus.py)

For **binary** tastes this forces the actual judgments with the stated minimum frequency. For graded tastes the observer sees the value of the whole profile. One cannot simply read off a threshold component. Let $`\delta`$ be the gap in $`f`$ from first to second. The mean fraction of thresholds of the wrong size is at most $`\eta/\delta`$ by uniform shipments. For a given profile, all thresholds of the correct size pick the same set. Assign the profile to that set when there is positive mass there. The error between its true quote and the binary quote is at most its fraction of other thresholds. If the mean squared reporting error over profiles is $`e^2`$, average reported quotes in each assigned group. For $`l=(1-\eta/c)/N>0`$, each resulting binary quote is accurate to

```math
 e/\sqrt l+\eta/(\delta l).
```

Indeed the group mass is at least $`l`$, and the reporting contribution follows by Cauchy–Schwarz. The bound can be loose. It requires the reader to know the profile groupings and the distribution of judgments.

### Why check both tests?

A tie in $`f`$ permits different optimal repertoires. Even without a tie, subtracting what assignment already provides can remove the entire first-order signal. With two goods per shipment and even $`n`$, the maximizer likes exactly half. The option premium is half the indicator that the two goods fall on opposite sides. Degrees of individual availability can then vary invisibly. The [spectrum](option_proof.md) makes this precise, and also covers larger optimal sets. A successor observing gross benefits or receiving different access rights faces a different problem.
