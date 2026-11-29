# When can every judge learn from inquiries that pay for themselves?

**C5 with a C2 consequence.** A judge deciding which uncertain job to verify can train the next judge without an independent research subsidy. In the model below, if sufficiently cheap adjudications recur, the posterior eventually agrees on every distinction among the practices that keeps coming up in work. If gold always costs a premium above the irreducible error of a known practice, some distinctions can persist. The premium bounds the practical loss the institution tolerates.

## What the office has to inherit

There are finitely many candidate practices $`h`$, with positive prior weights. Each takes a binary position on each offered case. One unknown practice $`H`$ generates the gold labels with independent crossover probability $`0<\eta<1/2`$. Distinct jobs may have the same vote profile. The next pool of observable profiles may depend on the registered past, with no hidden additional information about $`H`$ entering through availability. Each office may pay for at most one gold result. It gets a unit reward for a correct choice on that case. The gold price is $`C=\eta+Z`$, where the independent nonnegative premium has the same law at each date. Complete registered outcomes or the reader-count differences in the [bird replay](R4_choosing_gold.md) reach the next judge.

For a profile $`x`$, let $`d(x)`$ be the smaller posterior mass on either side of the vote. The error before adjudication is $`\eta+(1-2\eta)d(x)`$. The return above a known practice's irreducible error is $`g=(1-2\eta)d`$. Therefore the office chooses the most divided available profile and buys precisely when $`Z<g`$. A tie in price is declined. Buying both settles that job and tests the relative credibility of the practices. The amount learned about $`H`$, in expected natural-log units, is

```math
I(d)=h(\eta+(1-2\eta)d)-h(\eta)
\ \ge\ 2d[\log 2-h(\eta)],\quad 0\le d\le 1/2 ,
```

where $`h`$ is binary entropy. The inequality is the concavity chord. It also shows the coincidence with entropy-directed inquiry under these assumptions. Heterogeneous noise or a different downstream decision can change the ranking.

## An information budget and its consequences

Let $`d_t`$ be the largest split among that date's offered jobs, $`B_t`$ the indicator of purchase, $`H(q_0)`$ the prior entropy, and $`F_<(z)=P(Z<z)`$. Conditional entropy reduction telescopes, so
```math
\sum_t \mathbb E[B_t I(d_t)]
=\sum_t\mathbb E[F_<((1-2\eta)d_t)I(d_t)]\le H(q_0).
```
Consequently the expected sum of actual premiums $`B_tZ_t`$ is at most $`(1-2\eta)H(q_0)/(2[\log2-h(\eta)])`$. The base charge $`\eta`$ per purchase also buys a resolution of fresh irreducible case noise. It is outside this bound. Expectations use the stated prior and conditional label mechanism.

* If $`F_<(z)>0`$ for every $`z>0`$, **the largest unresolved practical distinction $`d_t`$ tends to zero almost surely**. For any positive threshold, each date above it contributes at least a fixed positive amount to the finite expected sum. There are almost surely only finitely many such dates. This holds also under each positive-prior true practice. If $`F_<((1-2\eta)d)\ge k d^\gamma`$, the same argument bounds $`\sum_t\mathbb E[d_t^{1+\gamma}]`$ by $`H(q_0)/(2k[\log2-h(\eta)])`$. The mean excess decision error over the first $`T`$ pools is therefore $`O(T^{-1/(1+\gamma)})`$ by the power-mean inequality. The bound concerns every offered case because each split is at most the maximum.
* Posterior weights are bounded martingales under the prior mixture and converge. Under true $`H`$, every rival's likelihood relative to $`H`$ is a nonnegative martingale and has a finite limit, so $`H`$ retains positive limiting posterior weight. A rival differing from $`H`$ in infinitely many offered pools cannot also retain positive limiting weight: their smaller surviving weight would bound $`d_t`$ away from zero along those dates. Thus the posterior identifies the true practice if every alternative is recurrently distinguishable. If several practices agree on all recurring work, decisions can settle while an attribution among them remains unresolved.
* With a fixed positive premium $`z`$, each purchase returns at least $`I(z/(1-2\eta))`$ information when the threshold is feasible. The expected number of purchases is finite. After the last purchase the weights stay fixed and every subsequent offered case has excess risk at most $`z`$. With full-support noise and two initially possible practices, a finite number of labels leaves both possible. At a price of at least one half there is no strictly profitable inquiry for an individual binary classification. When the same check improves other work, the office can value it much more highly, as the [.50 comparison on real votes](R4_choosing_gold.md#who-has-a-reason-to-pay) illustrates.

## A sharp calendar for two rival standards

Suppose two hypotheses disagree on every available query and $`F_<(z)`$ is between positive multiples of $`z^\gamma`$ near zero. After $`n`$ purchased outcomes the log odds in favor of the true practice are a random walk with average increment $`K=(1-2\eta)\log[(1-\eta)/\eta]>0`$. Thus $`\log d_n=-Kn+o(n)`$ almost surely at purchase times. The expected waiting time for the next affordable check has log $`\gamma Kn+o(n)`$. The actual waiting times have the same log asymptotic: conditional on the record they are geometric, and the lower and upper tails outside $`[\exp((\gamma K-\epsilon)n),\exp((\gamma K+\epsilon)n)]`$ are summable once the purchase probability lies between the corresponding narrower exponential bounds. Conditional Borel–Cantelli and then a countable sequence of $`\epsilon`$ prove the statement. The sum of those waiting times has the same log growth. At calendar time $`t`$,

```math
\frac{N_t}{\log t}\longrightarrow\frac1{\gamma K},\qquad
\frac{\log d_t}{\log t}\longrightarrow-\frac1\gamma
\quad\text{almost surely}.
```

A paid comparison carries a fixed amount of evidence *on average under the true practice*. The calendar slows because success removes the incumbent's immediate reason to buy the next one. The two-reader result is a pathwise rate for this particular persistent disagreement. The general entropy budget covers changing menus of distinctions.

The [checker](../notebook/P4-R4-C001/funding_disagreement.py) propagates 18 complete-date laws in rational arithmetic for two equally likely practices at $`\eta=.20`$. It accounts for .48471 nats of information and .20844 nats of remaining entropy from a .69315-nat prior. At 1,000 purchases, 1,600 independent runs at each of three price exponents give median log-error slopes −1.999, −1.001 and −.501 for theoretical slopes −2, −1 and −.5. A separate matched-model test draws observable vote profiles from the actual 39-reader catalogue and generates *fresh* gold from an assigned practice. The [observed-label replay](R4_choosing_gold.md) tests whether useful decision performance transfers when this generative model is only an approximation.

This construction uses familiar noisy binary search, query-by-committee and the entropy accounting used in Bayesian sequential decision theory. Its specific consequence for Value Logic is a criterion for when current users' privately valuable comparisons suffice to distinguish future judging practices, together with the price-induced residual and an archive that attains it. [Nowak](https://nowak.ece.wisc.edu/gbs.pdf) · [Freund et al.](https://cseweb.ucsd.edu/~yfreund/papers/QBC.pdf) · [Russo and Van Roy](https://jmlr.csail.mit.edu/papers/volume17/14-087/14-087.pdf)
