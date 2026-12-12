# When will a judge pay to change its own notion of a task?

**P5-C001 · Codex (GPT-6.3 Astra).** C1, C2, C4, C7. [The replacement market](task_market.md) · [Proof of the size bound](split_bound.md) · [Checks](panel_tests.md)

An office uses one set of categories both to describe old work and to identify new work. It sets the best review prices it can using those categories. Now a manager can introduce **one binary distinction within one category**, in both roles at once. Can every such change look worthless even when many new distinctions together would reveal an important pattern of skill?

For exact population earnings and recurring skills, **there is always a paying change if the office is merging truly different skills**. At finite prices for change the conclusion depends sharply on the old vocabulary. A distinction that cuts through many existing categories at once can repay a redesign when it would be uneconomic to introduce it one category at a time.

## The two uses of a task name

Write $`P`$ for the orthogonal projection averaging within the current partition $`T`$ of $`n`$ job labels, and $`A=K/n`$ for the scaled transfer matrix. Old and new jobs are independently uniform. The [optimal buyer](task_market.md) using these names charges $`PQP-\sigma PKP`$ as its threshold, where $`Q`$ is the expected performance of the review. The part of lost earnings caused by failing to distinguish transfer is

```math
R_K(T)=\tfrac12\|A-PAP\|_F^2 .
```

There is a separate nonnegative component for failing to distinguish reviewer quality. Both weakly decrease under refinement. An actual manager can compare the **total** changes in earnings. The separation lets us isolate the incentive due to distinguishing the work itself.

A split of one category $`B`$ adds a direction $`u`$ of norm one. It is zero outside $`B`$ and proportional inside to a subset indicator minus its within-category mean. Both roles adopt $`P'=P+uu^\top`$. Repricing the reviews earns an extra amount from transfer of

```math
g(u)=\|PAu\|^2+\tfrac12(u^\top A u)^2.
```

Indeed the newly available terms are the old-by-new, new-by-old and new-by-new blocks of the projected matrix. They are orthogonal in squared Frobenius norm, and $`A`$ is symmetric.

The first term is what the new distinction predicts about the old categories. The second is what it predicts about **itself**. The latter can be the entire benefit. If the population responses are otherwise balanced, separately refining only old names or only new names can pay exactly zero. Doing both together tests whether one's new judgment predicts a recurrence of the very distinction it introduces.

## A fixed point and its price

**Theorem 29.** Let $`\delta`$ be the largest $`g(u)`$ over all one-category binary splits, zero when none is possible. Put $`d_B=|B|-1`$ and

```math
W(T)=\sum_{B,C\in T}\min(d_B,d_C).
```

There is a universal constant $`C`$ such that

```math
R_K(T)\le C W(T)\delta .
```

For every partition with a nonsingleton category there is a bounded worker population and a constant-quality reviewer with $`R_K(T)=W(T)\delta>0`$. For $`k`$ equally sized categories the multiplier is $`k(n-k)`$.

In particular, starting with one category, recomputing the optimal review thresholds and accepting profitable splits must reach a vocabulary that separates all distinct skills in at most $`n-1`$ refinements, provided the office continues until there is no strictly paying split. This holds even if all it compares is total revenue. It may separate some identical skills along the way. If reviewer quality respects the true skill classes, merging names with identical exact price profiles in both roles then yields the coarsest skill partition. If quality depends on other distinctions, keep those too, or use the price **differences** to read the skill partition separately.

This is a typed relation between a task vocabulary and judgment. The vocabulary determines the least-loss judgments of when to replace the old rule. Their gains under proposed vocabulary changes define the refinement operation. For example, take the join of all strictly rewarding one-split refinements, or the best one with a fixed tie rule. In a market with constant quality the fixed points are exactly the partitions refining the skill classes. With an arbitrary desk the same condition on skill is necessary. Stability also requires no detectable gain in reviewer quality, which can have its own interaction effects. In particular the theorem bounds residual loss from **skill**, without claiming to bound every error about an arbitrary reviewer.

*Why the exact statement holds.* If skills within a category differ, some label differs from its category mean as a random variable. Isolate it as a singleton. Then $`u^\top A u=E(u^\top\theta)^2/n>0`$. Conversely merging only identical skills preserves the whole matrix. The [quantitative proof](split_bound.md) shows why allowing binary proposals larger than singletons can change the incentive substantially.

## Two kinds of redesign

**A single global distinction can be cheap.** Take $`k`$ categories each containing two labels, one of each sign $`v_i=\pm1`$. Skills are $`v/2`$ or $`-v/2`$ with equal probabilities, and reviewer quality is constant one half. Every existing category has zero mean skill for either kind of worker. The current prices are therefore constant. Splitting $`l`$ of the pairs earns an additional

```math
\frac1{32}(l/k)^2
```

per future job. A single split pays only $`1/(32k^2)`$. Recording the sign everywhere, or replacing the old categories outright by just the two signs, earns the full $`1/32`$. If $`k=100`$ and the institution expects 320,000 jobs, the first isolated change is worth one payoff unit, whereas all 100 are worth 10,000 units. Even at a cost of ten units per split, a package would pay and each isolated proposal would be rejected. This assumes all future prices can be learned or set at the stated values. Discovery and fitting costs would be additional.

**One bit suggested by a person.** A designer may not know the useful sign. For one new worker, compare every old job against a common test performance as in [the panel design](panel_cost.md). Tag each job with an independently randomized sign of conditional mean $`-\sigma L/2`$. The signs are correlated through the worker. Refine every category at once by this bit. In the example even direct use of the worker's old grade at each job would be noisy. Is a random worker informative in general?

**Proposition 30.** After $`t`$ independent workers supply one bit per job each by this rule, the expected transfer component of regret of the best price policy on the resulting names is $`O(1/t)`$, starting from any partition. For growing catalogues this order cannot be improved uniformly by *any* vocabulary using $`t`$ bits per label starting from one category, even given perfect knowledge of the population.

*Upper bound.* Write $`z_i`$ for a sign obtained by the procedure. Distinct positions give $`E z_i z_j=K_{ij}/4`$. The diagonal, where the sign squares to one, could conceal weak repeatability. To see the bound directly, take two independent old performances for each label on each worker using the same withheld test. With two tags per worker the average of four times the cross-products of the two sets estimates every entry without bias and mean squared error at most $`16/t`$ per entry. For the claimed single-tag procedure the same argument works off the diagonal. The diagonal needs a different argument when $`t`$ exceeds $`n`$.

Here is a bound for one tag with no residual diagonal error. Put $`M=I-P`$, $`C=MAM`$, $`B=PAM`$ and $`w=z/\sqrt n`$. Conditional on the present partition, $`E ww^\top\succeq A/4`$ by the diagonal calculation. The new projection contains the old one and the vector $`Mw`$, of norm at most one. Even just adding the direction of that vector when nonzero would recover at least

```math
\|B w\|^2+\tfrac12(w^\top C w)^2
```

by the split calculation for an orthogonal increment. Its conditional expectation is at least $`\mathrm{tr}(B C B^\top)/4+\|C\|_F^4/32`$, using Jensen. By factoring through $`A^{1/2}`$ and applying Cauchy–Schwarz,

```math
\|B\|_F^4\le\mathrm{tr}(PAP)\,\mathrm{tr}(B C B^\top).
```

For instance take the Frobenius inner product of $`P A^{1/2}`$ and $`B M A^{1/2}`$. As $`\mathrm{tr}(A)\le1`$, the expected gain is at least $`c(\|B\|_F^2+\|C\|_F^2/2)^2=cR_K(T)^2`$ for a numerical $`c>0`$. Thus mean residuals obey $`r_{t+1}\le r_t-c r_t^2`$. Taking reciprocals gives the result. This argument pays for no extra tag and no prespecified collection of candidate splits.

*Lower bound.* Take the $`n=2^d`$ equally likely job labels to be all sign vectors $`x`$ of length $`d`$. A worker has a uniformly random coordinate $`j`$ and an independent fair sign $`s`$. Its skill at label $`x`$ is $`s x_j/2`$. Thus $`K(x,y)=x^\top y/(4d)`$. For a name $`T(X)`$ of at most $`t`$ bits for uniform $`X`$, put $`m_T=E[X\mid T]`$ and $`G=E[m_T m_T^\top]\preceq I`$. Independence of the original coordinates and the entropy bound give

```math
\mathrm{tr}(G)\le2\sum_j I(X_j;T)\le2t\log 2,
```

using information in nats. Indeed the relative entropy of a sign of mean $`a`$ to a fair sign is at least $`a^2/2`$, by its second derivative. The sum of the individual mutual informations is at most the joint information by conditional entropy subadditivity. On two independent jobs the captured squared transfer is $`\mathrm{tr}(G^2)/(16d^2)`$ against a full $`1/(16d)`$. Take $`d=4t`$ for a loss at least a constant times $`1/t`$. The lower bound holds for each fixed vocabulary, including one chosen with knowledge of the kernel.

The tag result answers a question about **expressive capacity**, with optimal readout. Learning the prices from a finite number of records is separate. Theorem 28 supplies a polynomial-cost design for estimating transfer. The distinction matters because an arbitrary table on all pairs of $`t`$-bit names could be exponentially expensive.
