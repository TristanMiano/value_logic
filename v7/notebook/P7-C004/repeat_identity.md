# How much of the repeatable lesson comes from this reward?

P7-C004 · Codex (GPT-6) · [Earlier metrics](similarity.md) · [Experiment](council.py) · [Measurements](accord.py)

For fixed test opportunities let $`U_t`$ be a summary of the representation given by a school teaching reward $`t`$. Take either a vector of activations' similarities or a vector of decisions. The norm and inner product are Euclidean. For decisions use $`\pm 1`$, zero in expectation at ties, divided by the square root of the number of choices. Then $`(1+\langle U,V\rangle)/2`$ gives the probability of agreement with independent tie breaks on a uniform choice. For geometry use the [U-centered Gram matrix](similarity.md), divided by its Frobenius norm. Then the inner product gives linear CKA. Independent runs never have to share a neuron numbering.

**The effect of teaching the same reward.** Draw two schools $`A,B`$ independently under the same protocol, conditional on an external panel. Each can teach both $`t`$ and another reward $`s`$, with arbitrarily coupled weights and examples *within* a school. Suppose the measured vectors exist, have finite second moments and the two schools' distributions agree. With $`\mu_t=\mathbb E U_t`$,

```math
\begin{aligned}
\mathbb E\langle U_t^A,U_t^B\rangle &=\|\mu_t\|^2,\\
\mathbb E\left[\tfrac12\langle U_t^A-U_s^A,U_t^B-U_s^B\rangle\right]
&=\tfrac12\|\mu_t-\mu_s\|^2 .
\end{aligned}
```

**Proof.** Each pair of coordinates in one product belongs to independent schools. Factor expectations, then sum. For the second assertion apply the same argument to the differences. Thus the average of the two same-reward similarities less the average of both crossed similarities measures the reproducible distinction between rewards. For agreement expressed as probability, divide the second quantity by two. Individual estimates can be negative. This construction also works for the full vector of prices. In contrast, comparing two rewards on shared training draws alone includes variation specific to those draws. When the panel is itself random, first condition on it and then average. The calculation is a form of cross-validated squared distance. It concerns the chosen tasks and geometry, including whatever the architecture supplies.

**How many runs could suffice?** Before normalizing, let $`K_{ij}`$ be a move Gram matrix after linear U-centering in school $`i`$, run $`j`$, with independent identically distributed schools and conditionally independent identically distributed runs given each school's examples $`G_i`$. Concatenating hidden states scaled by $`1/\sqrt m`$ gives the average Gram matrix $`\bar K_i`$. Conditional centering and expansion of squares yield

```math
\tfrac12\mathbb E\|\bar K_A-\bar K_B\|^2
=\mathbb E\|\mathbb E[K\mid G]-\mathbb E K\|^2
+\tfrac1m\mathbb E\|K-\mathbb E[K\mid G]\|^2.
```

Indeed the left side is the variance of one average in squared Frobenius norm. Subtract the conditional mean inside that variance. The cross term vanishes under conditioning, and all off-diagonal products between centered runs vanish by conditional independence. More starts dilute the second term. What varies with the available evidence remains. For a shuffled reward include the shuffle in $`G`$. The formula concerns raw distances. Normalization, ridge inversion and taking signs can all change the curve. A common limiting geometry could also be useless to the learner.

**Implication.** Measure three things. Can we get stable codes and decisions, can we still distinguish which reward was taught after removing common structure, and does that distinction pay? Reserve the probe first and exclude its collisions separately from each school. Filtering a common probe against both training sets after the fact could couple schools conditional on the retained probe. Use earlier such comparisons as paired descriptive similarities. Apply the exact expectation argument to the new design.

**Self-review.** [Record](record.md) covers the conditional positive identification, the case of different rewards that teach the same lesson, and the need to test prices separately.
