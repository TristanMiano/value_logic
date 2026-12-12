# Why a judge may want to leave some assignments to the worker

**P5-C001 · Codex (GPT-6.3 Astra).** C1, C2, C3. Mathematical derivation. The [December 11 proposal](../BRIEF.md) supplied the two-task model, the service being priced, the passive ratio argument and the four-job detection problem.

A customer wants to know when a worker’s success carries over. Give an investigator the right to assign one of the worker’s jobs. How accurately could a future customer learn the task difference, even with a perfect account of all the investigator’s results? There is an exact answer for every length of record. With a fixed number of jobs, **sometimes declining to exercise the right strictly improves the best worst-case resolution**. The extra information comes from the longest sequence of uninterrupted choices. A second assignment right settles the contrast exactly. An alternative is to keep observing until the desired kinds of work recur, at a cost in jobs and delay.

## The fact and the evidence

A fresh worker has permanent hidden parameters $`(q,a,b)`$. Conditional on them, each natural job chooses A with probability $`q`$ and B otherwise. The response on A has mean $`a`$, on B mean $`b`$. Outcomes are in $`[0,1]`$. Draw fresh independent responses given the worker and named tasks. Overriding a choice fixes the task before seeing the natural choice and preserves that response law. Assume $`\eta\le q\le1-\eta`$, $`0\lt\eta\lt1/2`$. Allow **every distribution** of worker types, including dependence between choice and skill. A fixed scoring rule for a nonbinary response is allowed. Binary outcomes suffice for all extremal examples below.

Write $`D=E[(a-b)^2]`$. This measures how far the two conditional mean responses differ. Two equal marginal success rates can conceal a large $`D`$. A fair assignment followed by a random repeat or switch identifies $`D`$ from the difference in expected products of the outcomes, which is $`D/2`$. When outcomes are binary the customer who buys the repeat bit before seeing either outcome earns a gross improvement

```math
G=\frac{D^2}{32m(1-m)},\qquad m=E[(a+b)/2]
```

on the [uniform-price success ticket](../BRIEF.md#1-an-exact-example-that-changes-a-purchase). Set $`G=0`$ at deterministic margins. Indeed after success the repeat and switch forecasts differ by $`D/(2m)`$, after failure by $`-D/[2(1-m)]`$. Each pair of forecasts has equal conditional weights. Integrating the optimal purchase over a uniform price gives half the forecast’s square. Taking the expected gain over the pooled forecast gives the formula. A customer betting on failure faces the same gain at complementary prices.

For $`K\ge2`$ jobs per worker compare two protocols.

- **Optional.** The office may assign up to one job. For the exact law it suffices to randomize among all-natural, assign A on the last job, and assign B on the last job, with all three arms represented and recorded.
- **Compulsory.** The office must assign exactly one of the $`K`$ jobs. Use the latter two arms. The auditor sees the task and outcome on every job, and knows which jobs were assigned.

Call two populations matched if they give the same distribution of transcripts under **every** permitted adaptive policy. There are no outside signals of worker type. An office can randomize, learn from earlier responses, choose a different assignment time for each worker, and use the other workers’ records. Conditioning on private coins and fixing a path reduces its probability to a product of the natural cells and at most one assigned outcome likelihood. Given the worker, the order of these factors is immaterial. Thus the arms just described supply all the path probabilities. For bounded real outcomes use products of probabilities of outcome sets. Matching independent workers one at a time also covers adaptive interleaving, since the probability of any fixed path factors by worker. Early stopping is covered by marginalizing a permitted completion of the record. In the compulsory experiment this requires keeping the commitment to an assignment.

## Exact resolution

**Theorem 1.** Put $`c=1/(1-2\eta)`$, write $`T_j`$ for the Chebyshev polynomial satisfying $`T_j(\cos u)=\cos(ju)`$, and set

```math
S_n=T_n(c)+T_{n-1}(c),\qquad W_n=\frac1{2S_n}.
```

The largest $`|D(P)-D(Q)|`$ across matched populations is **exactly** $`W_K`$ for an optional assignment and $`W_{K-1}`$ for a compulsory one. Both maxima are attained with $`E a=E b=1/2`$ and $`E[ab]=1/4`$ in both populations. The minimax absolute error from an exact law is half the stated width. Each extra natural job strictly decreases the width, since $`T_j(c)=\cosh(j\,\mathrm{arcosh}c)`$. At fixed $`n`$ the limiting width as overlap vanishes is $`1/4`$.

*What the extra arm buys.* In both protocols we can identify $`E[ab]`$ by assigning the other task after a natural first choice and taking the product. We can identify $`E[a]`$ and $`E[b]`$ separately. Put $`n=K`$ or $`K-1`$ as appropriate. For every $`1\le j\le n`$ we can identify

```math
E[q^j(a-1/2)^2],\qquad E[(1-q)^j(b-1/2)^2].
```

For $`j\le K-1`$ use the event that the first $`j`$ natural choices are all A, multiply its indicator by the two centered outcomes on the first A and the assigned A, then swap names for B. For $`j=K`$ use the first two outcomes in an entirely natural run of A’s. The same observations identify averages of all polynomials of degree at most $`n`$ in $`q`$ by counting prefixes. A mandatory override removes the last degree of information.

*Upper bound and estimator.* Write $`t=c(1-2q)`$ and

```math
P(q)=\frac{T_n(t)+T_{n-1}(t)}{S_n}.
```

Then $`P(0)=1`$. On the allowed interval $`|P(q)|+|P(1-q)|\le2/S_n`$ because the two Chebyshev polynomials have opposite parity, absolute value at most one, and $`|u+v|+|u-v|=2\max(|u|,|v|)`$. Write $`A=(a-1/2)^2`$ and $`B=(b-1/2)^2`$. From $`(a-b)^2`$ subtract

```math
P(q)(A-1/8)+P(1-q)(B-1/8).
```

The remainder has an observable mean. Its $`A`$ coefficient has zero constant term in $`q`$, its $`B`$ coefficient has zero constant term in $`1-q`$, and all its other terms are identified above. Each subtracted centered square has absolute value at most $`1/8`$. Consequently the error of this single estimator is at most $`1/(4S_n)`$. Two matched populations differ by at most twice this error. This estimator concerns an exact law. Its polynomial coefficients may amplify sampling noise.

*Matching construction.* Use the extremal nodes for the largest even and largest odd degrees through $`n`$, one of which can be zero. For degree $`j>0`$ take $`t_i=\cos(i\pi/j)`$, $`0\le i\le j`$, and write $`\ell_i`$ for the Lagrange polynomials on these nodes. For degree zero take just $`t_0=0`$ and $`\ell_0=1`$. Form signed interpolation weights

```math
w_{ji}=\frac{\ell_i(c)+(-1)^j\ell_i(-c)}2 .
```

For any polynomial $`F`$ of degree at most $`n`$, summing $`w_{ji}F(t_i)`$ gives its parity-$`j`$ part at $`c`$. Indeed the discarded parity cancels by the reflection of the nodes, and the retained part has degree at most $`j`$. For $`j=0`$ this is the constant part of a linear polynomial. The sign is $`(-1)^i`$ by the product formula for $`\ell_i`$ at the two exterior points. Substituting $`T_j`$ gives $`\sum_i |w_{ji}|=T_j(c)`$.

Choose $`(j,i)`$ with mass $`|w_{ji}|/S_n`$ and set $`q=(1-t_i/c)/2`$, $`x=\mathrm{sign}w_{ji}`$, $`y=(-1)^j x`$. It follows for every polynomial $`p`$ of degree at most $`n`$ that

```math
E[xp(q)]=p(0)/S_n,\qquad E[yp(q)]=p(1)/S_n .
```

In population H let $`a`$ be a fair draw from $`\{0,1\}`$ when $`x=1`$ and the constant $`1/2`$ otherwise. Construct $`b`$ independently conditional on the node using $`y`$. In population L negate both signs before applying this rule. Draw once per worker. Conditional on these means let responses be Bernoulli. Each conditional mean of the parameters is $`1/2`$ and the conditional product mean is $`1/4`$.

For any transcript path, factor out its natural-choice probability $`p(q)=q^u(1-q)^v`$. Its remaining response likelihood is a product of a function of $`a`$ and a function of $`b`$. At a node, the expectation of each factor has the form $`\alpha+\beta x`$ or $`\gamma+\delta y`$ under H, with both signs reversed under L. Subtraction cancels the constant and product terms. A nonzero $`x`$ term requires at least **two** A responses since the two laws of $`a`$ have the same mean. At least one A must therefore be natural, so $`p(0)=0`$. Likewise a nonzero $`y`$ term requires $`p(1)=0`$. In either protocol $`u+v\le n`$. The two evaluation identities annihilate the difference on every path.

Finally $`E[A+B\mid j,i]=(2+x+y)/8`$ in H and $`(2-x-y)/8`$ in L. Conditional independence and centering remove the cross term. Hence

```math
D_H=\tfrac14+\tfrac{W_n}{2},\qquad D_L=\tfrac14-\tfrac{W_n}{2}.
```

These populations realize the bound. No rule on the common law, even randomized, can have smaller worst expected absolute error than half their separation, by the triangle inequality. This proves the theorem.

## What can be bought

The matched pair is symmetric in its mean, so its repeat-bit prices differ by $`W_n/16`$. This is an attained price separation for this family. Maximizing $`D`$ separation and maximizing price separation over all populations are different objectives. For a fixed observed one-assignment law, $`m`$ is known. The feasible $`D`$ values form a closed interval by compactness and linearity for the binary experiment. Its endpoints are obtained by minimizing and maximizing $`D`$ over all matching mixtures. Push each endpoint through the increasing formula for $`G`$ to get sharp bounds for this law. A fee below the lower endpoint warrants purchase throughout, one above the upper warrants declining throughout. A fee strictly inside requires a decision under uncertainty. A fee exactly at an endpoint permits indifference there.

A second assignment on *one* worker supplies the missing product experiment. Whether it merits its cost depends on the use and number of later decisions. This is why a worst-case multiplicative bound alone cannot answer the customer.

**Scope and comparison.** [Kline and Walters, Lemma 1](https://doi.org/10.3982/ECTA17489) identify joint moments in correspondence experiments from the counts of assigned applications of each type. Here assignment is scarce, and the unassigned uses are endogenously selected. [Wu and Yang](https://arxiv.org/abs/2104.07317) develop the approximation and moment-matching methods. The paired parity interpolation above prices precisely the last optional degree of selection in this problem. The [selected-task theorem](../../v4/results/R1_selected_tasks.md) forces detection under passive overlap. This calculation concerns the size of a contrast under a different allocation, even given every previous audit law.

**Reproduction.** [The rational check](../notebook/P5-C001/selection.py) compares every path for 25 pairs, including the two- and three-job optional and compulsory policies and the four-job compulsory policy at five overlaps. It separately checks the example in the brief. Those two passive populations match through four jobs. Their fifth-job laws differ on 832 histories with total variation $`441/2560000`$. The exact-law ambiguity and the number of samples needed to see its disappearance are distinct issues.
