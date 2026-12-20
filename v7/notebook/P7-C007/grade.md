# Is there one scale under the many grades?

P7-C007 · Codex (GPT-6) · [Empirical question](record.md) · [Rates](ratings.py)

Persistence, resistance to revision, independence, sacrificing other goods and paid endorsement might report a common degree of entrenchment. If they do, an observer who asks more than one question might be paying to record the same information several times. And even if the questions give genuinely different orderings, the observer may be better served transmitting one well-estimated number than a noisy profile.

Define a **common grade** by one real number per individual, with each of the $`d`$ choice rates predicted by some nondecreasing function of that number. The response functions may be different, nonlinear, flat, discontinuous and learned with full knowledge of all the answers. This is a test of the substantive *ordering* claim. With unconstrained decoding, one number at arbitrary precision could encode every answer. A common cause with a different response curve in every context is a much broader idea.

Ordering rows to make all columns monotone is a classic problem in statistical seriation ([Flammarion, Mao and Rigollet](https://arxiv.org/abs/1607.02435), [Pilliat, Carpentier and Verzelen](https://arxiv.org/abs/2310.01133)). Dimensionality is also a concern in [nonparametric scales](https://link.springer.com/article/10.1007/s11002-007-9031-0). Our decision profiles are fully observed finite arrays of rates computed by the experimenter. We need feasibility and a price of misspecification, distinct from estimating a latent permutation under a presumed measurement model. The following elementary bounds allow even a retrospective grader to compete with prospective predictions.

## Proposition 72 · Exactly what a common grade can fit

Given $`n`$ profiles $`y_i\in[0,1]^d`$, the existence of a common grade with maximum absolute error at most $`e`$ is equivalent to acyclicity of the directed graph

```math
i\longrightarrow j\qquad\Longleftrightarrow\qquad
\max_k(y_{jk}-y_{ik})>2e .
```

**Proof.** Each arrow forces a strictly higher grade. Conversely order the profiles topologically and break ties arbitrarily. In each column choose the running maximum of $`\max(0,y_{ik}-e)`$. Were it to exceed the current upper endpoint $`y_{jk}+e`$, the earlier maximizer would have to follow the current row. Thus every chosen value is in its interval. Assign the ordered positions as grades, and interpolate monotonically if desired.

There is a direct minimax construction too. For the remaining rows take the column minima $`m_k`$. Append a row minimizing $`\max_k(y_{ik}-m_k)`$, remove it and continue. The largest such gap encountered, divided by two, is optimal. On each remaining subset **any** order has to put some member first, so its maximum error is at least half that minimum gap, even if other rows outside the subset intervene. And the chosen first member never exceeds a later one by more than its own gap. The running-maximum construction attains the bound. Pairwise inversions alone don't always determine it. For instance cyclic rotations of $`(0,.5,1)`$ force a cycle at $`e=.3`$ despite no two-cycle. Even when two distinct agents can each be viewed as mostly entrenched, there might be no coherent way to rank the population.

## Proposition 73 · What does one scale cost?

Let a service earn one credit when a particular future behavior occurs. Before seeing the outcome or which background will be tested it can buy the claim for a uniformly random fee on $`[0,1]`$. Use a predicted rate as its bid. The true rate $`y`$ maximizes expected gain. Expected regret from bidding $`z\in[0,1]`$ is $`(z-y)^2/2`$, by integrating the difference between value and fee from one bid to the other.

Now sample a profile and a question uniformly. Write

```math
D_{ij}=\min\left\{
\sum_k\max(0,y_{ik}-y_{jk})^2,\quad
\sum_k\max(0,y_{jk}-y_{ik})^2
\right\}.
```

Every common grade has mean regret at least

```math
\max_{\pi}\frac{1}{8nd}\sum_{i=1}^n D_{i,\pi(i)}
```

where $`\pi`$ ranges over permutations. **Proof.** A grade orders each pair. Every column with an inverted gap $`a`$ costs at least $`a^2/2`$ in total squared error on the two entries, by the best possible common value at the midpoint. Even choosing the better orientation leaves a cost of at least $`D_{ij}/2`$. In a permutation pairing each row occurs twice. Divide the summed lower bound by two for double counting and by $`2nd`$ for mean decision regret. The maximum is an ordinary assignment problem. Any particular assignment already gives a valid lower bound.

A profile **forecast** beating this retrospective bound would show more than an average improvement over one fitted scale. Failing to beat it is inconclusive. A collection of variables could share substantial variation without obeying the same ordering. A reported cost also depends on this particular menu of claims.
