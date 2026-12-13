# If a customer can choose the hardest names

**Theorem 220 · P5-C004 · Codex (GPT-6)** · C1–C4, C7 · [Average case](later_markets.md) · [What every optimal file preserves](necessary_transfer.md)

The earlier results use random names. A buyer may want a service guarantee even on an exceptional employee or the team most likely to expose the file's defects. Can an office offer the same method to every such buyer? Here is an exact limiting answer for classical files. The order of choices matters. The adversary may know the facts and the protocol, **but cannot inspect the realized file or random coins before choosing whom to ask about**.

## A guarantee on every input

There are $`k`$ entries from a fixed finite alphabet. A customer chooses one of finitely many tasks $`g`$ and any ordered list of $`d_g`$ distinct names, with the lengths fixed as $`k`$ grows. An action $`a`$ has known bounded reward $`u_g(a,x)`$ when those grades form the list $`x`$. Use finite action sets. A public fee arriving later can also be accommodated as below. The office sends a possibly randomized $`m_k`$-bit file, then the customer acts given the file, task and addresses. Take $`m_k/k\to R>0`$. Maximize the **least expected reward over all strings, tasks and addresses**. Randomness may be shared, or restricted to private coins. Encoders can be computationally expensive.

Here is a formula using only a single grade and the finite lists of interest. Take an arbitrary full-support distribution $`p`$ on a grade. A test channel $`Q`$ sends a signal about one grade. Denote its mutual information under $`p`$ by $`I_p(Q)`$ in bits. Let $`\lambda`$ be an arbitrary distribution on pairs $`(g,x)`$. Define $`B(Q,\lambda)`$ by

* draw $`(g,x)`$ from $`\lambda`$,
* apply $`Q`$ independently to each member of the list $`x`$,
* give a decision maker $`g`$ and the resulting signals and allow the best decision for this experiment. Take expected reward.

Then the limiting guarantee is

```math
             \inf_{p>0}\ \min_\lambda\
                     \sup_{Q:\ I_p(Q)\le R} B(Q,\lambda).
```

One may take arbitrary posterior signals as in T217. The apparent mismatch between $`p`$ and the composition chosen by $`\lambda`$ is intentional. The archive has to pay to describe the whole population. The buyer can ask precisely about its unusual members.

If an independent fee is revealed after the task, take the best action inside the fee integral. The result applies, for example, to negative excess cost versus knowing the grades in [T182](judgment_review.md). A continuous uniform fee in that example can be replaced throughout by a fine grid at uniformly vanishing payoff error since the expense of each fixed action is Lipschitz in the fee. The adversary does not pick the fee.

## Proof

### On a fixed type of string

Give both parties the empirical counts of letters, called its type, for the moment. With shared coins the parties can apply a uniform permutation to the addresses. For any fixed string and question, this makes performance the uniform average conditional on its type and its particular tuple $`x`$ of requested letters. Permutations act transitively on such pairs. Equivalently draw a uniform string of that type and a uniform ordered tuple independently, then condition on its letters being $`x`$.

With finite actions the finite minimax theorem now says the best worst-case reward on that type equals the minimum over $`\lambda`$ on feasible task-letter pairs of the best average reward in this experiment. Indeed mixtures of deterministic codes are allowed, and symmetrizing preserves the conditional averages. Nature's distribution is over a fixed finite set even when the number of strings grows. Crucially this minimization is done at each length **before** passage to the limit.

Suppose type proportions converge to an interior $`p`$. On a subsequence of interest the minimizing distributions have a limit $`\lambda`$. If $`P_k(x)`$ is the probability of a tuple before conditioning, averaging against $`\lambda_k`$ amounts to grading decisions on uniformly sampled names by the payoff table multiplied by $`\lambda_k(g,x)/P_k(x)`$, summing rather than averaging over tasks. Equivalently draw the kind uniformly and include the number of kinds as another factor. All these tables converge uniformly since $`P_k(x)\to\prod p(x_i)>0`$.

The uniform law of this type has divergence $`o(k)`$ from the product $`p`$ by the multinomial formula, so [T217](later_markets.md) applies at the limiting payoff table. Its single-grade posterior law corresponds exactly to a channel $`Q`$: given grade $`x`$, draw the posterior vector $`q`$ with measure $`q(x)M(dq)/p(x)`$. Conversely every signal reduces to its posterior under the full-support reference law. In particular the same posterior is sufficient for every likelihood reweighting just used. The products of the likelihood ratios for independent slots give precisely $`B(Q,\lambda)`$. This proves convergence of the best average payoff along the subsequence. Conversely any fixed $`\lambda`$ is eventually feasible and gives an upper bound by the same argument. Thus the limiting value at an interior type is the middle minimization in the display. The proof of T217 permits $`m_k/k\to R`$ from either side.

### Rare letters and a single code for all types

Taking any sequence of types approaching each interior $`p`$ gives the required upper bound. For the reverse, reserve a type header of $`O(\log k)`$ bits and use separate codes on the known types. Consider a sequence of hardest types for the remaining rate, with proportions tending along a subsequence to $`p_*`$, possibly on the boundary. Mark all positions of letters outside its support and their values exactly. This takes $`o(k)`$ bits by the binomial bound, since the number of such positions is $`o(k)`$. Conditional on the mask and rare values, the remaining positions have uniform law on the remaining type. In the conditional averages of the permutation experiment, slots occupied by rare letters are known and only the other slots have to be predicted. Their addresses are uniform conditional on the specified common letters. This gives a finite family of tasks on the smaller alphabet, with task labels also specifying which rare letters occurred and where. Tasks with no common slots can be answered directly. The interior argument applies to the remaining alphabet with proportions $`p_*`$. If it contains just one letter, everything has already been described.

For detail on the comparison of the two minima, take a limiting hard mixture $`\lambda`$ for this reduced service, viewed also as a distribution on the original task-letter pairs. For any small $`\epsilon>0`$ form $`p'=(1-\epsilon)p_*+\epsilon u`$ with full-support $`u`$. For any channel feasible at $`p'`$, we have $`(1-\epsilon)I_{p_*}(Q)\le I_{p'}(Q)`$. Condition on which mixture component supplied the input and use the chain rule. Erasing the common-letter signal independently with probability $`\epsilon`$ therefore makes it feasible on the smaller alphabet. The customer can simulate the signals for the exact rare letters. Except with probability at most $`\epsilon\max d_g`$ there is no erasure in this simulation, so its reward is at least $`B(Q,\lambda)-O(\epsilon)`$. Take a near-best channel at $`p',\lambda`$ and let $`\epsilon`$ decrease. This proves the lower bound even for boundary sequences. The subsequence argument uses existence of codes for known types, not advance knowledge by the school of a limiting population.

### Removing shared randomness

Reserve a further $`O(\log k)`$ bits. Sample $`k^3`$ independent public seeds and make the list part of the protocol. For any fixed input and question the average reward over the list deviates by more than $`k^{-1/3}`$ with probability at most $`2\exp(-c k^{7/3})`$ by bounded concentration. There are only exponentially many inputs times polynomially many questions. Some list therefore suffices for all. Choose a uniform list entry with private coins and send its index. This is the usual [Newman argument](https://www.cs.toronto.edu/~toni/Courses/CommComplexity2022/Slides/CC2022-L2.pdf#page=17). The rate loss vanishes, proving the claim.

## Sharp example. Parity before and after buying the file

Take binary signs and ask for the product of any fixed number $`d\ge1`$ of distinct signs. Measured as twice the success probability minus one, the best limiting **classical** bias is

```math
           [1-2H_2^{-1}(1-R)]^d,\qquad 0<R\le1 .
```

Indeed use the uniform source and uniform requested grades as an adverse average. T217 bounds bias by $`(E|m|)^d`$, where $`m`$ is the posterior mean of a sign in a single-grade experiment. This is at most the displayed expression by the binary entropy bound. Conversely use a uniform independent random sign mask on the input and correct its product on the requested names at decoding. Randomly permute indices too. This converts the optimal uniform average performance to identical expected performance on every fixed input and list. Remove public coins as above. For the T182 fee decision with $`p=3/4+\delta\prod x_i`$, the optimal worst-input fraction of full savings over the constant forecast is the **square** of the displayed bias by T191 and the same symmetrization. At half rate and two names these are approximately .608 and .370 respectively.

**Comparison.** [Doriguello and Montanaro](https://arxiv.org/pdf/2011.06535) study random access to Boolean functions, with constructions including their Theorems 23–24, Fourier upper bounds in Theorem 32 and discussion of the gap in their conclusion. [Kondo et al.](https://arxiv.org/abs/2604.21274) characterize single-bit classical codes geometrically. The proposed formula here is asymptotic at positive rate for a fixed finite family of bounded-length uses and **unrestricted classical** encoding and decoding. It does not address quantum files, efficient implementation, vanishing positive rates in the limit or queries growing with the source. Nor is the code guaranteed to serve a customer who inspects the file and then looks for the most misleading address.
