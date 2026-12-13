# A file for customers whose questions have not yet been chosen

**Theorem 217 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Binary starting point](future_tests.md) · [Exactly what must carry over](necessary_transfer.md)

A school has many grades, possibly several grades of success rather than pass or fail. A customer may care about a randomly selected pair of workers who can cover each other's weaknesses. Another wants a majority on an interview panel. A third cares about the cost of overruling a particular kind of recommendation. The school can keep **one** archive before knowing the use. Why should evaluating the archive be any easier than searching through every possible way to describe a whole population?

The following reduction works without independent random reversals of the questions, without equally frequent grades, and even when the original grades are dependent. In the limit, design **one experiment on a single grade in each field**, and evaluate future uses as if they read independent results of those experiments. The same design is reused when a question takes several grades from one field. This is a characterization of attainable value. How much of such a description every good archive must make available is a [separate assertion](necessary_transfer.md).

## Model

There are $`k`$ items in a fixed number of fields with fractions tending to $`\pi_j>0`$. Each field has a fixed finite alphabet of actual grades. A hidden environment $`s`$ has finitely many possibilities, each of positive probability. Given $`s`$, let $`P_{k,s}`$ be the law of the grades $`X`$. Suppose for full-support distributions $`p_{js}`$,

```math
 D_{\rm bits}\left(P_{k,s}\ \middle\|\ \prod_j p_{js}^{\otimes k_j}\right)=o(k).
```

The profiles of proportions are distinct across environments. The grade law may be the product itself, uniform given exact grade counts at the specified proportions up to rounding, or subject to additional restrictions losing sublinear entropy. For instance a sublinear number of independent parity equations on otherwise fair grades is allowed. A large common shock can change all the proportions. Strong remaining dependence within a regime that removes a positive rate of information is outside this statement.

The school sees $`X`$ and knows the model. It can keep an arbitrary possibly randomized file, with public randomness independent of the cases. All information available at use time counts. Later a customer draws independently one of finitely many kinds of question. A kind specifies an ordered list of fields of bounded length and a bounded payoff table on their grades and a finite set of acts. It samples names uniformly without replacement within each field, independently across fields. The customer can take the best action given the addresses and file. Neither side needs to be told $`s`$. As in [T191](future_tests.md), computation is free and no bit describing the grades can be passed through a free choice of which message to send.

For a kind $`g`$, let $`U_g(Q)`$ be its best expected reward under a distribution $`Q`$ of the sampled grades. It is continuous. The same argument allows a further independent draw such as a verification price known before acting, averaging the maximum over it. This includes [charging for checking a judgment](judgment_review.md), which will be important for the inverse. Payoffs depend on the selected grades and the kind, not separately on the hidden environment or on arbitrary names.

## The formula

In environment $`s`$ let $`M_j`$ be any law on probability vectors $`q`$ over grades in field $`j`$, with $`E_{M_j}q=p_{js}`$. Think of seeing a letter such as "good" on a record. Its meaning is a posterior distribution on the original grades. $`M_j`$ tells us how often each meaning occurs. Define

```math
 \begin{aligned}
 r_s(M)&=\sum_j\pi_j[H(p_{js})-E_{M_j} H(q)],\\
 v(M)&=E_g E_{q_i\sim M_{j_i}\ {\rm independently}}
              U_g\left(\bigotimes_i q_i\right).
 \end{aligned}
```

Entropy is in bits. The first quantity is the average information revealed about one grade, including the field weights.

* With a fixed cap $`\lfloor kR\rfloor`$ bits, $`R>0`$, the limiting best expected reward is $`E_s\max_{r_s(M)\le R}v(M)`$.
* With price $`c/k`$ per bit, $`c>0`$, and a prefix code, the best limiting net reward is $`E_s\max_M [v(M)-c r_s(M)]`$. This covers adaptive binary replies whose complete transcript obeys the prefix bound at fixed public coins.
* Every optimal policy sequence has the following property. Reveal the environment and read a random number of additional grades as in [T191](future_tests.md), tending in probability to infinity but capped by $`o(k)`$. For this assertion take the number uniform from zero through a diverging sublinear bound. Let $`q_i`$ now be each grade's posterior vector given this enlarged file. The empirical laws of those vectors by field approach the optimizing set at the realized environment in probability, in weak topology. The price version also forces actual length divided by $`k`$ to approach $`r_s`$ at these empirical laws. Giving any additional $`o(k)`$ bits before the random readings does not alter the conclusions. Optimal here means that the difference from optimal value vanishes.

At exactly zero bits the environment is generally unknown. The first formula need not apply. The distinction between zero and a positive rate tending to zero can be the entire value of knowing which population supplied the record.

## Proof of the converse

**Typical files.** In each environment the empirical proportions converge in probability to the specified profile. Under the product model, deviations of any fixed positive size have exponentially small probability by bounded-variable concentration. Reducing divergence to the two outcomes of such an event forces its actual probability to vanish. Also the surprise $`-k^{-1}\log_2 P_{k,s}(X)`$ converges in mean absolute error to $`\sum_j\pi_j H(p_{js})`$. This holds for the negative log product probability by the empirical proportions. The log likelihood ratio has expected absolute value $`o(k)`$ since its expectation is $`o(k)`$ and its negative part has bounded expectation by $`x\log(1/x)\le1/e`$ on $`[0,1]`$.

Give a decoder the enlarged file $`Y`$ including the true environment. Condition on public coins and extra addresses. For each realized message the divergence of its posterior from the original conditional grade law is at most minus the log probability of that message, since each input sends it with probability at most one. The latter surprise is at most the original bit length plus $`o(k)`$ with probability tending to one. For example, reserve fixed sublinear space for the additional readings and other free bits. Messages of probability below $`2^{-\mathrm{length}-\sqrt k}`$ including that space have total probability at most $`2^{-\sqrt k}`$ by Kraft's inequality. This also covers the fixed cap using its full length. Conditional expectation of the original surprise still has vanishing normalized mean absolute error. Subtract the divergence to lower bound the joint posterior entropy and use entropy subadditivity. Thus for the empirical laws $`M(Y)`$,

```math
                r_s(M(Y))\le\mathrm{length}/k+o_P(1).
```

Here and below the rate expression extends continuously to laws with approximate means. Those means approach $`p_{js}`$ by conditional expectation of empirical proportions.

**Why questions with several names behave simply.** The marginal-entropy argument of T191 applies to finite alphabets, with the initial entropy at most the log of the largest alphabet size. On average the joint posterior on a fresh tuple given $`Y`$ differs from the product of its marginals by vanishing total variation. Sampling with replacement within fields instead changes vanishing probability. Hence expected best reward given $`Y`$ is $`E v(M(Y))+o(1)`$. A customer with less information cannot do better.

All the probability-law spaces here are compact in weak topology, and the functions are continuous by the fixed bounded test size and continuity of entropy and the reward. Apply the cap or subtract the bill and maximize separately within each environment. In the price case the negative part of length per item minus the proposed rate is bounded and vanishes in mean, so excessive lengths cannot help. Equality forces distance to the optimizing set to vanish by compactness and forces the billing gap to vanish in mean. The extra reward available from enlargement must vanish as well. This proves the converse and the optimality restrictions.

## Construction. Why one can sell this much information at this price

We include details because the same device will give **identical files** for different possible sources of useful information.

**Transport on average grades.** If a distribution $`P`$ has divergence $`o(k)`$ from a product distribution, there is a coupling between them with expected fraction of differing coordinates $`o(1)`$. Sample positions successively. Given the joint past couple the next conditional of $`P`$ to the next independent product marginal with the least possible disagreement, which equals their total variation. Use Pinsker, Cauchy–Schwarz and the chain rule to sum the error. Two distributions close to the same product in this sense can therefore be coupled to each other by sampling conditionally on a shared middle vector. No whole-string agreement is assumed.

**A book of posterior vectors.** For an optimizer take $`N`$ entries, each an array of $`k`$ independent posterior vectors with the designated laws by field. Entries are drawn independently, and the book is public. In a trial generative description choose the entry uniformly and draw each grade independently from its vector there. The generated grade law $`Q`$ given the book has expected divergence $`o(k)`$ from the product $`P_0`$ whenever $`\log_2 N\ge k r_s(M)-o(k)`$.

Indeed write $`Q_i`$ for the product at entry $`i`$. By symmetry evaluate the log ratio at a sample from the first entry, then use Jensen over the other entries, whose mean law is $`P_0`$. This gives

```math
 E D_{\rm bits}(Q\|P_0)
 \le E\log_2(1+2^{\imath-\log_2 N})
 \le 1+ E(\imath-\log_2 N)_+,\qquad
 \imath=\log_2[Q_1(X)/P_0(X)] .
```

Under this generative description the last information density is a sum of independent variables with mean $`k r_s(M)+o(k)`$ in total and variance $`O(k)`$. The finite alphabets, full support of the base law and boundedness of $`x\log^2 x`$ on $`[0,1]`$ suffice. This proves the bound, including at the boundary rate itself.

**Actual encoder.** For known $`s`$ take the true grades, draw coupled generated grades by the transport just proved conditional on the book, and finally draw the entry conditional on those generated grades according to the trial law. Then the index really is uniform given the book, and given it the generated grades really are independent with the stated posteriors. A fresh bounded tuple from the true grades differs on average with vanishing probability. The calculation of $`v(M)`$ follows by averaging over the random book. With an unknown environment use the empirical proportions to identify it first. The error probability vanishes, so coupling to the preceding procedure changes bounded rewards by $`o(1)`$. Use any fixed convention on impossible inputs to a selected branch. In the priced version the finite list of lengths can all be taken $`O(k)`$.

A fixed-length environment header takes only a constant number of bits. In the cap model use the remaining bits for a uniform index of power-of-two book size. In the price model use $`\lceil k r_s(M)\rceil`$ index bits. The index length is determined by the header. These attain the formulas. The same argument explains why a sublinear number of extra bits can select between large-scale interpretations without paying for a higher rate of detail within each one.

### Scientific position

[Weissman and Ordentlich](https://web.stanford.edu/~tsachy/pdf_files/The%20empirical%20distribution%20of%20rate-constrained%20source%20codes.pdf) study the empirical implications of good source codes. [Le Treust and Tomala](https://arxiv.org/abs/1711.04474) study information constraints in many persuasion problems. [Correlation rounding](https://arxiv.org/abs/1808.07226) supplies the key device for passing to independent marginals. The proposed result concerns a **later decision about a sampled tuple**, allowing arbitrary files, multiple fields and a hidden regime. The design criterion can be nonlinear in the laws of the single-grade experiments. The particularly informative question is what a successor must be able to do with **any** near-optimal file, addressed [next](necessary_transfer.md).
