# What is it worth telling a judge about your priorities?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C7. [Setup](specialists.md) · [Peer comparison and measurement models](specialist_rates.md)

A judge who learns the client's first priority might want to learn the second. A review board has to decide whether to collect it. How much can it expect to save? This question exposes a difference between **having learned the full range of ordinary choices well** and knowing whether a cheaper kind of judgment would work.

For example, take the two markets with identical sales in Theorem 33. Under free review all the clients in the first market would accept the same plan. In the second market the best single plan costs $`1/4`$ relative to individual choice. But under uniform fees the best common rule costs just $`1/96`$ and $`1/6`$ respectively. These losses are smaller than the losses from using a random client, $`1/48`$ and $`5/24`$. And the evidence for judging the best common rule can be quite different.

## A statistic for judging the judge

Work under the uniform general population of Theorem 33. The judge sees a signal $`T`$ about $`w`$, independent of the review opportunity and fee given $`w`$. The information in $`T`$ affects choices only through preferences. Its distribution and the priority law are known. The judge maximizes expected **client** payoff conditional on $`T`$ and can choose a fee-contingent rule. The signal must arrive before that rule is used. Write $`U=h`$ for free review or $`U=h^2/2`$ for uniform fees. More generally use the $`U`$ of Theorem 33 if fees are independently redrawn from another distribution.

The best judge restricted to $`T`$ acts for the conditional mean priorities $`Z=E[w\mid T]`$. Expected net benefits of each fixed rule are affine in those priorities, so the value of personal discretion over that judge is exactly

```math
L_T=E U(w)-E U(Z).
```

This is standard value of information or a conditional Jensen gap. It vanishes exactly when the clients in almost every pool admit a common optimal rule almost surely, because the conditional regrets of that rule are nonnegative. An extra signal is worth the *increase* in expected value at the conditional means. The pressure to distinguish a client's ends depends on the opportunities available for acting on them.

For example, hide every priority. With free review an affine $`h`$ makes all preferences immaterial to plan choice. Uniform fees can still make them matter, at price $`\mathrm{Var}(h)/2`$. With multiple plans and a uniform fee the decomposition is

```math
L_{\rm none}=\tfrac12\mathrm{Var}(h)
+\tfrac12\big[(E h)^2-h(u)^2\big].
```

The first term pays for variation in purchase thresholds. The second comes from the loss in achievable mean improvement under a common plan. If pricing cannot respond to the client's priorities at all, these two issues need not be separately actionable.

## More complicated judges can be easier to evaluate

Let $`T_r`$ disclose the first $`r`$ exact weights, $`0\le r\le m-2`$. Write $`q=m-r`$ and let $`s`$ be the sum of the remaining weights. Symmetry gives

```math
Z_r=(w_1,\ldots,w_r,s/q,\ldots,s/q),\qquad L_r=L_{T_r}.
```

At $`r=m-1`$ the last weight is determined, $`Z_r=w`$ and $`L_r=0`$. Maintain full personal service in the original market while deciding which cheaper judge to allow. The data are the ordinary *purchase decisions*, without having first assigned anybody to that judge. Actual competence of an unaudited replacement would require a separate check.

**Theorem 36.** For fixed $`m`$ the sharp worst-case error in evaluating **either** the loss $`L_r`$ or the incremental value $`L_r-L_{r+1}`$ is of order

```math
\epsilon^{1/(q+1)}
```

from the readable purchase rule of any office within mean loss $`\epsilon`$ of optimal personal service. Under the redacted observation models of Theorem 34 with exact optimizers, the sharp minimax mean absolute error is $`n^{-1/(q+1)}`$. Both assertions hold for free review and for uniform fees. Additional independent assignments drawn with the hidden weights equalized as in $`Z_r`$ reduce the sample error for $`L_r`$ to order $`\min\{n^{-1/(q+1)},k^{-1/2}\}`$ for $`k\le n`$ such assignments. The incremental value can use samples at *both* conditional means to get this improvement.

**Proof.** Conditional on the first $`r`$ weights, the remaining priorities are uniform on a $`(q-1)`$-simplex of mass $`s`$. Accept an observation when all remaining weights are within $`\tau`$ of $`s/q`$. The conditional probability $`p_s`$ is comparable, up to fixed constants, to $`\min\{1,(\tau/s)^{q-1}\}`$ by scaling, with the degenerate case $`s=0`$ accepted. Weight the accepted observations by $`1/p_s`$. This preserves the distribution of the disclosed priorities. It approximates $`E U(Z_r)`$ within $`O_m(\tau)`$ by Lipschitz continuity. Its squared weight has expectation $`E[1/p_s]=O_m(\tau^{1-q})`$.

For the office, read conditional purchase masses or unconditional-on-purchase bills at each weight. Their root mean square errors are at most $`2\sqrt\epsilon`$ by the acquisition bound. For redacted samples, use a purchase bit or half the product of paired bits as in Theorem 34. In either case the error is bounded by

```math
C_m\left(\tau+\sqrt{b\,\tau^{1-q}}\right),
\qquad b=\epsilon\ \text{or}\ 1/n.
```

Use $`\tau=b^{1/(q+1)}`$. The full population term is easier. For the incremental value repeat the estimation with one fewer hidden coordinate. Direct evidence at $`Z_r`$ allows the ordinary sample mean at that target.

For sharpness let $`R_r(w)=\max_{i>r}|w_i-s/q|`$ and take

```math
h_0(w)=1/2+c R_r(w),\qquad
h_1(w)=1/2+c\max\{R_r(w),\tau\},\qquad c=1/8.
```

These are feasible menus. The first is the maximum over finitely many affine functions with values in $`[3/8,5/8]`$ at the vertices. The second adds a constant plan. Include zero and lotteries. Ordinary clients encounter the improvement only if $`R_r\le\tau`$. That event has probability $`O_m(\tau^{q-1})`$. For $`r=0`$ this follows by scaling directly. Otherwise $`s`$ has a beta $`(q,r)`$ density so $`E s^{1-q}<\infty`$ and one can average the bound on $`p_s`$. Consequently mean squared price separation is at most $`C_m\tau^{q+1}`$. The change in average $`U`$ is at most $`C_m\tau^q`$.

At $`Z_r`$ the new plan improves the price by exactly $`c\tau`$ for everyone. At $`Z_{r+1}`$ an improvement requires $`|w_{r+1}-s/q|\le\tau`$, with probability $`O_m(\tau)`$ since the conditional density is bounded by $`(q-1)/s`$ and $`E[1/s]<\infty`$. The change there is therefore $`O_m(\tau^2)`$. Both targets move by order $`\tau`$, also after squaring prices and dividing by two.

Use the same purchasing rule in both environments at the old threshold, with privately optimal implementation when admitted. Alternatively use the two optimal rules with redacted observations. The former costs at most $`C_m\tau^{q+1}`$ in regret and the latter costs at most $`C_m n\tau^{q+1}`$ in relative entropy, by Theorem 34's argument. Each extra observation at an equalized vector costs at most $`C_m\tau^2`$ in relative entropy. Choosing $`\tau`$ at the claimed scales with small constants proves the lower bounds. $`\square`$

The obstruction is commercial. A plan that does little for almost every **actual** client can be exactly the plan that makes a standard judge competitive. It changes the optimal price of access to personal service. For six benefits a fully standardized judge has exponent $`1/7`$, whereas leaving only two weights undisclosed gives $`1/3`$. Neither power reflects the number of possible internal implementations. The first target can be harder to price than exchanging decisions with random peers, even though the optimal standard judge always costs less or the same.

## Which customers should a testing office seek?

| Comparison with individual choice | Population to include in the test | What that population prices |
| --- | --- | --- |
| A random client decides | Clients with a uniformly dropped benefit | Average cost of adopting somebody else's personal rule |
| Best fixed judge | A client equally weighting all benefits | Best common rule |
| Judge told some priorities | Clients dividing the undisclosed balance equally | Optimal delegation conditional on those disclosures |

These designs deliberately alter *which objectives have a say* in judging a judge. They need access to the specified priorities and invariance of the feasible gains. In particular, announcing a fictional weight vector will not in general induce its optimal choices. A direct trial of delegation can instead measure the actual judge at work, including departures from optimality. It takes no position on the priorities that an untested judge should have represented.

[Chen and Gao, Theorems 1 and 3](https://arxiv.org/pdf/2507.12673) give the underlying statistical benchmark for regression integrals over submanifolds. The Lipschitz codimension prediction $`1/(2+q-1)`$ agrees exactly. The elementary proof here verifies the rate inside a restricted class of convex review opportunities on a simplex, including the *difference* in value of two disclosures and the conversion to forced knowledge at a given level of regret. This is a decision application and a synthesis. The next issue is whether somebody has reason to commission the exceptional assignments before learning what they reveal.
