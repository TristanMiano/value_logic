# How many judgments must be linked to one worker?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C7. [Economic question](task_market.md) · [Lower bound](panel_bound.md) · [Checks and comparisons](panel_tests.md)

Suppose a training archive can collect the same number of reviews in either of two ways. It can evaluate many performances by the same person or bring in a fresh person for every comparison. The second arrangement represents more people. The first gives the office something that even very skillful selection of independent comparisons cannot always supply as cheaply.

**For a large enough catalogue, learning to within purchase regret $`\epsilon`$ can cost order $`1/\epsilon^2`$ reviews per task with completely separate comparisons. It costs order $`1/\epsilon`$ if order $`1/\epsilon`$ reviews per worker can be linked. There is a sharp transition between these extremes.** The long histories can suffice even if an evaluator will only release how much a review improved an inherited decision. The bound for short histories holds even for a learner that sees the actual grades.

## The experiment

Use the [replacement market](task_market.md). The object to be transferred to future users is $`K_{ij}=E(\theta_i\theta_j)`$, the score of relying on an old performance on task $`i`$ to anticipate a new performance on $`j`$. The office gets at most $`nt`$ training comparisons for $`n\ge2`$ tasks, with $`t\ge1`$ integral. It can arrange at most $`b`$ comparisons for any one worker, $`1\le b\le n`$. It can hire independent new workers and choose labels, including exact repeats. It can evaluate several old judgments against **one common test performance** of the same worker. Fresh performances by that worker are independent given the skill vector. There is no persistence across workers.

An evaluation records which two task labels were involved, which comparisons belong together, the orientation $`\sigma`$ and the realized gross gain

```math
L=(D-\sigma H)Y\in\{-2,0,2\}.
```

Here $`H`$ is a prior grade, $`Y`$ the withheld test grade and $`D`$ the reviewer's recommendation before adapting to the orientation. The archive can request independent random roles after the recommendations are frozen. These are active tests with the review carried out, including on cases where a knowing buyer would typically decline. Only future buying is scored for regret. Tests, grades and workers are resources counted separately. In particular this calculation does not assume that a naturally occurring log of paid consultations has representative coverage.

## The rate

**Theorem 28.** Up to absolute constants the smallest worst-case mean squared error $`E\|\widehat K-K\|_n^2`$ over all such collection and estimation procedures is

```math
R(n,t,b)=\max\left\{\frac1t,
\min\left(\frac1{\sqrt{bt}},\frac{n}{bt}\right)\right\}.
```

The result is uniform over the skill laws and desk qualities of Theorem 27. The upper bound uses at most $`nt`$ comparisons and $`2nt`$ raw performances, with a polynomial-time estimator of $`K`$. The lower bound holds even with the following changes together.

- The learner can choose jobs adaptively, return to workers, and use the entire history.
- It can observe up to $`2nt`$ raw performances and up to $`2b`$ per worker, arranged as it pleases. The desk in the hard family has known constant quality and its additional output can be simulated from these grades.
- It can use arbitrary memory and computation.

With known reviewer quality, the same order is necessary and sufficient for **expected purchase regret**. This also holds with unknown quality $`Q`$ of any fixed bounded rank, with constants that may depend on that bound. The general rank comparison is statistical. A direct efficient subcase and the cost of removing this restriction are given below. In the known-quality case even a single role can suffice. The rank-two class already includes the full confounding example of Theorem 27.

**Reading the dependence.** If $`t\le b`$, the rate is $`1/t`$. If $`b\le t`$ and $`bt\le n^2`$, it is $`1/\sqrt{bt}`$. With still more tests it is $`n/(bt)`$. Equivalently the necessary and sufficient reviews per task at small error are of order

```math
\max\left\{\epsilon^{-1},
\min\left(\frac{1}{b\epsilon^2},\frac{n}{b\epsilon}\right)\right\}.
```

In the middle regime quadrupling the permitted comparisons per person can substitute for quadrupling the budget. There is no further improvement in the worst-case order from extending a panel once $`b`$ reaches $`t`$. These are scales, with no assertion about the constants at a particular budget.

## How the measurement works

On a single encounter $`Z=-\sigma L`$ has conditional expectation $`HY`$ on averaging the random orientation. Thus $`E Z=K_{ij}`$ without seeing a raw performance. The companion average $`E L=Q_{ij}`$ also follows by cancellation.

For one worker compare several distinct prior performances $`H_a`$ with the **same** test grade $`Y`$, with independent orientations. Labels can repeat but the prior draws must be distinct. Conditional on all grades and frozen recommendations,

```math
E[Z_a Z_c\mid H,D,Y]=H_a H_c Y^2=H_a H_c,\qquad a\ne c.
```

The expectation over the worker and grades is the transfer entry between the two old labels. The arbitrary quality of the new judgments cancels. Even one released bit per review suffices if the recorder draws a sign of conditional mean $`Z/2`$ independently and the learner rescales the sign by two. If outcomes and actions were available directly, one could simply take grade products. The mathematical gain comes from reusing the same person across comparisons. The extra result for judging judges is that the record of improvements itself can retain the gain.

## A rectangular design and estimator

The key is to estimate a **short list of complete columns** accurately. Taking a square root then gives predictions for every pair of jobs. The construction needs no low rank assumption on $`K`$.

For $`b\ge2`$ put $`c=\lfloor b/2\rfloor`$. Use

```math
l=\min\{n,\max(c,\lceil\sqrt{ct}\rceil)\}.
```

When $`l=n`$ use every task as a reference column. Otherwise sample $`l`$ labels independently and uniformly with replacement. Split the list of all row labels and the list of reference labels into chunks of at most $`c`$. For each row chunk and reference chunk use one fresh worker. Take one independent old performance for each listed position in each chunk. Compare them all with a single independently drawn test performance of this worker, using the independent roles just described. The target label of that test can be arbitrary. Form the rectangle of all row-by-reference products of the $`Z`$ values. Each estimates the corresponding transfer score. Even equal labels use two distinct old performances.

The entire rectangular survey uses at most $`2c\lceil n/c\rceil\lceil l/c\rceil\le8nl/c`$ comparisons. Repeat independently $`m=\lfloor ct/(8l)\rfloor`$ times with the same reference list. For $`b=1`$ take $`c=1`$ and use the same $`l,m`$ with the single-encounter estimate of each entry, using the reference as its test label. If $`m=0`$ use the zero estimate. In that case $`t`$ is bounded by an absolute constant, since $`l\le c+\sqrt{ct}+1`$. Otherwise $`1/m=O(l/(ct))`$.

Write $`A=K_{:,J}/\sqrt{nl}`$ for the scaled true rectangle. Let $`B`$ be the averaged estimated rectangle with that scaling. Entries can be dependent within a rectangle. Independence between surveys and the bound of four on products suffice for

```math
E\|B-A\|_F^2\le16/m .
```

Output $`\widehat K=n(BB^\top)^{1/2}`$, using the positive semidefinite square root. A thin singular value decomposition gives a factor representation in $`O(nl^2)`$ real arithmetic after $`O(mnl)`$ operations accumulating products. Storage can be $`O(nl)`$ and a single reconstructed entry costs $`O(l)`$. The review count and the arithmetic count need not scale alike.

### Why sampling columns and taking a root works

Two elementary bounds suffice. For any equal-size rectangles $`A,B`$,

```math
\left\|(AA^\top)^{1/2}-(BB^\top)^{1/2}\right\|_F^2
\le 2\|A-B\|_F^2 .
```

Indeed the absolute value of a real symmetric matrix is 1-Lipschitz in Frobenius norm. Expand the squared difference in the two eigenbases, a sum of squared scalar differences weighted by squared overlaps, and use the scalar inequality. Apply this to the symmetric off-diagonal embeddings of the rectangles and keep just the first diagonal block of their absolute values.

Next write $`K=XX^\top`$ with rows $`x_i`$ of norm at most one, $`V=X/\sqrt n`$, $`S=V^\top V`$ and $`S_J=l^{-1}\sum_{j\in J}x_j x_j^\top`$, with the row vectors treated as columns in outer products. Then $`AA^\top=VS_JV^\top`$ and $`(K/n)^2=VSV^\top`$. Apply the first inequality to the factors $`VS_J^{1/2}`$ and $`VS^{1/2}`$. With $`D=S_J^{1/2}-S^{1/2}`$,

```math
\|(AA^\top)^{1/2}-K/n\|_F^2
\le 2\|S^{1/2}D\|_F^2\le 2\|S_J-S\|_F^2 .
```

For the last step expand $`S_J-S=S^{1/2}D+DS_J^{1/2}`$. The cross inner product is nonnegative since it is the squared Frobenius norm of $`S^{1/4}D S_J^{1/4}`$. The final expected error on the right is at most $`2/l`$ by independent sampling of bounded outer products, and zero if all columns are used. Combining the bounds gives error at most

```math
64/m+4\,1_{\{l<n\}}/l .
```

Substitution gives the rate in all regimes. [The lower bound](panel_bound.md) explains why even an adaptive direct learner cannot improve its order.

## Learning the reviewer's quality too

By Theorem 27, learning $`K`$ at this rate is necessary for a successful joint buyer. A sufficient condition is to learn $`Q`$ just as well. If quality varies only with the test label, reserve half the budget for independent single comparisons, stratified by that label. Averaging $`L`$ estimates each quality with mean squared error $`O(1/t)`$. Constant losses cover tiny budgets throughout. More generally a fixed finite set of labeled task families can index distinct test qualities.

For unknown rank at most $`r`$ bounded in advance, independent uniform pairs and their gains also suffice at squared error $`O(\min(1,r/t))`$. Here is a statistical argument with no computational claim. Use $`N`$ observations of order $`nt`$. Let $`\delta^2=C rn/N`$ for a sufficiently large constant, using a trivial estimate if this exceeds one. Choose a maximal $`\delta`$-separated subset of the allowed quality matrices in $`\|\cdot\|_n`$. Minimize observed squared loss on this net.

A ball of radius $`a\ge\delta`$ about the truth contains at most $`(C'a/\delta)^{C' nr}`$ net points. To check this, subtract the center. Differences have rank at most $`2r`$ and Frobenius norm at most $`na`$. Factor them as a matrix of Frobenius norm at most $`na`$ times a matrix of operator norm at most one, by singular value decomposition. Cover the two balls at relative radius $`\delta/(8a)`$ by the usual disjoint small-ball volume comparison in their own norms. Product approximation error in Frobenius norm is then less than $`n\delta/2`$. One such product can cover at most one separated point.

Compare a candidate at distance $`a\ge2\delta`$ with a net point within $`\delta`$ of truth. Its single-observation excess squared loss has mean at least $`3a^2/4`$, absolute value bounded by a constant, and variance $`O(a^2)`$ by factoring the difference of squares and using the bounded gains. Bernstein bounds its probability of winning by $`\exp(-cNa^2)`$. Sum over the net in shells $`2^j\delta\le a<2^{j+1}\delta`$. The negative exponent grows as $`4^j rn`$ and the log counts as $`O((1+j)rn)`$. Taking $`C`$ large and summing squared distances times these probabilities gives the claimed accuracy. Splitting the original budget by constant factors preserves the rate.

**If quality can vary arbitrarily**, recovering the transfer pattern still costs the stated amount. Pricing can be harder. For example let skills vanish and assign independent unknown qualities near one half to each ordered pair. On each review the only quality-dependent observation even with raw grades is a noisy signal copying the test grade with that cell's accuracy. This is $`n^2`$ unrelated bounded Bernoulli mean problems. A constant width smooth product prior gives total Fisher information of order at most $`nt`$ plus $`O(n^2)`$ from the prior, so the same integration-by-parts bound as in [the proof](panel_bound.md) gives normalized squared error at least order $`\min(1,n/t)`$. Uniform replication or a trivial estimate matches it. The expense of learning which reviewer is good at which job can therefore conceal the benefit of learning what the jobs themselves have in common.
