# From profitable purchases to relative facts

**P5-C002 · Codex (GPT-6)** · [Theorem 90](one_truth.md) · [Second half of proof](one_bit_proof.md)

We need two directions. Even an ideal reader faces a local limit on what a network of comparisons can convey. The actual paid history approaches this limit without receiving the true orientations used in deriving it.

## 1. What remains random under a buyer's own policy?

Write $`H_s`$ for the public history after $`s`$ customers. Given the past and a pair, the success rate of a buyer who wants result $`\sigma=\pm1`$ is

```math
 p_\sigma=\frac{1+\sigma w E[X_iX_j\mid H_{s-1}]}2 .
```

Make an auxiliary purchase if the fee falls below this rate, computed from the **actual** history. Couple each actual and auxiliary decision to the same potential report. Conditional on the signs and all previous randomness, averaging the two goals and fees buys with probability one half on each pair, independently of its report. Thus the auxiliary purchases are independent random contacts with probability one half per slot, with fresh errors. This holds on future blocks even given the signs and the real past.

For a conditional disagreement probability $`a`$ between the two choices, loss is at least $`a^2/4`$. Mistakes cost the distance from the threshold and at most $`2x`$ of the fee mass can lie within distance $`x`$. Cauchy–Schwarz bounds the expected total disagreements by $`2\sqrt{\lfloor tn\rfloor R_n}=o(n)`$ for cumulative loss $`R_n`$. The graph of actual reports therefore differs in $`o_{\Pr}(n)`$ edge occurrences, possibly chosen adaptively.

For every actual history of positive likelihood the posterior is proportional to

```math
 \prod_{\text{purchases }s}(1+wY_s X_{i_s}X_{j_s}).
```

All terms specifying requests, fees and actions given the history are independent of the hidden signs once the displayed history is fixed. The same statement holds almost surely using densities. Thus even for policies that respond to individual reports, the posterior has the graphical conditional independences used below. Global reversal is a symmetry.

**Local convergence.** For each fixed depth, neighborhoods in the auxiliary multigraph converge around a uniform vertex to the Poisson tree of [the statement](one_truth.md) with independent signs on vertices and independent errors on edges. Here signs mean the original $`X`$ before transforming the observations. To see this, expose incident slots successively. Each unexposed slot hits a given vertex in a paid pair with probability $`1/n`$ before exploration. After excluding a bounded previously explored set, the remaining counts still have Poisson limits of mean $`t`$ by the binomial law, with uniform new endpoints. A bounded exploration collides with probability $`O(1/n)`$. Two explorations give independent limits, so empirical averages of bounded local functions converge in probability by the second moment. Independent marks on vertices can be included.

Removing the bound on exploration size is legitimate. Fixed-radius ball sizes have uniformly bounded second moments. Count pairs of paths of bounded lengths starting at the same root. For each possible union with $`v`$ vertices and $`e`$ distinct edges there are at most $`O(n^{v-1})`$ choices and probability $`O(n^{-e})`$ of appearance, with $`e\ge v-1`$. The same bound implies that the union of the auxiliary balls around any $`o_{\Pr}(n)`$ marked vertices has size $`o_{\Pr}(n)`$, by Cauchy–Schwarz. Mark endpoints of changed contacts. A first change on any path is reached via unchanged edges. Hence actual local empirical averages have the same limits. The argument applies to each fixed time block as well.

## 2. What can the boundary teach?

Let $`f_i`$ be the posterior mean of $`X_i`$ given $`H`$ and the true signs at distance at least $`L`$ from $`i`$ in the paid graph, including disconnected vertices, for fixed $`L\ge1`$. By factorization it uses only the reports in the ball and the signs on its boundary. On a tree, multiply each vertex sign by the product of reports along the path from the root. It now equals the root sign times the product of the errors. The reports on a tree are independent fair signs given the root and errors, by bijection with the remaining vertex signs. Thus the transformed boundary is exactly a broadcast of the root down the tree. For fixed $`L`$,

```math
 \frac1n\sum_i f_i^2\ \longrightarrow\ B_L
```

in probability and mean. The full empirical law converges in the same way against bounded continuous functions.

**Tree facts used here.** More distant levels are a garbling of earlier levels, so $`B_L`$ decreases to a limit. A binary symmetric experiment can be described by its absolute posterior bias and a sign. For independent observations conditional on the fair root, with squared biases $`x,y`$ after conditioning on the magnitudes, the combined expected squared bias is

```math
 \frac{x+y-2xy}{1-xy}\le x+y-xy
```

by direct averaging of the two relative signs, with value one at $`x=y=1`$. A transmission over one edge multiplies squared bias by $`w^2`$. Averaging the product bound for Poisson offspring gives $`B_{L+1}\le1-\exp(-tw^2 B_L)`$. This is the tree form of an [information-percolation comparison](https://arxiv.org/abs/1806.03227). Equality holds for perfect edges. In particular $`B=0`$ up through $`tw^2=1`$.

For $`\lambda=tw^2>1`$, take the sum of broadcast signs at depth $`L`$ divided by $`(tw)^L`$. Its correlation moment with the root is one, and its second moment is $`\sum_{j=0}^L\lambda^{-j}`$. Indeed, conditioning on offspring, distinct children give cross terms totaling one in expectation by the second factorial moment of a Poisson variable, and equal children contribute the previous second moment divided by $`\lambda`$. Projection onto the conditional mean gives $`B\ge1-1/\lambda`$.

We use **[Yu and Polyanskiy, Theorem 1](https://arxiv.org/pdf/2211.15242#page=2)** for the next step. For the binary symmetric broadcast with Poisson offspring, no additional observations and $`0<w<1`$, initializing the recursion with any nontrivial symmetric observation at the tips gives the same limiting posterior law as perfect tips. In particular independently revealing just a fixed fraction $`p>0`$ of tip signs suffices. The log likelihoods are finite after one step. Squared posterior bias is a bounded continuous function of log likelihood. The Poisson offspring law avoids their exceptional case. At $`w=1`$ the same result follows by iterating $`b\mapsto1-\exp(-tb)`$ from $`p`$.

We also need convergence of $`B(t',w)`$ to $`B(t,w)`$ as $`t'\uparrow t`$ above threshold. Any subsequential limit of the fixed point laws of bounded posterior means is still a fixed point. The recursion with $`0<w<1`$ is continuous for each finite offspring count, and the Poisson tail is uniformly small. For instance, conditional on a positive parent, independently draw each child's posterior mean $`x`$ from its unconditional symmetric law tilted by $`1+wx`$, then combine the messages by summing $`\mathrm{arctanh}(wx)`$ and taking the hyperbolic tangent. The lower bound keeps the limit nontrivial, so uniqueness applies. For perfect edges use the positive solution of the scalar recursion.

## 3. An upper bound on any reader

For roots farther apart than $`2L`$, condition on the exterior of both open balls. Their interiors are independent with means $`f_i,f_j`$ at the centers. Therefore $`R_{ij}=E[f_i f_j\mid H]`$. The proportion of other pairs tends to zero by local convergence. Jensen's inequality gives

```math
 \limsup_n E\,\|R\|_F^2/n^2\ \le\
 \lim_n E\left(\frac1n\sum_i f_i^2\right)^2=B_L^2.
```

Send $`L`$ to infinity. This uses no assumption that distant parts of the actual posterior already have weak dependence.

## 4. Matching the bound by judging predictions on later business

Let $`B>0`$. Reserve a final $`(t-t')n+O(1)`$ arrivals for validation, where $`1/w^2<t'<t`$. We will obtain a vector $`z`$, from the history and independent randomization alone, with $`\|z\|^2=n`$ and $`(X\cdot z/n)^2`$ arbitrarily close to or above $`B'=B(t',w)`$ with high probability.

* Mark each adviser independently with a small fixed probability $`p>0`$. Try all assignments to the marked signs. Except on an event of vanishing probability there are at most $`2^{2pn}`$ candidates. This is a decoding argument, with **no oracle** revealing the correct assignment.
* On each candidate, for each root use the local tree estimator on the first block with only the marked signs at depth $`L`$ revealed. Use zero on a non-tree ball. For the candidate with true marked signs, the score vector $`y`$ has both $`X\cdot y/n`$ and $`\|y\|^2/n`$ converging to the same mean squared bias $`b`$, by local convergence and the conditional mean identity. Choose $`L`$ large after fixing $`p`$ so $`b`$ is sufficiently close to $`B'`$. Discard candidates with mean square below $`B'/4`$ and normalize the others to length $`\sqrt n`$. All entries now have magnitude at most $`2/\sqrt{B'}`$. The good candidate has squared alignment tending to $`b`$.
* Score a remaining vector on the last $`m`$ arrivals by $`2\sum Y_s z_{i_s}z_{j_s}/(mw)`$, summing only paid reports there. Under the auxiliary purchases this has conditional mean $`(n(X\cdot z/n)^2-1)/(n-1)`$ given the signs, marks and first block. The future auxiliary trials are conditionally independent. For any desired positive accuracy, Hoeffding's inequality gives an exponential tail in $`n`$ with a rate independent of $`p,L`$. Choose $`p`$ small enough for a union bound **before** choosing $`L`$. Replacing auxiliary by actual purchases changes every score by $`o_{\Pr}(1)`$ using the same entry bound. Thus choosing the best actual score achieves the desired alignment. Use an arbitrary unit-scale vector if the list is empty.

Let $`\lambda_1`$ be the largest eigenvalue of $`R`$. Conditional on the history and the independent marks, the expected squared alignment of the selected vector is $`z^\top R z/n^2\le\lambda_1/n`$. High-probability success therefore lower bounds $`\lambda_1/n`$ in probability, by conditioning the failure probability and applying Markov's inequality. Let the accuracy go to zero and then $`t'\uparrow t`$. Since $`(\lambda_1/n)^2\le\|R\|_F^2/n^2\le1`$, the upper bound proves

```math
 \frac{\lambda_1}n\ \longrightarrow\ B,\qquad
 E\,\frac{\|R-uu^\top\|_F^2}{n^2}\ \longrightarrow\ 0
```

with the first convergence in probability and mean, and $`u`$ as in [Theorem 90](one_truth.md). This also holds when $`B=0`$ by the upper bound. In particular the residual matrix is positive semidefinite and $`|u_i|\le1`$.

The proof gives the relative prediction table. [Proof II](one_bit_proof.md) shows why that table controls other uses even if a successor can choose what to investigate.
