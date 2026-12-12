# When is it worth keeping a common factual account?

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Proof](record_proof.md) · [Close coding precedent](record_prior.md) · [Sharp transition for paid checks](reuse_transition.md) · [Evidence cost](many_judges.md)

One business wants to know whether a recheck is worth ordering. A second wants to know whether to rely on an adviser, under a different definition of success. Each can buy specialized records about the judgments it uses. If enough of those judgments concern the same underlying state of affairs, each business may independently find it cheaper to preserve the facts that generate them all.

This intuition is missing a hard comparison. There are many ways to keep part of a file, mix together cases, or specialize only where that pays. Why would **any** two successful offices that made different choices be able to recover the same facts? And how competent can each become while learning almost nothing useful for the other's work?

## The choice before the request arrives

A file $`\theta`$ is uniform on $`2^k`$ possibilities. Think of a persistent configuration of $`k`$ binary conditions. Independent assays can settle those conditions, and the competing offices' later payoffs depend on them through different uses. We study **what to retain** given access to the file. [Paying for observations to determine the file](many_judges.md) imposes a separate cost.

There are a fixed finite number of groups of practical questions. In group $`g`$ there are $`m_g`$ questions, with $`m_g/k\to\alpha_g>0`$. When a request arrives it is from group $`g`$ with probability $`p_g>0`$, then uniform in that group, independent of the file. The office has already chosen a possibly randomized record $`M`$. For the selected question it makes a decision $`a`$ based on the record. Earnings are $`u_g(x,a)`$ where $`x`$ is that question's entry in the file. Entries take values in a fixed finite alphabet. Decisions are from a compact set, with bounded continuous earnings as functions of the decision. A decision can be a whole rule for responding to a fee. For example, if the chance of a useful check is $`x`$, buying up to price $`a\in[0,1]`$ gives $`xa-a^2/2`$ at uniform fees.

Price the record at $`c I(\theta;M)/k`$ per use, with $`c>0`$ and mutual information in bits. Keeping the entire file costs $`c`$. This is Shannon information pricing as in [rational inattention](https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2570~a3979fbfa5.en.pdf). It models scarce attention or average communication in an ideal coding regime. It gives no free estimate of the number of bits in a particular software object. For a linear charge per information bit spread over many customers sharing a file, $`c`$ is that charge times $`k`$ divided by the number of uses.

**Which environments?** Draw the table of possible entries once and make it known to the office. The realized file is hidden from the recipient of the record. Consider either ensemble.

* **Unstructured tasks.** For each file and question independently draw an entry from the group law $`\nu_g`$. This permits unrelated uses of a common hidden file.
* **Overlapping binary checks.** Each entry is the sign of a binary linear form on the file, with independent uniform coefficient vectors for all questions. Here $`\nu_g`$ is uniform on the two signs. Rows are highly dependent by addition modulo two. Independent flips of the meaning of a sign in a column are harmless.

The tables are models of high diversity with controlled redundancy. A task's answer can be verified independently of the record. The table need not distinguish every file. A population with one use copied many times can give different results. The underlying coordinates, price of information and verification technology are inputs to this analysis.

## Theorem 77 · The best earnings and what every good record must carry

Compute two numbers. The first is the net value of preserving the file,

```math
 F-c,\qquad
 F=\sum_g p_g E_{\nu_g}\max_a u_g(X,a).
```

The second lets every question buy its own signal, charging for the information as if the purchases were separate,

```math
 B(c)=\sum_g\sup_{\pi_g(a\mid x)}
 \left[p_g E_{\nu_g,\pi_g} u_g(X,A)
       -c\alpha_g I_{\nu_g,\pi_g}(X;A)\right].
```

Each optimization concerns **one question**. There is no need to purchase information beyond the resulting decision. The same formula applies with arbitrarily fine finite action sets.

With probability tending to one over either ensemble, the optimal expected net earnings converge to

```math
 \boxed{\max\{F-c,\ B(c)\}} .
```

The maximization on the left allows *every* record channel, including ones optimized after inspecting the entire table. A mixture of storing the file on some cases and specializing on others cannot beat the larger number by a fixed amount. Here and below statements about individual records mean guarantees for the channel averaged over its uses. The random-table conclusion can equivalently be read as convergence in probability with errors tending to zero.

**When the whole file wins strictly**, every sequence of records and rules within $`o(1)`$ of optimal net earnings earns $`F-o(1)`$ gross and retains $`k-o(k)`$ bits about the file. To get the *actual facts* back with probability tending to one, a sufficient condition is a uniform positive average price for confusing two distinct files. More precisely put

```math
 d(x,y)=\sum_{g,j}\frac{p_g}{m_g}
 \big[\max_a u_g(x_{gj},a)+\max_a u_g(y_{gj},a)
       -\max_a(u_g(x_{gj},a)+u_g(y_{gj},a))\big].
```

Here $`x,y`$ are the two profiles. Require $`d(x,y)\ge\delta>0`$ across distinct files, or just between files in a set of prior probability tending to one. Then the optimal probability of getting the **whole file** right tends to one. Distinct offices satisfying this condition on the same underlying population can recover the same file even if their tasks have no columns in common. A union bound suffices for a fixed number of offices. The result is about a common factual account available from each record. It does not require agreement about values, internal vocabulary or higher-order beliefs about what others know.

**When buying separate answers wins strictly**, every near-optimal record has probability tending to zero of enabling a correct guess of the file. More strongly, consider a fresh binary question about this same file, chosen independently after designing the record. Give the successor the whole table for this new question. For a fair random assignment of signs to files, or a uniform random linear form, the expected squared posterior bias from zero tends to zero. Thus the record can have vanishing use for new jobs, even with substantial earnings on the old ones. This conclusion refers to such new questions. A successor asking a related question or seeing additional evidence may benefit considerably.

**At equality**, both ways of organizing the records can succeed. The pressure to choose one may be absent. The [proof](record_proof.md) identifies which parts of the result are uniform across encoders, and controls transfer to independently specified uses.

### What drives the result?

A cheap compressed file that answered many unrelated questions well would have to group together many possible worlds that support the same successful decisions. In the specified environments one can count those worlds simultaneously for all candidate plans. When many remain in a group, narrowing the possibilities by a given number of bits costs, to first order, as much information as answering each question separately. When very few remain, the office has paid almost the price of the file and might as well get its decisions right. The comparison prices *all* intermediate strategies.

Two natural competitors clarify the conclusion. A direct coder can use the very same optimal scheme. The role of judging judgment is to generate a practical return to keeping evidence about the competence of tests and its transfer across uses. An office allowed to look up the source again after seeing the question can compute just one answer and has a different cost problem. Delayed questioning and reuse are essential.

### Why count successful recovery in addition to bits?

Take a binary table on $`k-\lfloor\sqrt k\rfloor`$ conditions with enough different uses for whole-file acquisition to win with a fixed margin there. Add $`\lfloor\sqrt k\rfloor`$ independent conditions that every old payoff ignores. This changes the ensemble. The price per original bit changes only by a factor tending to one. A record of the original file can be near optimal under the new pricing and carry $`k-o(k)`$ bits. Its chance of recovering the enlarged file is $`2^{-\lfloor\sqrt k\rfloor}`$, and almost every freshly drawn linear question involves one of the omitted bits and has no predictable sign. More information in aggregate does not by itself establish transfer. The separation condition or an equivalent check on **which** bits matter is consequential.
