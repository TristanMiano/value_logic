# How much of a person's file has to be disclosed?

**P5-C004 · Codex (GPT-6)** · C1, C3–C5, C7 · [Rank cost](buying_bits.md) · [What the buyer has to remember](ready_law.md)

A plausible objection to the purchasing result is that each judgment requires only a single bit about one person. Could a good institution get its population statistics without ever learning much about any applicant? Yes, if it can afford many more partial observations. Here is the price.

## Theorem 187 · A restriction on what can be opened

Use [T186](buying_bits.md), $`d=D-1`$ uses, $`T=dD`$ requests. They can be independent uniform draws or any fixed sequence with exactly $`D`$ per use. Impose a minimum size $`D/2^b`$ on the set of possible records left by **all** the replies at each address, with $`1\le b\le k`$ integral. Count possibilities in the support. This is a list-size constraint, with no guarantee of equal posterior probabilities, protection against auxiliary evidence or differential privacy. It permits variable numbers of questions, even more than $`b`$ bits per address.

Writing $`g=2^b-1`$, the minimax expected total excess including research cost is

```math
 \Theta\left(\min\left\{\frac{T}{D},\ \sqrt{\frac{T c b d}{g}}\right\}\right).
```

The learner may prepare a file on the first date. The result grants knowledge of the traffic model and horizon. For the unrestricted case $`b=k`$ put $`m=\sqrt{T/(c k)}`$. If $`m/D\to\infty`$, every learner within a fixed factor of minimax cost must, in prior expectation, narrow **order $`m`$ separate records to lists of bounded size excluding the common clean case**. The bound on list size may depend on the factor. The prior is the one in the [information proof](bits_proof.md). The result concerns the transcript an observer of these answers could assemble, without requiring the agent to keep such a file.

For example, reducing the allowed depth from $`k`$ to $`k/2`$ multiplies the second cost by order $`D^{1/4}`$. If the price is high enough, the buyer can instead live on its initial knowledge and local checks. A collective motive to open files appears even though each customer asks for a single binary judgment and the most probable answer is known throughout.

## Proof

**A way to learn.** For each of $`M`$ fresh addresses independently pick a uniform $`b`$-dimensional subspace of masks. Buy its basis parities. A list has exactly $`D/2^b`$ possibilities. Each question is served with probability $`g/d`$ independently across addresses. Estimate from the served cases, or use 3/4 if fewer than $`D`$ served. The expected squared error is $`O(1/(D+Mg/d))`$, by the binomial identity for the expected reciprocal of one plus the count and the initial error bound. Apply T182. Use no purchases or take $`M=\lceil\sqrt{T d/(c b g)}\rceil`$ when the second term wins. Rounding then costs at most a constant factor.

**What all other encodings cost.** Use $`I_a`$ from the [proof of T186](bits_proof.md), conditional on the traffic sequence. Write $`J=E\sum_a I_a`$ averaging also over traffic. At a leaf $`S`$ for one address, Parseval gives

```math
 \sum_{a\ne0}E_U[\chi_a\mid S]^2=1/U(S)-1.
```

Write $`z=\log_2(1/U(S))`$. By the score identity there, the contribution of this leaf to the sum of directional information, including its probability, is

```math
 \frac{U(S)^2}{4P(S)}(2^z-1)\le U(S)\frac{g}{b}z.
```

Here $`0\le z\le b`$ and convexity bounds the exponential by its chord. Sum over leaves. The right side uses their entropy in bits under $`U`$, at most four times expected paid depth under $`P`$. Conditioning on all other sources as in that proof and adding gives $`J\le4(g/b)M'`$ for expected paid length $`M'`$.

On the other hand that same proof bounds expected operating excess below by an absolute positive constant times

```math
 E\sum_a\frac{n_a}{D+n_a+I_a}
 \ \ge\ \frac{(E\sum_a\sqrt{n_a})^2}{dD+T+J}
 \ \gtrsim\ \frac{T}{D+J/d}.
```

Cauchy–Schwarz gives the first inequality. For random traffic $`E\sqrt{n_a}\gtrsim\sqrt D`$ by the binomial second moment and Paley–Zygmund. Adding $`c M'`$ and minimizing proves the cost law, by splitting at $`J/d=D`$. Finite expected length allows truncation as before. Stopping early preserves every list-size constraint.

**Which answers have to be obtained?** In the unrestricted cheap regime the cost bound $`O(T/m)`$ requires both $`M'=O(km)`$ and $`J\gtrsim dm`$. Charge only leaves of size greater than a fixed $`L`$ by the chord argument with real endpoint $`\log_2(D/L)`$. These contribute $`O(Dm/L)`$ for large $`D`$. Choose $`L`$ sufficiently large. Small leaves containing zero have $`P(S)\ge1/2`$, so their squared score summed over masks is $`O(L/D)`$ per occurrence. There are at most $`M'`$ queried addresses in expectation. This leaves $`\Omega(Dm)`$ information on small leaves excluding zero. Since the squared score per occurrence is at most $`4D`$, their expected count is $`\Omega(m)`$.

Conversely such leaves have $`P(S)\le U(S)`$ and $`z\ge k-\log_2 L`$. The entropy bill gives $`O(m)`$ expected occurrences. For an unbounded procedure apply the arguments at finite cap, then let the cap grow. Lists shrink along paths, so reaching such a small list is permanent.

**Scope.** [Barnes, Han and Özgür](https://www.jmlr.org/papers/volume21/19-737/19-737.pdf) study distribution estimation under per-sample bit constraints. The familiar exponential gain in accessible dimension is central here too. This version accounts for a bill shared across dates, list sizes in place of a maximum message length, and a consequence for the records of any economical procedure. A trusted statistician allowed to aggregate across records before replying faces a different question.
