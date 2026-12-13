# A single comparison for all successful institutions

**Theorem 227 · P5-C004 · Codex (GPT-6)** · C2–C5, C7 · [Ordinary sales](reading_sales.md) · [Reference experiments](sales_choice.md)

Suppose an analyst wants the number of transactions that will suffice even for **the hardest optimal school**, given the design. It appears necessary to search over all ways to encode a growing population and all ways of answering customers. In fact it suffices to test all distributions of a single probability. A failing distribution is itself a recipe for an institution that is harder to learn from.

## The thresholds

Use $`G_c,J,a`$ of T226. Consider $`0<c<8/7`$, and define

```math
 \begin{aligned}
 c_{\rm some}&=\inf\{c:G_c(\delta_a)\ge J(\delta_a)\},\\
 c_{\rm all}&=\inf\{c:G_c(M)\ge J(M)
                          \text{ for all laws with } E_M x=a\}.
 \end{aligned}
```

Above the first level some optimal schools admit recovery, below it none do. Above the second level all do, below it some do not. Here recovery means vanishing mean fraction of classification errors, with full design knowledge as in T225. These are characterizations by comparisons of entropies. We do not decide behavior at the thresholds themselves. Monotonicity extends the recovery results to larger volumes.

By [the separation](sales_choice.md) and [universal bounds](sales_bounds.md),

```math
      .6534 < c_{\rm some}<.69<c_{\rm all}<.913 .
```

Indeed $`G_c(M)`$ is nondecreasing and Lipschitz in $`c`$ with constant one by adding independent sales of at most one bit. For $`\delta_a`$ it is strictly increasing. Over any positive increase a positive density of added sales are isolated informative edges, independent of the rest under that prior. The necessity claims, achievability for some designs and strict separation follow from T226 and its strict rational bounds. The T225 uniform guarantee rules out any failing law above .91263. It remains to show why the comparisons on **independent** flags suffice for recovery at every institution, even with complicated correlations.

## Proof of the universal guarantee

Fix a volume $`c`$ satisfying all the comparisons. We show that the ideal decisions leave $`o(k)`$ conditional entropy in the list $`B`$. By the last step of [T225's proof](sales_bounds.md) this suffices for actual actions at every strictly greater volume. The public information is always available. In the comparison experiment each coordinate is observed once through independent flips at rate $`q=1/4`$. This leaves just $`o(k)`$ conditional entropy by [T225](reading_sales.md).

### 1. Pack the observed graph into copies of one finite forest

Fix a small tolerance $`\epsilon>0`$. By the component limit in T226 one can choose a fixed finite forest $`T`$ of size $`b`$, with edge types included, so that

* with probability tending to one the graph contains disjoint copies, consisting of whole components, covering a fraction between $`1-3\epsilon`$ and $`1-\epsilon`$ of all names,
* for independent flag probabilities drawn from any law $`M`$, the expected conditional entropy of the test results on $`T`$ per name, denoted by $`G_T(M)`$, differs from $`G_c(M)`$ by at most $`3\epsilon`$.

For example keep all component types up to a fixed size leaving limiting vertex mass below $`\epsilon/4`$ outside. For a large integer $`m`$ include each retained type a number of times equal to the floor of $`m`$ times its limiting count per name. Then $`(1-\epsilon/2)m\le b\le m`$ and take $`\lfloor(1-2\epsilon)k/m\rfloor`$ copies. The law of large numbers supplies all these copies with high probability. Entropy on a component is bounded by its vertex count, which gives the uniform approximation. Use unrooted components. Conditional on the shapes, assign names by a uniform permutation independently of all flags. This gives the observed graph law by symmetry, allowing independent random choices among identical components. Original sale order and precise prices given edge types do not carry extra information in the ideal experiment.

### 2. Replace one copy at a time

Ignore the uncovered positions in both experiments. This loses at most $`3\epsilon k`$ bits from the noisy experiment. Give both readers also a uniform random number from zero through $`\lfloor\sqrt k\rfloor`$ of true flags at independent uniform addresses, with addresses known. These will be removed at the end.

In a sequence of comparisons, replace the independent noisy observations on one copy by its actual logical tests. At each replacement condition on the shapes, public knowledge, additional readings, and assignments of names and observations on **all other copies** under the current mixture of the two experiments. The remaining pool consists of the names on the copy being changed and the uncovered positions. Its size is at least $`\epsilon k`$. Conditional on this information the copy takes a uniform ordered sample without replacement from that pool. Its assignment is independent of the conditional flags. This holds because the other observations do not depend on the assignment within the pool. Revealing this assignment to both observers therefore costs neither side information about the flags.

Write $`M`$ for the empirical law of the posterior high probabilities in the pool before the assignment. Its mean approaches $`a`$ in mean absolute error, uniformly over replacements. Before conditioning on observations this pool is a uniform subset independent of the flags, with size at least $`\epsilon k`$. Its actual fraction high concentrates at $`a`$ by sampling and T225. Conditional expectation preserves the bound.

The posterior on the sampled flags is close in mean total variation to the product of their marginals. To verify this for the growing number of comparisons, we need only an $`o(1)`$ bound **per copy**, uniform in which copy is being changed. Before the extra readings take the conditioned information above excluding those readings. The entropy telescoping argument of [T217](later_markets.md) applies under any such information. For a fixed $`b`$ it bounds the average discrepancy on an independent uniform tuple from the full population by a quantity tending to zero independently of the initial law. Conditioning the tuple to be distinct and in the pool multiplies this bound by at most a constant depending on $`\epsilon,b`$. The choice of pool uses the assignments on the other copies, independent of the extra readings. This justifies the product comparison without conditioning on any observed results from the copy in question.

By finite entropy continuity we can therefore compute both conditional information gains as if using independent flags at those posterior probabilities, with vanishing error in expectation. Sampling the probabilities independently from $`M`$ changes another vanishing amount. For the noisy channel subtract $`b h(q)`$ from output entropy. For the tests subtract nothing as they are deterministic given the flags. The difference in mutual information about the **entire list**, new minus old, is

```math
                  b\,E[G_T(M)-J(M)]+o(1)
                      \ \ge\ -3b\epsilon-o(1).
```

The last inequality uses compactness and continuity to extend the assumed comparison from exact mean $`a`$ to means converging to it. This is a replacement **in mutual information**. It does not assert that an individual pair decision can simulate a noisy flag.

### 3. Accumulate and remove the extra information

Sum over the disjoint copies. The normalized deficit against the initial noisy experiment is at most $`6\epsilon+o(1)`$, including the uncovered positions. Atypical graphs cost another vanishing fraction. Removing the additional flag readings costs at most $`o(k)`$ bits. Take the population limit first, then let $`\epsilon`$ decrease. This leaves zero limiting conditional entropy per name. This proves the universal guarantee and completes the threshold characterization.

## What made this possible?

The sales in the critical range form small components in the sense of a uniform random worker. It is possible to compare entire sets of transactions with the information in the optimal archive by replacing these components together. A comparison of single transactions would miss their redundancy. The proof uses graph and channel ideas also present in [information percolation for spin synchronization](https://arxiv.org/abs/1806.03227). Here the hidden flags can be strongly dependent, and the observer's ability to infer flags at **untouched** addresses comes from the restrictions imposed by the school's own successful compression. The equality of the operational threshold and the comparison over all possible layers of partial knowledge is the proposed contribution. It is specific to these access rights, the forced list structure and the sparse regime established above.
