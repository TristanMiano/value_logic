# Exactly when can old judgments do the work of a fact for a new customer?

**Theorem 218 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Market and construction](later_markets.md) · [What a bias can reveal](uneven_grades.md)

Two records predict exactly the same performance on every test that currently pays. One predicts very different performance on a new assignment. Is this a real possibility for successful institutions, or does reaching the best price of information rule it out? The following test is necessary and sufficient. If it passes, **a successor can use the decisions without understanding the old file format**. If it fails, a single extra bit can be worth a positive amount per later use even at the best attainable old performance.

## The test

Take [T217](later_markets.md) with positive fixed rate cap. Each old kind $`g`$ is an assessment problem as in [T182](judgment_review.md). On its sampled grades $`x`$ let $`g(x)\in[0,1]`$ be the probability an earlier recommendation holds up. The case outcome is fresh given these grades. At each use one may accept, reverse, or verify at a uniform price. Maximize negative expense. All named old kinds have positive demand. Take a proposed new kind $`l`$ of the same form with any fixed bounded list of fields. It need not occur at all in the old market.

For a list of posterior vectors let

```math
             P_g(q_1,\ldots,q_d)=
                 \sum_x g(x)\prod_{i=1}^d q_i(x_i).
```

The following comparison uses only **single-grade** laws and their couplings.

1. Take any two possible environments, allowing the same environment twice. In each choose any maximizing collection of posterior laws in T217. Write these as $`M_j,M'_j`$.
2. In each field choose any joint law $`\Gamma_j`$ for a pair $`(q,q')`$ with those marginals. Each time a slot is required, draw a new independent pair in its field. The pairing is common across kinds.
3. Retain the comparison if for every old kind, $`P_g(q)=P_g(q')`$ almost surely on its list of slots. **The test passes if every retained comparison also gives $`P_l(q)=P_l(q')`$ almost surely.**

This is a mathematical criterion. For large alphabets the optimization over probability laws need not be easy. A price variant appears below.

## What passing guarantees

In every sequence of asymptotically optimal institutions, allow any auxiliary $`o(k)`$ bits alongside the original file $`Z`$. These bits can be chosen with knowledge of the grades, environment and encoding randomness, **before** the new addresses arrive. A user with the old file suffers $`o(1)`$ more expected cost on the new assignment than a user who also gets those bits. More strongly, there is a common prescription for recovering the richer user's conditional success probability to vanishing mean squared difference, using only the old judge's responses to hypothetical customers at this very file. The prescription needs the market model. It does not need to know the institution's algorithm or its internal representation.

The richer user's probability can itself be quite uncertain. Passing says that no further small piece of context will substantially improve the forecast on a random assignment, and that the **old judgments already supply that forecast**. A new file redesigned for the new use could do better. Applying the test to each indicator of a grade configuration in a fixed tuple gives the corresponding guarantee for its full conditional distribution, hence for every bounded use of that distribution.

## Why the criterion suffices

### Behavior predicts the old products

Include all the extra bits, the environment and the additional random readings of T217 in $`Y`$. For each name $`i`$ let $`q_i`$ be its marginal posterior given $`Y`$. For a tuple of addresses $`I`$, conditional probability given $`Y`$ differs from $`P_g(q_I)`$ in vanishing mean square by the average product approximation. For each old kind, the conditional probability given only $`Z`$ also differs by vanishing mean square. Indeed the improvement from $`Y`$ is the **squared change of probability** by T182 and cannot be positive in the limit by T217. The actual institutional decisions lose $`o(1)`$ against the best use of $`Z`$ for the same reason.

Give an observer the response function: accept counts one, reverse zero and verify one half, averaged over fresh fees and coins, given $`Z,g,I`$. Its mean squared difference from the old conditional probability vanishes by T182. Thus the response and $`P_g(q_I)`$ agree asymptotically on all old kinds. No responses to the new assignment have been assumed.

### A common way to read those judgments

For any proposed array of single-grade posterior vectors, compute the sum of two nonnegative quantities.

* The squared prediction discrepancy between the old responses and the proposed product predictions, averaged under the old use distribution.
* The distance of the array's empirical laws from the union of the optimizing sets over environments, in any fixed bounded metric for weak convergence, for example bounded Lipschitz distance summed over fields.

Choose a minimizer, or a measurable vanishing-error approximation by a dense grid. The true enlarged array makes the sum tend to zero in probability by T217 and the preceding argument, so the selected array does too.

Pair the selected vector and the enlarged one **at the same address**. Their empirical pair laws lie in a compact space. Any subsequential limit in distribution is supported on the comparisons in steps 1–2. For each old test, the squared prediction discrepancy between these two arrays tends to zero in expectation. Sampling independent pairs from the empirical laws gives just this discrepancy up to a vanishing change from replacing repeated names. These discrepancies are continuous functions of the pair laws. Thus the limiting law is supported on the comparisons retained in step 3. Passing forces the new discrepancy also to tend to zero. Evaluate $`P_l`$ on the selected array at the new addresses. It predicts the conditional probability under $`Y`$ in mean square up to $`o(1)`$. Conditional projection gives the same conclusion for the original file and every intermediate extension.

**Finite access to the policy.** One action per simulated use suffices if independent simulated uses divided by the number of names tend to infinity. In the first loss use the squared difference from that action's numerical coding. Its expectation differs by a constant independent of the proposed array. For each fixed mesh the number of arrays is at most $`C_{\rm mesh}^k`$ since the alphabets are fixed. Bounded concentration and a union bound give uniform convergence at that mesh. The averaged predictions are uniformly continuous under entrywise perturbations, since tuple lengths are bounded. Refine sufficiently slowly, or apply the bound at each fixed tolerance. The observer needs repeated access to the same decision state, with fresh fees and coins. Simulated decisions use no actual outcomes.

## Why failure matters to actual institutions

Suppose a retained pair of designs gives a positive squared discrepancy

```math
                      D_l=E_\Gamma(P_l(q)-P_l(q'))^2 .
```

For the two environments give the same file header. Within that header draw each entry of the public book in [T217](later_markets.md) as an array of independent **pairs** from $`\Gamma_j`$. For the first branch use the first members to generate grades, for the second the second members. If the environments are different, branch according to the true environment, estimated consistently by the encoder. If they are the same, use a hidden fair coin. Other environments receive separate headers and their own optimal books.

The construction of T217 applies to the two marginal books, even conditional on the public paired book in the sense that the transport errors vanish in expectation over that book. In the ideal construction with known environment, on either branch the transmitted entry is uniform and independent of the book. Hence the file does not identify the branch. Yet the old probability predictions coincide almost surely on all sampled lists of distinct positions. The decoder can use either one and reach the asymptotic optimum for each branch. Errors in identifying the environment or transporting to real grades affect bounded expected costs by $`o(1)`$.

Let the shared header have probability $`\beta`$ and conditional branch probabilities $`t,1-t`$, with $`0<t<1`$. Giving the single bit that identifies the branch saves

```math
                         \beta\,t(1-t)\,D_l+o(1)
```

on the new judgment if there are no other changes. Indeed in the ideal model it removes exactly that much conditional variance, and any bounded decision problem's optimal expected value changes by $`o(1)`$ when the joint law is changed by vanishing total variation. Here the joint law needed is only that of the file, header, branch and sampled grades. The whole long strings can be very different.

Even an archivist lacking the branch label can in this construction identify it from the original grades, file and public book up to vanishing error. The disagreement requires positive expected squared distance between paired posterior vectors in at least one field. In the ideal description summing the squared probability losses on the actual grades in that field chooses the right member with probability tending to one by independence and a positive mean separation. An expected $`o(k)`$ changed grades cannot reverse a fixed positive per-item advantage with appreciable probability. Thus the missing bit need not be a mysterious fact about the coding procedure.

### Paying for the file instead

With the linear prefix price of T217, use its priced maximizing sets and retain comparisons **only at equal total rate** if the observer also sees the bill or length. Add the absolute difference between the proposed rate and observed length per item to the decoding criterion, capping this discrepancy at one. Evaluate the proposed rate at the nominated environment and optimize also over it. T217 gives the vanishing gap required for the proof. In the converse the same common book fits both branches at their equal rate up to rounding and the negligible header. If the bill itself is hidden from an observer of policies, the cap version's unfiltered comparison remains sufficient with the priced optimal sets. One cannot simply assume the observer knows how much the policy cost.

**Meaning for common facts.** The comparison tests for a practical ambiguity between two optimal ways of learning, allowing the populations, code conventions and local meanings of grades to differ. It does not require every accurate reasoner to acquire the same internal symbols. A distinction that every retained comparison preserves can be passed on through old judgments alone. A distinction that one comparison erases may be worth buying afresh even from a highly competent school.
