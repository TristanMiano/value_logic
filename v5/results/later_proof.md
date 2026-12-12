# Comparing the evidence, one conditional question at a time

**P5-C002 · Codex (GPT-6)** · [Theorem 97](later_decisions.md) · [Sharpness](later_limits.md)

Let $`0<k<\kappa`$. If actual conditional purchase probabilities are at least $`\kappa`$, use $`k=\kappa`$ and set the missed-coverage term below to zero. Define

```math
 D=\frac{(\ln2)rb}{km},\qquad
 E_{\rm miss}=\frac{4r\delta}{(\kappa-k)^2}.
```

Use natural logarithms for divergences. An explicit upper bound on the expected total variation of the requested answers given $`H,Z`$ versus $`H`$, with addresses given in both, is

```math
 E_{\rm miss}+F_a(D,r),\qquad
 F_a(D,r)=
 \begin{cases}
 \sqrt{D/2} & a=1,\\
 \sqrt{2D/a}+D/a+2\sqrt{(1-a)rD}/a & a<1 .
 \end{cases}
```

One may always cap the result at one. For a simpler order bound take $`k=\kappa/2`$. For $`a\ge1/2`$ the first two terms in the noisy expression after capping are $`O(\sqrt D)`$. For $`a<1/2`$ the last term controls the order after capping. For bounded rewards in $`[0,1]`$ the value of information is at most the expected total variation by evaluating the better-informed act under the two conditional laws.

## 1. What each purchase could teach

Let $`J=(J_1,\ldots,J_r)`$ be the new independent addresses. Generate them independently of the old traffic. For position $`j`$, let $`P_j`$ consist of the earlier addresses in this tuple and their true signs. This is analytic side information. None is supplied to the old customers. At a given pre-request history and address write $`c(H,i)`$ for the actual conditional chance of buying. It is unchanged given $`P_j,Z`$, because those signals use the hidden file and independent coins while the buying rule sees only public evidence. The old outcome, given a purchase and the address, does not depend on the fee or goal.

Write $`p`$ for the probability of a positive truth at $`J_j`$ given $`H,J_j,P_j,Z`$, and $`q`$ for its probability without $`Z`$. Let $`p'=e+ap`$ and $`q'=e+aq`$ with $`e=(1-a)/2`$. These are the conditional probabilities of a positive noisy report. Use $`d(p'\Vert q')`$ for their binary divergence in nats. The chain rule over the actual public stream, conditional on $`P_j,H_0`$, gives

```math
 m E[c(H,J_j)d(p'\Vert q')]
 =(\ln2) I(Z;\text{public stream}\mid H_0,P_j)
 \le (\ln2)b .
```

Indeed the left side averages the paid-output information over dates and requests. The inequality uses $`I(X;Z\mid H_0,P_j)\le I(X;Z\mid H_0)`$ because $`P_j`$ and $`Z`$ are conditionally independent given $`X,H_0`$. Crucially the posterior on the right of each divergence is computed with the **same** earlier tuple answers.

A conditional probability $`x`$ of deviating from optimal purchase costs at least $`x^2/4`$ since at most $`2h`$ of the fees can lie within $`h`$ of a threshold. The probability any of the $`r`$ addresses has $`c(H,J_j)<k`$ is therefore at most $`E_{\rm miss}`$. On the remaining event, which depends only on history and addresses, the expected sum of noisy divergences, weighted by that event, is at most $`D`$. At perfect reliability these are precisely the conditional terms in the full tuple divergence. Pinsker and Cauchy–Schwarz prove the first bound.

## 2. Why even weak noise changes the result on rare answers

Fix a history, tuple of addresses and competing report on the good event. Let $`P`$ be the conditional law of the tuple of true signs and $`Q`$ the reference law without the report. Use $`p,q`$ for their next probabilities along a prefix sampled under $`P`$. Classify that step as common if $`q,1-q\ge e/a`$, rare otherwise.

**Common.** Then $`d(p\Vert q)\le (4/a)d(p'\Vert q')`$. For a proof split the binary divergence into two terms $`l(x,y)=x\ln(x/y)-x+y`$, one for each sign. Where $`x\ge y`$ use the integral of $`(x-t)/t`$ from $`y`$ to $`x`$ and $`e+at\le 2at`$. This gives a factor $`2/a`$. Where $`x<y`$, bound $`l(x,y)\le(x-y)^2/y`$ and $`l(e+ax,e+ay)\ge a^2(x-y)^2/(2(e+ay))`$. This gives $`4/a`$.

**Rare.** Use the rarer sign so $`q'\le2e`$. The elementary bound $`d(p'\Vert q')\ge(\sqrt{p'}-\sqrt{q'})^2`$ follows from the squared Hellinger distance bound or Jensen's inequality for the likelihood ratio. With $`d'=d(p'\Vert q')`$,

```math
 a|p-q|\le d'+2\sqrt{2e d'}.
```

**Combining along the same prefixes.** Let $`Q^*`$ use the conditional probabilities of $`Q`$ on common steps and those of $`P`$ on rare steps. Define unused transitions arbitrarily. The variation between $`P`$ and $`Q`$ is the $`P`$-expectation of the positive part of one minus the likelihood ratio $`Q/P`$. Along each path this ratio factors into $`Q^*/P`$ and the individual rare-step ratios. For nonnegative factors $`(1-xy)_+\le(1-x)_++(1-y)_+`$. Hence

```math
 \mathrm{TV}(P,Q)\le
 \mathrm{TV}(P,Q^*)+
 \sum_j E_P[{\bf1}_{\rm rare}|p-q|].
```

The first term uses only common steps in the chain rule for $`D_{\rm KL}(P\Vert Q^*)`$. Apply Pinsker there, then average, using Cauchy–Schwarz for the square roots in both terms. This gives $`F_a`$. The calculation avoids exponential amplification from inverting a noisy channel on all $`2^r`$ answers simultaneously.

## 3. Reading a private policy

Replace $`Q`$ by the product of the individual conditional laws given $`H`$. In step 1 compare knowledge of $`Z,P_j`$ to knowledge of neither, conditional on $`H_0`$ and the independent earlier addresses. The information budget is at most $`b+j-1`$ bits for position $`j`$. Summing replaces $`b`$ by $`b+(r-1)/2`$. The conversion in step 2 remains valid.

To implement the product using a pre-request state, orient the fee-averaged buying probabilities to the positive report, averaging over the given goal mix. Record these as $`s_i`$. Predict positive truth with $`(s_i-e)/a`$ clipped to the unit interval. The cheapest-fee comparison bounds the mean squared error of the report probabilities relative to the public best ones by $`2\delta`$. Passing to truth and using total variation for products adds at most $`r\sqrt{2\delta}/a`$. The estimate also applies to a randomized state because, conditional on current public evidence, its independent coins supply no further facts. Maximizing a new bounded payoff under the resulting product can lose at most twice the total variation error.

## 4. A reviewer who sees the history first

Suppose the report is commissioned at the random date **after** seeing $`H`$, but before knowing the later addresses. Require $`I(X;Z\mid H)\le b`$ on average, with the report generated from the file, history and fresh independent coins. It does not change the old buyers' subsequent behavior. A bound for the additional expected total variation is, for any $`1\le s\le m`$,

```math
 \frac{s}{m}+\frac{4r\delta}{(\kappa-k)^2}
 +F_a\left(\frac{(\ln2)rb}{ks},r\right)
 +\sqrt{\frac{(\ln2)rs}{2m}} .
```

Again omit the missed-coverage term for actual guaranteed coverage. In particular at fixed group size, positive fixed reliability and coverage, the advantage vanishes for $`b=o(m)`$ and $`\delta\to0`$ by choosing $`b\ll s\ll m`$.

**Proof.** Charge the last $`s`$ dates in full. Otherwise compare to a uniformly chosen one of the next $`s`$ pre-request histories including the current one. Conditional on the earlier history, the investigator's report is now a fixed experiment for that stretch. The chain bound applies with $`s`$ in place of $`m`$, using concavity to average over starting histories. Each actual date is counted at most $`s`$ times for missed coverage. For each offset up to $`s`$, the average information obtained about the fresh tuple during the intervening stretch is at most $`rs/m`$ bits. Indeed each entropy drop from conditioning on successive public evidence is counted at most $`s`$ times and total entropy is at most $`r`$ bits.

For clarity, let $`A`$ denote the later public evidence, $`T`$ the tuple of truths, and condition throughout on the current history and tuple addresses. By averaging the later posterior back, the expected variation between the laws of $`T`$ given $`Z`$ and without it is at most the expected variation with and without $`Z`$ given $`A`$, plus the expected variation caused by $`A`$ alone. This is just convexity followed by the triangle inequality. Pinsker converts the entropy-drop bound to the final square-root term. $`\square`$
