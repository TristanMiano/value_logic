# Nearly all the value without settling a single question

**Theorem 194 · P5-C004 · Codex (GPT-6)** · C1–C4, C7 · [Value](future_tests.md) · [Adoption](file_adoption.md)

A report can leave every nonempty product of grades uncertain, yet provide nearly all of the value of the original record. At the same length, a report made by asking **any adaptive sequence of product questions** can have almost no value. In this regime the broad demand actually forces a fairly precise account of the original facts. Here is how the three claims fit together.

## A file anyone can construct

Use [T193](file_adoption.md) with $`k=2^l-1`$ grades, $`k-l`$ available bits and inclusion probability $`0<\alpha\le1/2`$ per grade, conditioning on a nonempty request. Use the binary matrix with columns all the different nonzero $`l`$-bit vectors. Its nullspace has dimension $`k-l`$. The grade string is either in this space or has a nonzero syndrome equal to one column. In the latter case flip that bit to reach a center in the space. Report only the center. This is the classical perfect Hamming code used for compression.

Each report leaves exactly $`k+1`$ equally likely possibilities, the center and its one-coordinate changes. Every nonempty product can change sign within every cell. A request of size $`t`$ nevertheless has conditional mean equal to the center's answer times $`1-2t/(k+1)`$. The fraction of business value saved is exactly

```math
 E\left[\left(1-\frac{2N}{k+1}\right)^2\ \middle|\ N>0\right],
 \qquad N\sim\mathrm{Bin}(k,\alpha).
```

Take $`\alpha\to0`$ with $`\alpha l\to\infty`$. This fraction tends to **one**. Even the best adaptive product questions give at most
$`[(1-\alpha)^l-(1-\alpha)^k]/[1-(1-\alpha)^k]\to0`$
by T193. These fractions multiply the same nonvanishing saving $`\delta^2`$. Only a vanishing fraction of the total raw bits has been saved. The large gap concerns **how to use the available space**.

## What such success forces

Let $`X,X'`$ be independent posterior draws given a file, $`d`$ their Hamming distance, $`\rho=1-2\alpha`$ and $`\nu=(1-\alpha)^k`$. The exact fraction for the best use of any file is

```math
 \frac{E\,\rho^d-\nu}{1-\nu}.
```

For each mask the squared posterior mean equals the expected product of its two answers. Every differing coordinate contributes a factor $`1-2\alpha`$ after averaging over requests. Remove the empty request. This proves the formula, with $`0^0=1`$.

When $`\alpha k\to\infty`$, the fraction tends to one exactly when $`\alpha d\to0`$ in probability. This is equivalent to the existence of a decoder making $`o_P(1/\alpha)`$ grade errors. A posterior draw supplies such a decoder, or minimize the conditional expectation of distance times $`\alpha`$ truncated at one. Conversely use the triangle inequality through the decoded record. The requirement concerns the original grades even though no individual product has to be settled with certainty. With $`\alpha`$ bounded away from zero the same condition requires exact reconstruction with probability tending to one.

## How far can an arbitrary encoding go?

Assume $`\alpha k\to\infty`$ and an arbitrary fixed cap of $`b`$ bits. Write $`s=k-b`$, $`q=h^{-1}(s/k)\le1/2`$. If $`kq\to\infty`$, the optimal fraction is

```math
 \exp(-4\alpha kq(1-q))+o(1).
```

The error is additive. The statement includes diminishing $`q`$ and increasingly large request sizes. It does not assert a sharp exponent for exponentially small fractions. At $`s=\log_2(k+1)`$ on the perfect-code lengths above, the Hamming construction is itself optimal up to $`o(1)`$, with fraction $`(1-2\alpha)^2+o(1)`$.

### A lower tail bound within an arbitrary cell

For the upper bound fix all random coins, giving them to the reader if necessary. Cells are uniform. Except on probability at most $`2^{-\sqrt s}`$ their size $`M`$ satisfies $`\log_2 M\ge s-\sqrt s`$. For any fixed $`\epsilon>0`$ the probability within any such cell of

```math
 d\le(1-\epsilon)2kq(1-q)
```

vanishes uniformly. Otherwise pass to a subsequence with this event of probability bounded below. Condition the independent uniform pair on the event. Its divergence from the original pair in bits is $`O(1)`$. Hence its joint entropy is $`2\log_2 M-O(1)`$ and its mutual information is bounded.

In order of coordinates condition on the joint past. Write $`p_i,p_i'`$ for the conditional plus probabilities under the conditioned law, $`a_i`$ for the actual conditional disagreement and $`b_i`$ for disagreement if the two current marginals were independent. Each of the two sums of expected marginal conditional entropies is at least $`\log_2 M-O(1)`$, since their total is at least the joint entropy and each is at most $`\log_2 M`$. The sum over coordinates of expected conditional mutual informations is $`O(1)`$ by subtraction. Data processing therefore gives

```math
 \sum_i E\,D_{\rm KL}(\mathrm{Ber}(a_i)\|\mathrm{Ber}(b_i))=O(1).
```

But $`b_i\ge p_i(1-p_i)+p_i'(1-p_i')`$. By the convexity in entropy of binary variance from T191,

```math
 \sum_i E b_i\ge(1-o(1))2kq(1-q).
```

Indeed replacing $`s`$ by $`s-\sqrt s-O(1)`$ changes $`q`$ by a relative $`o(1)`$, by continuity away from zero and $`h(x)\sim x\log_2(1/x)`$ at zero. Now $`\sum_i E a_i`$ is smaller by a fixed fraction by the conditioning event. Joint convexity of divergence contradicts the bounded sum. Explicitly binary divergence in natural units is at least $`a\log(a/b)+b-a`$ at the two averages, a positive multiple of $`b`$ for $`a/b`$ bounded below one. The sum would grow as $`kq`$.

If $`\alpha kq`$ diverges, the tail bound makes the value vanish. If bounded, $`\alpha\to0`$ and $`\log\rho=-2\alpha+O(\alpha^2)`$. Let $`\epsilon`$ decrease after taking the limit. This proves the upper bound along every subsequence.

### Attainment

A nearest-center code with $`2^b`$ independent uniform centers achieves mean fractional error $`e\le q(1+o(1))`$. When $`q\to1/2`$ even a fixed center suffices. Otherwise take a radius $`(1+\epsilon)kq`$ with a small fixed positive $`\epsilon`$ keeping it below half the length. A ball contains at least $`2^{k h(\lfloor(1+\epsilon)kq\rfloor/k)}/(k+1)`$ points. The excess of that entropy exponent over $`s`$ dominates $`\log k`$. For $`q\to0`$ it has order $`kq\log(1/q)`$ with $`kq\to\infty`$. Thus expected uncovered mass is $`o(q)`$. Let $`\epsilon`$ decrease slowly. Under the resulting file, two independent draws have expected distance at most $`2ke(1-e)`$ by averaging the disagreement of two binary draws about the center and concavity. Jensen applied to $`\rho^d`$ gives the desired lower bound for bounded $`\alpha kq`$. When it diverges the zero lower bound suffices.

For the perfect-code claim, cells of size below $`\sqrt k`$ have total mass $`O(1/\sqrt k)`$. In larger cells, the chance of distance zero or one tends uniformly to zero. A set of size $`M`$ contains at most $`M\log_2(M)/2`$ cube edges. Split on one coordinate and induct on dimension, using that crossing edges number at most the smaller half's size and $`h(t)\ge 2\min(t,1-t)`$. Hence the fraction is at most $`\rho^2+o(1)`$. The explicit binomial calculation attains it.

**Literature boundary.** [Kirshner and Samorodnitsky](https://arxiv.org/abs/1909.11929) study tight distance-distribution bounds and extremal properties of spheres. [Ordentlich, Polyanskiy and Shayevitz](https://arxiv.org/abs/1909.01221) use related entropy and distance arguments for correlated binary strings. [Cung, Girish and Telatar](https://arxiv.org/abs/2611.03979) give truncation results for binary linear sketches and a different nonlinear separation. Hamming coding, bounds on close pairs and the advantage of nonlinear files in some tasks are established ideas. The use here is to put the gain, the adaptive direct-judgment comparator and the facts forced on every successful file on the same scale.
