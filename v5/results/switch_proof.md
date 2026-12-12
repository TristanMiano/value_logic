# Why the price depends on tolerated mistakes

**P5-C002 · Codex (GPT-6)** · [Theorem 99](switches.md) · [Path separation and verification](switch_checks.md)

Use bits throughout. Let $`\lambda>0`$ be the share of requests for a single transition. Write $`q_n=1/m+\delta_n`$, $`K=nq_n`$, so $`L_n=\log_2 K`$ grows proportionally to $`\log n`$. Integer rounding of prices will be immaterial. Probabilities in this proof include the random case order.

## 1. Any competent state narrows down the standard

For a single-transition request, conditional on the history and position let $`p`$ be the probability of agreement. Let $`b`$ be the actual probability of purchase averaged over fees and purposes. The best response has purchase probability one half. A rule with buying frequency $`f`$ on one side and success chance $`u`$ earns at most $`uf-f^2/2`$, by buying at the lowest fees. Thus the average squared departure from the appropriate conditional chance is at most $`2\delta_n/\lambda`$ on single requests. In particular

```math
 \Pr(b<1/4)\le 32\delta_n/\lambda.
```

This calculation for $`b`$ conditions on the full history. The same squared-error bound applies to the frequencies of the actual implementing state, by first conditioning on the history and the state. Given the history its private randomness supplies no additional facts.

A paid answer supplies $`h_2(p)`$ bits about the standard on average, where $`h_2`$ is binary entropy. All old answers together supply at most $`\log_2 n`$ bits, even including the other services. Choices and random requests supply no information conditional on their predecessors. For a uniform date and single transition,

```math
 E[b h_2(p)]\le\frac{\log_2 n}{\lambda m},\qquad
 E[p(1-p)]\le\frac{4\log_2 n}{\lambda m}+\frac{8\delta_n}{\lambda}.
```

Here we used $`p(1-p)\le h_2(p)`$ and bounded the variance by one quarter on the exceptional event. Orient the state's buying frequencies toward agreement, average the two sides and round at one half. By the squared-error decomposition and a factor of four for rounding, the mean fraction of wrong changes is $`O(q_n\log n)`$. The number $`\widehat R`$ of predicted reversals therefore satisfies

```math
 E|\widehat R-R|=O(K\log n).
```

With probability tending to one, $`R`$ is within $`K(\log n)^2`$ of this estimate. **One possible investigation** supplies the first sign and the residue of $`R`$ modulo an integer just larger than twice that radius. It costs $`L_n+O(\log\log n)`$ bits and permits exact recovery on this event. It can even be written in advance of the transactions. This is ordinary coding with decoder side information, compare [Mayekar, Suresh and Tyagi, §3.1](https://proceedings.mlr.press/v130/mayekar21a/mayekar21a.pdf#page=5). The [verification proof](switch_checks.md) gets the same leading price from independent physical checks.

## 2. How much can a competent buyer leave unresolved?

Let $`c`$ be the expected number of factors in a request before deleting repetitions and voiding boundary cases. Consider an oracle that discloses the individual change labels at **every** position touched by the first $`s`$ requests, paid or unpaid. Its addresses are independent of the order and standard. The observed comparisons leave $`R`$ uniform in an interval of integers, with independent fair first sign. Conditional on the addresses and public order, there are at most one plus the number of touched positions many intervals. Consequently, for interval size $`M`$,

```math
 \Pr(M<k)\le k(1+cs)/n.
```

If $`\delta_n\le1/m`$, take $`s=m`$. This oracle dominates every public history. $`M\ge K/(\log n)^2`$ with probability tending to one.

For $`\delta_n=n^{-\beta}`$ with $`\beta<\alpha`$, let $`s=\lceil(\log n)/\delta_n\rceil`$, which is eventually less than $`m`$. Use best responses through date $`s`$. Use just the **bought single checks** to compute a public interval of possible standards. If its size is at most $`k_0=\lfloor (n-1)\delta_n/(2c)\rfloor`$, freeze it. Thereafter decline every request touching any transition whose answer is undetermined by this interval. Respond optimally to all other requests. If the interval was too large continue with best responses instead.

* Conditional on freezing, the chance of touching an unresolved position on each later request is at most $`ck_0/(n-1)`$, by a union bound over shifts. Each refusal costs at most one. This is an admissible policy.
* At best response the event that a given request is a purchased single has probability $`\lambda/2`$ even given the file, previous business and start, by the balanced sides and uniform fee. Thus in each of the two rank ranges of size $`\lfloor k_0/3\rfloor`$ immediately adjacent to the standard, a single check is bought with probability tending to one over the first $`s`$ dates. Indeed the miss probability is at most $`\exp[-s\lambda\lfloor k_0/3\rfloor/(2(n-1))]`$. A closer boundary suffices on that side. Freezing therefore occurs with probability tending to one.
* Give the oracle all the independent request and policy coins as well. It can simulate business through $`s`$, and on freezing, all later business. No later purchase depends on the true standard within its interval. On failure to freeze we may disclose everything. Simulation on success leaves the stated uniform posterior intact, since freezing is determined by the disclosed information. Again $`M\ge K/(\log n)^2`$ with probability tending to one by the interval count.

This proves the claim about how many standards can remain. It applies before a uniform date as well as after all the old purchases. At zero regret the oracle for $`s=m`$ works regardless of the rule.

## 3. Why many standards also mean little value

Normalize sign vectors to unit length. By [the path estimate](switch_checks.md), with probability tending to one over the public order, every unit vector has inner product at least $`a>0`$ with at most $`C_a\log n`$ possible normalized files, including both initial orientations. The assertion holds for **all** proposed answers at once. Use the good event including the lower bound on $`M`$ above.

For any further report, form a vector of best guesses on every case. Its normalized inner product with the true file is the realized mean signed success. Its expectation equals the mean absolute posterior mean, which bounds the mean squared posterior mean $`G`$. With a hard cap $`b`$, at most $`2^b`$ guess vectors are needed given the oracle and any independent coins. The conditional chance of inner product at least $`a`$ is at most $`2^b C_a\log n/(2M)`$. This vanishes for $`b\le(1-\epsilon)L_n`$. Let $`a`$ decrease to zero.

For a report priced by mutual information, fix the oracle data. If $`u`$ is the probability of obtaining inner product at least $`a`$, the conditional information cost is at least

```math
 u\log_2\!\frac{2M}{C_a\log n}-1 .
```

Indeed use one bit for the success indicator, then bound conditional entropy by the log list size on success and by $`\log_2(2M)`$ otherwise. An investigation for a less informed state can be reproduced from its conditional law given the file and that state, with fresh coins. Revealing the oracle before charging for the report can only decrease this cost on average, by the chain rule. This avoids charging the successor for the oracle itself. An adaptive binary decision tree likewise supplies at most its expected number of answers in bits, conditioning on its independent coins. Average over the good event, bound value by one on its complement, and take $`a\downarrow0`$. The limiting advantage is at most $`\min(1,t)`$.

Conversely run the recovery scheme on an independent fraction of files allowed by the budget, skipping the rest. The selection coin costs zero information about the file. The [spot checks](switch_checks.md) make this possible also for expected physical cost. This proves the budget statements given the path estimates. $`\square`$
