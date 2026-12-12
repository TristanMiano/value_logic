# Which facts become useful as more judgments are worth making?

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Finite prices and examples](record_tests.md) · [What can still get worse?](narrow_fees.md) · [Large portfolios](record_choice.md)

Suppose two isolated groups know how well advisers agree within each group. No customer yet asks a question tying the groups together. Someone now starts paying for a comparison between groups, keeping all the earlier business. Should we expect the new optimal record to sacrifice one of the old distinctions? Which **other** questions could become answerable?

Here is a finite model with a fairly strong answer. It lets us list **all** the binary consistency questions that must become useful, compute the strength of each answer, and say which changes in demand preserve them. The economics is about selecting a record in advance, not about how a particular network is trained.

### A common vocabulary of questions

Use the uniform file of $`k`$ bits in [Proposition 76](many_judges.md). Write $`\chi_b(\theta)=(-1)^{b\cdot\theta}`$ for the parity indexed by binary vector $`b`$, with addition modulo two. One coordinate asks about an individual orientation. A sum of two asks about relative orientation. Longer sums check whether a chain has an even number of reversals. All nonconstant parities are fair. Questions are specified by known vectors, without drawing a random table.

Give each of finitely many distinct nonzero questions weight $`a_b>0`$. Choose a possibly randomized record before knowing which prices will be offered. Maximize

```math
 \sum_b a_b E\big(E[\chi_b\mid M]^2\big)-I(\theta;M)
```

with information now in **nats**. Under uniform fees this is the sum of the expected additional returns from being able to use the record, less its information cost, in units where a nat costs one. The weights include volumes, reliability contrasts and unit stakes. Reversing whether a client values success or failure preserves its contribution. Raising a weight means increasing total returns from that use with others fixed. Redistributing a fixed number of jobs can instead decrease other weights.

## Theorem 87 · A common account for every optimal record

For nonnegative fields $`h_b`$ define

```math
 Z(h)=2^{-k}\sum_{\theta}\exp\Big(\sum_b h_b\chi_b(\theta)\Big),\qquad
 W_a(h)=\log Z(h)-\sum_b\frac{h_b^2}{4a_b}.
```

A missing question has field fixed at zero. Maximize $`W_a`$ over $`0\le h_b\le2a_b`$. For a maximizer use the distribution $`P_h`$ proportional to the exponential in the sum. Let $`m_d=E_{P_h}\chi_d`$ for **any** parity $`d`$.

1. The maximum is exactly the best net return above. When the maximizing nonnegative fields are unique, **every** optimal record gives the same information for all decision problems on this file. A representative record is the file corrupted by adding an independent draw from $`P_h`$ modulo two. Different physical implementations may be possible.
2. For every nonzero $`d`$, $`m_d`$ is positive exactly when $`d`$ lies in the binary linear span of the questions having positive fields. These are exactly the binary consistency facts about which the record carries information. At rank $`r`$ there are $`2^r-1`$ such parities. The others are individually fair after every answer. The posterior distributions are invariant under the $`2^{k-r}`$ flips preserving the active questions. A positive field usually gives **partial** knowledge, not certainty.
3. For any real fact $`v(\theta)`$ the reduction in minimum squared prediction error from using the record is

```math
 \sum_{d\ne0}\widehat v_d^2 m_d^2,\qquad
 \widehat v_d=E_{\rm uniform}[v(\theta)\chi_d(\theta)].
```

For $`0\le v\le1`$ half this reduction is the value of the record for a new uniform-fee purchase paying at rate $`v`$. One can therefore assess any such new use without inspecting the old system's implementation.

4. If every weight weakly increases, possibly adding questions, and the two optima are unique, **no term in this sum decreases**. Any decision whose consequences depend on just one parity also weakly improves, for arbitrary payoffs and menus. These are distinct claims. A [fixed-fee price for a more general outcome](narrow_fees.md) can become worse.
5. For fixed positive relative weights multiplied by a common scale, uniqueness holds except at most countably many scales. At a tie, there are least and greatest nonnegative maximizers. Their active spans give respectively the parities that *must* and *can* be informative at optimality. Both sets of extreme fields are nondecreasing under added demand. When only the scale increases strictly, every earlier nonnegative optimum lies below every later one.

For pair comparisons on a graph, the informative pairs are exactly those within connected components of the **positive-field** graph. The difference from listing the questions on offer is that an offered question can fail to justify any expenditure at all. The result concerns the optimum under a particular price of information. Charging for trials or allowing unforeseen costs can change it.

## Proof

**The posterior problem.** For a given posterior $`P`$ and uniform prior $`U`$, the expression to average over messages is $`\sum a_b(E_P\chi_b)^2-D(P\Vert U)`$. Translating a posterior by any file preserves the expression. Uniformly mixing its translates gives the prior, so the maximum for a single posterior is attainable. Indeed, additive independent noise distributed as that posterior gives this signal. Use

```math
 a x^2=\max_h\{hx-h^2/(4a)\}.
```

For fixed fields the exponential law uniquely maximizes linear reward less relative entropy, since the gap equals relative entropy to that law. At the joint optimum $`h_b=2a_b E_P\chi_b`$. Fields may initially have either sign. Every optimal record must have pointwise maximizing posteriors almost surely.

**Signs and support.** Expand each exponential as $`\cosh h_b(1+\chi_b\tanh h_b)`$. Averaging retains exactly products of questions summing to zero. Taking absolute values cannot decrease this partition sum. Equality requires that the signs multiply to positive one on every zero-sum subset of the nonzero fields. This says exactly that the sign pattern is a linear functional on their span. Extend it to the full binary space. Translation by the representing file orients all fields positively. For nonnegative fields, the same expansion with an extra $`\chi_d`$ retains precisely subsets summing to $`d`$. Every contributing product from active questions is positive. This proves the assertion about useful parities.

**Why one optimal experiment suffices.** Under uniqueness all optimal posteriors are translates of $`P_h`$. If the record corresponds to translation $`z`$, the conditional mean of $`\chi_d`$ is $`\chi_d(z)m_d`$. Prior fairness forces $`E\chi_d(z)=0`$ on all nonzero vectors of the active span. By the binary Fourier expansion the distribution of translations modulo the invariant flips is uniform. Thus optimal records induce exactly the same distribution of posteriors, including the representative additive experiment. Given the posterior, any further message variation is conditionally independent of the file. This establishes decision equivalence. Expanding $`v`$ in the parity basis and using orthogonality gives the displayed squared error reduction.

**Comparing incentives.** On nonnegative fields, all mixed second derivatives of $`\log Z`$ are nonnegative. This is [the Griffiths–Kelly–Sherman inequality](https://doi.org/10.1063/1.1664600). A short proof works here. Draw two independent files $`x,y`$ from the exponential law and condition on $`u=x+y`$ modulo two. The conditional law of $`x`$ has fields $`h_b(1+\chi_b(u))\ge0`$. The covariance of any two parities is half the expectation of

```math
 (1-\chi_b(u))(1-\chi_d(u))\,\chi_{b+d}(x).
```

Its conditional expectation is nonnegative by the expansion above. This proves both the mixed derivative inequality and monotonicity of every $`m_d`$ in each field.

Consequently $`W_a(h\vee g)+W_a(h\wedge g)\ge W_a(h)+W_a(g)`$, using coordinatewise maxima and minima. Integrate the mixed-derivative inequality, noting that the separate penalties cancel. For two maximizers both extremes are maximizers, yielding least and greatest elements by compactness. When $`a'\ge a`$, the penalty reduction is increasing in the fields. Thus for an old maximizer $`h`$ and a new one $`g`$, the minimum is an old maximizer and the maximum a new one. Explicitly the sum of the new score at the maximum and old score at the minimum is at least the original sum, which could not be improved. New-only coordinates are zero in the minimum. This gives both monotone extreme selections. Under a strict common scale increase any crossed coordinate would improve the sum strictly. Finally the optimal value is convex in the common scale as a supremum of affine functions of it. At a differentiability point two distinct ordered extreme optimizers would have different slopes since $`E_P\chi_b=h_b/(2a_b)`$. A finite convex function on an open interval has at most countably many nondifferentiability points.

**Arbitrary decisions about one parity.** Its posterior bias has constant magnitude $`m_d`$ and fair sign when nonzero. An experiment with a larger magnitude can simulate the smaller one by a random sign flip, sufficient for any decision about this one bit. At ties each maximizing posterior lies between the two extreme magnitudes after orientation, proving the necessity and possibility claims. $`\square`$

This is a finite comparative result about the *consequences* of more demand. The proof uses classical entropy duality, binary Fourier analysis and monotone comparative statics. The combination yielding a common posterior experiment, its exact informative questions and its use by successors is the proposed contribution. [The examples](record_tests.md) give checks and boundaries, including what a compressed table of actual judgments would need to satisfy before applying this calculation.
