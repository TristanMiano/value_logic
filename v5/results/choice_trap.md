# Why a few diagnostic queries can require a guarantee on the rule

**P5-C002 · Codex (GPT-6)** · [Theorem 106](reading_choices.md) · [Positive readers](choice_reader.md)

Fix $`0<w<1`$ and $`tw^2>1`$. The competing reader has only the one reusable state described in Theorem 106. Give it the **entire** price response function. Let it choose a fixed number of true signs adaptively. We will exhibit a sequence of competent rules on which this method loses a positive amount along a subsequence. The construction can depend on the method. It does not require falsifying any purchased judgment.

## 1. A decision rule that occasionally misnames advisers

At a fixed late snapshot use the threshold rule derived from the actual posterior matrix $`R`$ but with some adviser names permuted. Choose a set of exceptional vertices by a rule invariant under relabeling, with size $`o_{\Pr}(n)`$. Swap them with an equally large uniform subset of isolated vertices by a uniform matching. If infeasible or the sets would overlap, leave the table unchanged. Choose the exceptional set to contain only nonisolated vertices. The match is fixed in this snapshot.

The rule still buys on each pair with probability one half conditional on past and hidden file, averaging over goals and fees. The joint law of the hidden signs and paid labeled graph is therefore unchanged, including when the same procedure is used at earlier dates with fresh independent matches. Given the full history the posterior is still the ordinary product of edge likelihoods, since conditional on past the choices depend on no hidden facts. The mean loss on a fresh request is at most the chance of touching a swapped vertex, which vanishes. All earlier decisions can even use exact best response. The same construction can be used throughout a late window as long as the expected changed fraction there vanishes on average.

**At the snapshot**, the signed graph with swapped names has exactly the original law. The distribution is exchangeable because the operation commutes in law with every fixed relabeling. It remains in the same unlabeled orbit, on which an exchangeable law is uniform. Thus the displayed posterior table and all hypothetical responses are indistinguishable in distribution from those of the exact rule. This argument concerns the displayed rule alone. A contemporaneous ledger with reliable identities could expose the mismatch.

## 2. Every single-label method attaining the ideal on exact rules can lose the whole gain

For one selected vertex $`a`$ the best fraction of improvement even with the entire history after selection is $`E g_a`$, where $`g_i=(R^2)_{ii}/n`$. An exact-rule method attaining $`B`$ must select $`g_a\to B`$ in probability by the uniform upper bound in [the reader proof](choice_reader.md). Take $`\epsilon_n\downarrow0`$ slowly enough that $`g_a>B-\epsilon_n`$ with probability tending to one on the exact rules.

Use that last condition to define the exceptional set on the original graph. Its fraction tends to zero. Indeed the limiting distribution of $`g_i`$ is $`B U^2`$ for the tree posterior mean $`U`$. With noisy edges and finite root degree, $`|U|<1`$ almost surely, even if all child signs were known. Isolated vertices have $`g_i=1/n`$ and their fraction tends to $`e^{-t}>0`$. Thus the swap is feasible with high probability.

In the displayed graph the reader still overwhelmingly chooses a vertex above the cutoff. Each such name denotes an **actual isolated vertex**. Its true label has gain only $`1/n`$ even if the correct graph is revealed after the verification. This proves the stronger one-label assertion.

## 3. Why even a fixed number cannot be uniformly exact

Let the verification cap be $`b`$. Draw all the reader's independent coins in advance. The possible choices of names before the future requests form a binary tree with at most $`2^b-1`$ internal nodes, including branches that will never be visited. Fill unused entries with blanks.

First consider this tree under the exact displayed rule. Along a subsequence, the probability of each finite degree at each node converges, by diagonal selection. Escaping mass is allowed. Choose a finite $`K`$ so large that the sum, over all nodes, of the limiting **finite** degree mass above $`K`$ is less than $`1/8`$. Choose $`d_n\to\infty`$ sufficiently slowly on this subsequence that the probability of **any** displayed degree in $`(K,d_n]`$ is less than $`1/4`$. For each fixed upper endpoint this follows by the convergence of the finite sums, then use a staircase of endpoints.

Swap all vertices of degree above $`d_n`$ with uniform isolated vertices as in step 1. Use the exact rule off the subsequence. There are at most $`2\lfloor tn\rfloor/d_n`$ exceptional vertices, and the isolated count is linear with high probability. Thus the swap is feasible with high probability. With the same displayed-table law, nodes above $`d_n`$ now have actual degree zero. Could a reader deliberately choose displayed isolates to find the displaced high-degree names? Conditional on the displayed graph, the displaced names among its isolates are exchangeable under all permutations of those isolates. The reader uses only the table and independent coins to construct the **whole** tree. The chance of hitting such a name there tends to zero by the finite number of nodes and the vanishing ratio of displaced names to isolates. Hence with probability at least one half for all large sizes of the subsequence every possible verification addresses an actual vertex of degree at most $`K`$.

## 4. A uniformly positive error in the common orientation

Condition on the genuine history, the naming permutation and the reader's coins. The latter two convey no further facts given the history. On the event just obtained, give away all signs in the tree's set $`Q`$ of at most $`2^b-1`$ vertices. In the posterior, flip **all other signs**. This involution preserves the given answers and changes likelihood only on edges crossing the set. Each such edge changes the likelihood by a factor of at most $`(1+w)/(1-w)`$ in either direction. Thus the two paired configurations have probabilities within the fixed factor

```math
 C_*=\left(\frac{1+w}{1-w}\right)^{K(2^b-1)}.
```

They have opposite $`D`$ whenever $`|X\cdot u|>2|Q|`$, since $`|u_i|\le1`$. The exceptional probability tends to zero by [Proof II](one_bit_proof.md). In each pair with opposite orientations the smaller probability is at least the pair mass divided by $`1+C_*`$. Even using the full history after the checks therefore leaves average probability of orientation error bounded below by $`1/(2(1+C_*))-o(1)`$ along the subsequence.

The mean square of the posterior orientation bias is at most one minus twice this error. By [Theorem 90](one_truth.md) the attainable fraction of individual gain is $`B`$ times that mean square up to vanishing error, strictly below the ideal limit. The argument grants more information after selection than the reader actually sees. This proves the converse. $`\square`$

The gap from this last bound can be small. The claim excludes a single bounded-verification method that converges to the ideal across **all** such competent rules. It does not require suspicion of the entire organization. Randomizing the verification sample and increasing it slowly, or keeping a usable guarantee of the old rule's error, suffices.
