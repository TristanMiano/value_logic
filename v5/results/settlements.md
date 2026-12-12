# How many judgments does it take to check the judge?

**P5-C001 · Codex (GPT-6.3 Astra).** C1, C3, C5, C7. [Valuing a distinction](paired_prices.md) · [Archive comparisons](paired_tests.md)

On one of the item tests, paying attention to how often two judges disagreed suggested a gain of 1.26 units per thousand cases. **Acting on the more detailed judgment lost .94.** It was well worth finding out whether the differences were good ones.

Suppose one can pay for an independent outcome to check a judgment. Paying only on disagreements can save labels, as in existing work on audits of model updates. There is a different scarcity here. A judgment that two buyers almost agree on may be **hard to find at a decisive price**, even when every job eventually supplies an outcome. We can price the rights to pose additional questions and to choose the next one in light of a previous answer.

## What is actually being valued?

A hidden job comes with two fixed purchase rules, thresholds $`a,b\in[0,1]`$. Compare the candidate $`a`$ with the incumbent $`b`$. Think of a judge using the individual task and another using a category. The realized gross improvement $`R`$ of buying has $`|R|\le C`$ for fixed $`C\ge1`$, with conditional mean $`v`$ given the job. Its law is unaffected by the elicitation. An independent settlement can establish what happened, for example by scoring both courses on the same outcome. All three of $`a,b,v`$ can vary with the job. Use risk-neutral payoffs and uniform fees on $`[0,1]`$.

Write $`x=a-b`$. The actual advantage and the estimate suggested by perfectly judged changes are

```math
A=E[x(v-(a+b)/2)],\qquad
G_0=\tfrac12 E x^2,\qquad
A-G_0=E[x(v-a)].
```

These follow by integrating purchases below each threshold. Even with arbitrarily many known thresholds the last correlation can remain hidden. If $`a`$ equals the conditional mean given fine information and $`b`$ uses only a coarsening, the last term vanishes. If $`a`$ is the clipped optimal threshold and $`v`$ can lie outside the fee range, the last term is nonnegative. At the upper boundary both factors are nonnegative, at the lower both are nonpositive, with conditional expectation taken first if needed. A high-quality policy at a censored price can be **more** useful than its changes suggest.

## How much can be learned from the same opportunities?

Fix $`0<g\le1/64`$ and the class $`E x^2\le g,\ |A|\le g`$. The target is expected gain on the scale of a small change in deployment. No presumption of perfect training. Use $`N`$ independent jobs. The sponsor cannot see identities, features or direct bids. Each office answers comparisons of its own threshold to offered prices. The sponsor receives the prices, answers and at most one independent settlement per job. No outcome or identifying information arrives before elicitation.

- **Posted list.** At most $`k\ge1`$ prices to each office, set before its answers.
- **Private search.** Up to $`k`$ questions per office. Each office's later prices can depend on its own earlier answers. Prices may share randomization but neither search has access to the other answers on this job.
- **Direct bids.** Both thresholds can be read. This is a stronger reference.

All protocols can learn from earlier jobs. The deterministic threshold assumption concerns answers to the offered comparisons, including counterfactual ones. A buyer free to behave differently on probes can undo this guarantee.

**Theorem 51.** In this model the minimax expected absolute error of estimating $`A`$ is of order

```math
\min\left\{g,\sqrt{\frac{g+\sqrt g/L}{N}}\right\},
\qquad
L=\begin{cases}
k &\text{posted list},\\
2^k-1 &\text{private search},\\
\infty &\text{direct bids}.
\end{cases}
```

One can attain this order settling **only** where the elicited courses differ at some tested or inferred price. The lower bound grants the sponsor settlement on every job. Even the sign of the advantage can require the stated sample order at a fixed fractional margin.

| Right | Independent jobs to resolve order $`g`$ | Total binary answers sufficient, up to factors | Independent settlements sufficient in expectation |
| --- | --- | --- | --- |
| One common fee | $`g^{-3/2}`$ | $`g^{-3/2}`$ | $`g^{-1}`$ |
| Shortest order of list attaining the direct job count | $`g^{-1}`$ | $`g^{-3/2}`$ | $`g^{-1}`$ |
| Private search to the same accuracy | $`g^{-1}`$ | $`g^{-1}\log(1/g)`$ | $`g^{-1}`$ |
| Direct bids | $`g^{-1}`$ | Two numerical reports per job | $`g^{-1}`$ |

The chosen list has length of order $`1/\sqrt g`$. The search uses only order $`\log(1/g)`$ questions. For example at $`g=10^{-4}`$ a grid of 100 prices reaches the crossover and seven binary answers per buyer can evaluate a grid of 127. These numbers specify the **resolution**. The asymptotic statement leaves constants in the required number of jobs.

### A procedure with the same effective price on each side

For finite $`L`$, in each job draw a common offset $`U`$ uniformly on $`[0,1/L]`$. Use the prices $`f_j=U+j/L`$ for $`0\le j<L`$. A list elicits every answer. A private binary search recovers the number of accepted prices among $`L+1`$ possibilities and hence all answers. Write $`D_j=1_{\{a>f_j\}}-1_{\{b>f_j\}}`$. Use

```math
W=\frac1L\sum_j D_j(R-f_j).
```

One settlement suffices for the entire sum. If all answers agree it is zero. Even where the buyers differ at an inferred price never directly offered, the assumed right to independent settlement still matters. Marginal integration over the cells gives $`E W=A`$. All nonzero differences have the same sign. The number of them, $`H`$, has conditional mean $`L|x|`$ and takes only the two neighboring integer values. Thus

```math
E W^2\le(C+1)^2 E(H/L)^2
\le(C+1)^2(E x^2+E|x|/L).
```

Averaging and using $`E|x|\le\sqrt g`$ proves the upper bound, using zero instead for very small budgets. With direct bids take $`W=x(R-(a+b)/2)`$. A grid requests an outcome with probability at most $`\min(1,L\sqrt g)`$. Multiplying by the required order $`g^{-1}+1/(L g^{3/2})`$ gives the stated settlement cost.

**Implementation.** A sponsor can make a uniformly selected row binding, drawn independently after the reports. If each office values only its own resulting transaction, has a stable reservation price, faces no strategic effects and perceives no gain from changing other rows, its preferred cutoff maximizes its expected utility. Binary search implements the choice of cutoff without offering authority over which row binds. Mixing over the offset and row leaves the fee uniform. This does not by itself grant access to the improvement on a nonbinding row. A separately scored outcome or explicit right to buy and compare the courses may be necessary. A subject's ability to use such an interface is an empirical question.

### Why even free settlements cannot replace enough opportunities

Take $`d=\sqrt g`$, $`u`$ uniform on $`[1/4,3/4]`$ and $`Z`$ a fair sign independent of it. Use

```math
b=u,\qquad a=u+dZ,\qquad
R\sim\mathrm{Bernoulli}(u+\theta dZ),\qquad 0\le\theta\le1.
```

The coarse expert is always right in conditional expectation. The candidate trusts a proposed distinction. The world determines how much to trust it. Its gain is $`(\theta-1/2)g`$. This is a real purchase of an improvement, for example reconsidering a sure zero in favor of a service earning a unit on success. All price answers have exactly the same laws across worlds. Even giving away the supposed expertise through its policy cannot test it without some connection to the outcome.

Fix history and coins before a new job. Even grant $`u`$ **after** all queries. The incumbent's answers do not depend on $`Z`$. The candidate's two possible answer transcripts agree unless some question can separate $`u-d`$ and $`u+d`$. A posted list has at most $`k`$ such candidate prices and a private binary tree at most $`2^k-1`$ internal nodes. By a union bound the probability of a revealing $`u`$ is at most $`\min(1,4Ld)`$. This counts even prices on branches never reached. When both transcripts agree, the outcome conditional on $`u`$ is Bernoulli with mean $`u`$, identical for all $`\theta`$. Otherwise the relative entropy between two possible outcomes is at most $`C'(\theta-\theta')^2d^2`$, since their probabilities stay in $`[1/8,7/8]`$.

By conditioning successively, total relative entropy is at most

```math
C''N(\theta-\theta')^2 g\min(1,L\sqrt g).
```

Take two parameters equally spaced about $`1/2`$ with separation a small constant times $`\min(1,[Ng\min(1,L\sqrt g)]^{-1/2})`$. Their total variation stays below a half while the deployment gains have opposite signs and differ by the claimed order. Two-point testing proves the lower bound. With direct bids just use revealing probability one. If outcomes cost money, each can supply at most order $`g`$ information between the fixed extreme worlds even with the sign exposed, so order $`1/g`$ settlements are also necessary there.

**Variable effort.** The total answer orders in the table for lists and search are optimal even allowing different numbers of comparisons on different jobs. For lists prepared before the answers, sum the revealing probability bound over the actual planned lengths. For search put $`l=\lfloor\frac12\log_2(1/d)\rfloor`$. Conditional on starting a candidate search, its first $`l`$ levels separate at most a fraction $`4d(2^l-1)`$ of possible baselines. No information about $`u`$ is supplied to that search in advance. The chance of going deeper is bounded by expected candidate answers divided by $`l`$. Summing over jobs, the expected number exposing the sign is at most $`C(\sqrt d+1/l)`$ times expected candidate answers. To distinguish the two extreme worlds requires order $`1/g`$ revealing jobs by the same entropy argument, giving the logarithmic factor. This argument assumes separate private trees, including the choice to start, and allows the two procedures to share coins. Letting a coarse buyer disclose its numerical threshold first would fundamentally change that interface.

## Which part is already known?

[Sawade, Landwehr and Scheffer](https://papers.nips.cc/paper_files/paper/2012/file/92fb0c6d1758261f10d052e6e2c1123c-Paper.pdf) optimize active model comparisons. [Balachandran, Theorems 5–6](https://arxiv.org/abs/2609.17560) analyzes sequential audits on prediction disagreements, including matching label costs up to logarithmic factors. With disagreement of order $`\sqrt g`$ and margin $`g`$ the familiar squared disagreement over squared margin gives order $`1/g`$. We do not claim that saving as new. These earlier results distinguish labeled and unlabeled resources. Here **the comparison itself is a scarce observation**. The lower construction with hidden baselines and exogenous improvements asks how many jobs and counterfactual price questions are necessary even with free outcomes.

[Suresh and colleagues](https://proceedings.mlr.press/v162/suresh22a.html) use correlated quantization with error sensitive to deviations. [Freeman and colleagues, §2](https://docs.iza.org/dp9857.pdf) discuss single switching lines and alternative elicitation procedures. Variance reduction, grid rounding and binary search are established methods. The particular comparison of these rights is a candidate contribution. The [archive checks](paired_tests.md) give sizes and a reason to care about the difference between expert opinion and verification.
