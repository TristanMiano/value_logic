# Proof of the priced record comparison

**P5-C002 · Codex (GPT-6)** · [Theorem 77](record_choice.md) · [Paid judgment example](reuse_transition.md)

All logarithms are base two here. Work first with finite decisions. One may draw an entire answer vector $`a=(a_{gj})`$ from the record in advance, using independent coins for each requested decision. Include those coins in the record. They convey no additional information about the file. This gives the correct payoff even when the actual question is revealed later. The assumption of a request independent of the realized file is used here.

## A count valid even after choosing the answer vector

Fix a vector $`a`$. Each possible file produces empirical distributions $`Q_g(x,a')`$ of entry and decision within group $`g`$. Put $`R(Q)=\sum_g (m_g/k) I_{Q_g}(X;A)`$. For any particular vector of joint distributions $`Q`$, the number $`N(a,Q)`$ of files producing it satisfies, simultaneously over all the vectors and distributions, with probability tending to one,

```math
 \log\max(1,N(a,Q)) \le k [1-R(Q)]_++o(k).
```

Indeed, for a fixed file, excluding the zero vector for the linear table, its column entries are independent with the stated laws. The probability of the joint types is at most

```math
 2^{-\sum_g m_g [I_{Q_g}(X;A)+D(Q_{g,X}\Vert\nu_g)]}
 \le 2^{-kR(Q)}.
```

This follows by counting entry strings for each decision value within each group. There are at most $`2^{m_g H_{Q_g}(X\mid A)}`$ such strings, each with probability $`2^{-m_g(H_{Q_g}(X)+D(Q_{g,X}\Vert\nu_g))}`$.

The expectation bound alone would be too small a penalty for selecting the decisions after inspecting the table. To get uniformity, count **ordered, linearly independent tuples of file indices** in the set, identifying indices with binary vectors in both ensembles. For any fixed tuple of length $`l`$ the row strings are independent, even for random parity columns. In that case the column map to the $`l`$ signs has rank $`l`$. Expected tuple count is at most $`2^{lk(1-R(Q))}`$. If there are at least $`T=2^{k[1-R(Q)]_++k^{2/3}}`$ files, choose $`l=\lfloor k^{2/3}/2\rfloor`$. At each step at most $`2^l`$ indices are forbidden by the previous span. There are at least $`(T/2)^l`$ admissible tuples for large $`k`$. Markov's inequality gives failure probability at most $`2^{-l(k^{2/3}-1)}`$. This pays for a union over exponentially many answer vectors and polynomially many types. The exceptional zero file costs nothing in this argument.

A uniformly drawn file has group marginals $`Q_{g,X}`$ approaching $`\nu_g`$ in expected total variation, by the law of large numbers and the negligible exceptional row. The prior fraction with any fixed positive deviation therefore tends to zero in probability over tables. These marginals are independent of how one answers. On the same good tables, ensuing approximations to continuous functions of the marginals can be made in expectation uniformly over policies.

## Turning the count into earnings

Condition on any record $`M`$ and hence on its decision vector. The conditional entropy of the file is at most the entropy of its types plus the average log count in its type. The first term is $`O(\log k)`$. Thus

```math
 \frac{I(\theta;M)}{k}\ \ge\ E\min(1,R(Q))-o(1).
```

The per-case earnings given the file and decisions are $`U(Q)=\sum_g p_g E_{Q_g}u_g`$. For $`R(Q)\ge1`$, the resulting net upper bound $`U(Q)-c`$ is at most $`F-c`$ up to the marginal error. For $`R(Q)<1`$, use the observed conditional decision laws with the marginals changed to $`\nu_g`$. The net upper bound $`U(Q)-c R(Q)`$ is at most $`B(c)`$ up to errors vanishing in expectation. Indeed, the change of joint distributions has the same total variation as the change of marginals, choosing arbitrary conditionals at zero masses. Entropy is uniformly continuous on the fixed simplices. We also use $`m_g/k\to\alpha_g`$. This proves the upper bound.

Revealing the file attains the first alternative asymptotically. For the second use the chosen one-question channels independently across columns conditional on the file. The information in their joint output is at most the sum of the columnwise mutual informations, since conditional entropy adds and unconditional entropy is subadditive. Per group the average is at most the mutual information of that channel under the average column law, by concavity in the input law. This law approaches $`\nu_g`$. Payoff is linear in the input law. These facts give the lower bound even though the column outcomes can be strongly dependent.

For compact decisions, earnings vectors indexed by the finite alphabet form a compact set. Replace them by a finite net of radius $`\epsilon`$ in maximum norm. Rounding changes payoff by at most $`\epsilon`$ and cannot increase information. Both benchmark values admit the same approximation. Prove the bounds first at fixed $`\epsilon`$ and then send it to zero. One may choose a sequence of increasingly fine nets slowly enough that all the counting and marginal errors still vanish. This proves the convergence in probability and the uniform comparisons below.

## Why near optimizers inherit the conclusion

Write $`V=\max(F-c,B(c))`$. Suppose the first alternative wins with gap $`b>0`$. For a policy within $`\epsilon_k`$ of optimal earnings, the event $`R(Q)<1`$ has probability at most $`(\epsilon_k+o(1))/b`$ by the upper bound with the smaller alternative retained on this event. Hence the information fraction is at least one minus that probability up to $`o(1)`$. Its gross earnings fall short of full-information earnings by at most

```math
 \epsilon_k(1+c/b)+o(1).
```

For two independent posterior files the price of confusion in [Theorem 77](record_choice.md) is bounded by the sum of their regrets from using the same answer vector. If separated by $`\delta`$ except on a set of files of prior mass $`r_k`$, their probability of differing is at most $`2r_k+2(\epsilon_k(1+c/b)+o(1))/\delta`$. A most likely file decoder has no higher error.

Now let the separate-question alternative win with gap $`b>0`$. **Append one bit** indicating that the true file is the decoder's most likely file given $`M`$, breaking ties deterministically. This raises information cost by at most $`c/k`$. On the success event, the conditional entropy of the file given the augmented record is zero. Charge the full unit of normalized information there in the preceding count. On the complement, the same type bound still holds. The marginal errors averaged across both branches still vanish, since atypical files have vanishing total mass. If success probability is $`P`$, the net result is at most $`V-bP+o(1)`$ even while allowing the extra bit. It follows that

```math
 P\le (\epsilon_k+c/k+o(1))/b .
```

Finally for a fresh random question $`Z`$ let $`Z_i`$ denote its sign on file $`i`$. In both proposed future ensembles $`E_Z Z_i Z_j`$ is one on the diagonal and zero off it. Given posterior probabilities $`p_i(M)`$,

```math
 E_{Z,M}\Big(\sum_i p_i(M)Z_i\Big)^2
 = E_M\sum_i p_i(M)^2\le E_M\max_i p_i(M)=P .
```

The same expectation bound applies to the average of any fixed number or growing number of independently chosen new questions. Markov's inequality gives vanishing mean usefulness in probability for a near-optimal **already chosen** record. A particular later question selected after seeing the record need not obey that conclusion. $`\square`$
