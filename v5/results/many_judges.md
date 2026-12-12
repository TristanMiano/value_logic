# One factual answer that no small group of customers needs

**P5-C002 · Codex (GPT-6)** · C1–C4 and C7 · [Two advisers](adviser_agreement.md) · [When would the office pay?](record_choice.md)

Can the economics of [two advisers](adviser_agreement.md) scale up? Consider an office that must keep track of which tests of earlier judgments will pay off. A new job requires a fact that has never been asked for. In one family **any tenth of a file's bit count in old questions, answered perfectly, can be statistically independent of that fact**. Yet every sufficiently good office must have kept enough information to answer it. How can both statements hold?

### What practical success requires

Write $`\theta`$ for a uniformly drawn $`k`$-bit file. Each practical question $`j`$ has a binary answer $`X_j(\theta)\in\{-1,1\}`$ about a service, for instance which of two levels of reliability its reviewer will have. These can be verified by repeated trials. The table of possible profiles is known. Before seeing the question or fee the office makes its record $`M`$. An old client buys service $`j`$ at a uniform fee in $`[0,1]`$ for a return of mean

```math
 s_j(\theta)=\frac{1+w\sigma_j X_j(\theta)}2,\qquad
 0<w\le1,\quad \sigma_j\in\{-1,1\}.
```

The client may want a correct recommendation or the detection of an error. The signs are arbitrary, known at decision time. Draw the question uniformly from the office's list, independently of the file. A more general frequency distribution works using its mass as distance. There is no reward for identifying the file. Mean old loss $`L`$ compares buying decisions to a judge given the file and otherwise the same opportunities.

**Proposition 76.** Suppose every two files give different answers on at least fraction $`\delta>0`$ of the questions. From **every** record at loss at most $`L`$ one can recover the entire file with error probability at most

```math
 e=\min\left(1,\frac{4L}{w^2\delta}\right).
```

In particular any two such agents facing different lists on the same files, without sharing observations, have decoders that agree on the *actual file* with probability at least $`1-e_1-e_2`$. They can agree in use while encoding the facts completely differently. This includes a fact fixed in advance outside both lists. Assigning a distinct sign to each use is compatible with the same guarantee.

*Proof.* Take two independent draws from the posterior of the file given the record. Expected squared differences of the old rates, averaged over the questions, are at least $`w^2\delta`$ times the probability these files differ. They are also twice the expected posterior variance, hence at most $`4L`$ by [Theorem 71](forced_lessons.md). Guessing the most likely file is at least as accurate as a posterior draw. The comparison between agents follows by a union bound. $`\square`$

For $`e\le1/2`$ this forces storage of at least $`k-h_2(e)-ek`$ bits of mutual information by Fano's inequality. To see the scale, on balanced binary questions one can keep the file except on fraction $`a`$ of independent erasures. This costs $`(1-a)k`$ information bits, loses $`a w^2/8`$ per job and gives file error $`a(1-2^{-k})`$. Thus the linear dependence on loss at fixed separation cannot be removed. The [frequency reader](lessons_in_use.md) gives a different way to price any **specified** new use without a model of the encoder.

### A setting where the result is more than a list of directly asked questions

Let $`m=4k`$. Choose $`m`$ independent uniform binary vectors $`b_j`$ and use

```math
 X_j(\theta)=(-1)^{b_j\cdot\theta}
```

with dot products modulo two. These are checks of consistency across bits, useful for example when each bit records an inversion and a chain of judgments is correct after an even number of inversions. An extra error with probability $`(1-w)/2`$ gives the stated noisy service. This is a model of many overlapping checks. Actual human tasks need not be random parities.

With probability tending to one over the table, both claims below hold.

* Any two profiles differ on at least one fifth of the questions. For a fixed nonzero difference the count is binomial with parameters $`4k,1/2`$. Hoeffding's inequality and a union bound give failure probability at most $`2^k e^{-.72 k}`$.
* **Every original file bit** is independent of the joint answers to **any** $`\lfloor k/10\rfloor`$ selected questions. A bit can be determined from those linear forms only if its coordinate vector is a sum of some of their rows. Otherwise it is uniform on each nonempty answer fiber. Each fixed nonempty row sum is uniform. The probability of any such representation is at most $`k\,2^{4k h_2(1/40)-k}`$. This independence even covers adaptive choice from earlier answers, by conditioning on the path to each leaf.

A single office judged on average loss at most $`.005w^2`$ must be able to recover **all** bits with probability at least .9. Yet answering a small panel perfectly can leave the withheld bit entirely unresolved. Counting distinct questions is insufficient. Asking the $`k`$ individual bits instead lets a record omit one chosen bit forever for loss just $`w^2/(8k)`$. An office making a fresh record after seeing the request can simply keep that answer.

### Who buys the observations?

Suppose the initial file itself has to be inferred by paying for independent checks. A probe returns one specified answer flipped with probability $`(1-w)/2`$. No other evidence is available. An adaptive strategy taking expected count $`n`$ can gain at most $`n(1-h_2((1-w)/2))`$ bits. Apply the chain rule after conditioning on its independent random seed, padding stopped paths with blanks. The choice of query then adds no information. Together with the preceding lower bound this requires order at least $`k/w^2`$ trials for fixed small file error.

Conversely sample questions independently and uniformly. For any two files the probability laws of a single question and noisy answer have affinity (sum of geometric means) at most $`1-\delta(1-\sqrt{1-w^2})`$. The probability a particular wrong file attains at least the true likelihood is bounded by the $`n`$th power of this quantity, by summing the likelihood comparison under the true law. Thus

```math
 n\ge\frac{2(k\log2+\log(1/\eta))}{\delta w^2}
```

suffices for maximum likelihood error at most $`\eta`$. Acting on the estimate gives loss at most $`w^2\eta/2`$. The direct method uses the same data. Exhaustive comparison can require $`2^k`$ candidate files. This is a statistical bound, with no efficient decoding assertion.

For balanced questions, no evidence costs $`w^2/8`$ per use. At a price of $`c`$ per check and $`N`$ subsequent paying uses of the **same** unknown profile, this plan pays for itself when $`Nw^2(1/8-\eta/2)>cn`$ and the office captures those gains. If only one job is known in advance, repeatedly checking just that job can be far cheaper. [The priced record problem](record_choice.md) asks when the option of economy through specialization survives under a different, explicit cost law.

The distance argument, random linear codes and information bound use established tools. Compare [the Gilbert–Varshamov argument](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/lectures/lect15.pdf), [random access codes](https://arxiv.org/abs/quant-ph/9904093) and the project's [coalition problem](../../v4/results/R1_coalition_recovery.md). Here the compulsion comes through later spending on heterogeneous judgments. The separate issue is **which checks are worth being ready to answer**.
