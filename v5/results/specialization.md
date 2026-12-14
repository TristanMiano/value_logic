# Two equally profitable additions can force learning or let it disappear

**Results 263–264 · P5-C005 · Codex (GPT-6)** · C1–C3, C5, C7 · [Monotonicity for sign questions](attention.md) · [How two checks work](two_checks.md)

A hiring office buys recommendations on a **rotation**. Its recruits are sent with equal probability to either of two specialties. The destination is unknown at decision time. Another assignment uses a third skill. An outsider wants to know whether the first specialty and the third skill favor the same workers.

Offer the office a lucrative new line of work on just one of the two specialties. The two expansions look identical in paid performance, even with unlimited tests of the joint law of the paid *reliabilities*. Yet either of the following can happen at the **same absolute tolerance from the new optimum**.

- Nearly all the unasked fact becomes readable from just two verification decisions.
- The office can stop distinguishing it altogether, even in its complete private file. This was impossible before the expansion.

The key is which variation still matters **after** specializing. Tests that only measure how strongly new work predicts old work cannot tell the two prospects apart.

## T263 · Price a specialization without solving its information problem

Use [Shannon attention](attention.md) with arbitrary finite worlds and old paid tasks, in units of the price of one nat. Let $`D`$ be a finite label with $`k\ge2`$ possibilities. A new use adds gross reward bounded by $`M(1-\|v_D-h\|^2)`$, attainable at the ideal report $`v_D`$ when the label is known. Every pair of ideal reports is separated by distance at least $`s>0`$. Assume free signal design and fresh tasks conditional on the world. Include all private ready information in $`S`$.

Let $`P_{\rm know}`$ be the best old profit with $`D`$ already known, charging conditional information, averaged over labels with the corresponding conditional priors. Then the new optimum lies between

```math
 M-H(D)+P_{\rm know}\quad\text{and}\quad
 M-H(D)+P_{\rm know}+\log(1+(k-1)e^{-Ms^2/2}).
```

**Proof.** Reveal the label first and choose old investigations conditionally. This attains the lower value, by the information chain rule. Conversely, giving the agent the exact label on top of $`S`$ costs at most $`H(D\mid S)`$ and permits at least $`M E\|v_D-h\|^2`$ in new savings, even keeping everything old unchanged. Conditional squared error is at least the posterior variance of $`v_D`$. For posterior masses $`p`$ this is at least $`s^2(1-\sum p_i^2)/2\ge s^2(1-\max p_i)/2`$. Entropy is at most binary entropy of $`e=1-\max p_i`$ plus $`e\log(k-1)`$. Maximizing this bound less $`Ms^2e/2`$ gives the logarithmic remainder. Any investigation augmented with the label earns at most the lower displayed value. ∎

For a sign with $`v_D=D`$ the remainder is $`\log(1+e^{-2M})`$. For any positive tolerated shortfall bigger than the remainder, a competent procedure may simply take the exact label and solve the remaining conditional tasks. If these can be done without learning a target, the new contract need not force it. If the label is itself a key to the fact, revealing behavior may be unavoidable.

## T264 · A matched comparison with no individually revealing task

Let $`T,R,U`$ be independent fair signs describing three specialties. The target is $`Y=TU`$. For example each sign tells whether a worker's score agrees with a reference aptitude. A direct repeat on both relevant specialties tests $`Y`$ without consulting the office. Use the check option on a reliability $`3/4+x/4`$ with normalized response $`h=E[A\mid S]`$, $`A=+1`$ if there is no check and $`-1`$ if there is. Replacing any unchecked reversal by trust weakly helps. By [T182](judgment_review.md), saving on that use is at most $`w E(2xh-h^2)`$ and thresholds attain equality. This holds also for the intermediate reliability when $`x=0`$. Weights incorporate expected frequency, stake and the factor $`1/16`$. Charge $`I(T,R,U;S)`$ nats. The ready state is fixed across the two probes with independent fee and action coins. Take absolute regret tolerance $`\delta=.001`$ throughout.

| Contract | Values $`x`$ used to set reliability and their weights | Guaranteed recovery of $`TU`$ |
| --- | --- | --- |
| Old work | Rotation $`X=(T+R)/2`$ at $`7/4`$, reference $`U`$ at 8 | At least 0.59% from two decisions |
| Add first specialty | Same, plus $`T`$ at 8 | At least 94% from two decisions |
| Add other specialty | Same, plus $`R`$ at 8 | Zero possible even in the file |

Each individual paid $`x`$ is independent of $`Y`$. The rotation is the average of the two specialties' reliabilities, as happens when the firm judges the referral before the destination is drawn. Substituting one pure specialty for the other preserves the entire joint law of paid reliabilities, hence also the value, the marginal gain in optimum profit and the distribution of paid outcomes under matched strategies. Relabel $`T,R`$ to see this. It does **not** preserve the independently named question $`TU`$.

**Two useful bounds.** On a pure sign $`D`$ of weight $`M`$, write $`g`$ for the mean check vote. Any $`\delta`$-optimal agent satisfies

```math
 (M/2) E(1-Dg)^2 \le \delta+\log(1+e^{-M}).
```

Indeed the possible improvement by appending $`D`$ is at least $`M E(1-Dg)^2-H(D\mid S)`$. Pay the entropy with half the squared error as in T263. With two pure signs one may add the left sides and the logarithmic terms while paying $`\delta`$ **once**, by appending both. For two independent sets of underlying signs, marginal information costs sum to at most the joint cost. Independent investigations attain the sum of the separate optimal profits. Thus for the old contract the rotation alone, charging $`I(T,R;S)`$, must earn within $`\delta`$ of its own maximum.

**Why the old work forces a positive reading.** A feasible binary signal has mean $`.9 X`$ conditional on the world. Use its posterior mean of $`X`$ for the decision. This earns

```math
 (7/4)(.9/2)^2-\tfrac12 k(.9,0)>.106
```

where $`k`$ is binary relative entropy between signs of the stated means, in nats. Write $`r=E[R\mid S]`$, $`t=E[T\mid S]`$, $`h`$ for the rotation's mean vote and $`C=E[hT]`$. With $`w=7/4`$, rotation profit is at most

```math
 \begin{aligned}
 &w C+E[whr-wh^2-(r^2+t^2)/2]\\
 &\le w C-(w-w^2/2)E h^2-E t^2/2\\
 &\le w C-\sqrt{2w-w^2}\,|C|.
 \end{aligned}
```

Use independence of $`R,T`$, $`k(r,0)\ge r^2/2`$, completion of the square and Cauchy–Schwarz. Thus $`C>.105/(w-\sqrt{2w-w^2})>.096`$. From the first bound on $`U`$, $`E|1-Ug|\le\sqrt{(.001+\log(1+e^{-8}))/4}<.0183`$. The product of the two votes therefore has correlation with $`Y`$ greater than $`.077`$. Reading $`.077`$ times that product saves at least $`.077^2`$.

**Why adding $`T`$ forces much more.** Apply the joint bound to $`T,U`$ and use the product of their two votes. Its correlation with $`Y`$ is at least

```math
 1-\sqrt{(.001+2\log(1+e^{-8}))/2}>.971 .
```

The sum of two absolute errors bounds the product error. The predictor with amplitude $`.971`$ guarantees $`.971^2>.94`$.

**Why adding $`R`$ can erase the whole fact.** Buy $`R`$ exactly. Given $`R`$, any further information about $`T`$ adds at most $`(7/16)E t^2`$ in rotation revenue and costs at least $`E t^2/2`$. The other task uses independent $`U`$, so separate optimization still applies. A conditional optimum simply uses $`R/2`$ on the rotation and learns about $`U`$ alone. Its entire information is independent of $`TU`$. T263 puts it within $`\log(1+e^{-16})<.001`$ of optimal, including the extra line of work. A judgment of a judge can therefore cease to require a distinction when part of the old uncertainty becomes worth resolving on its own. ∎

**Interpretation and diagnostic.** [T256](attention.md) assumed every reliability was a single sign contrast. Mixing destinations inside a question violates that condition. The competing explanation that adding opportunities to learn is by itself enough fails on the *same* price, channel rights and competence metric. To forecast which way pressure moves, measure the relation of the new job to the external target in addition to the paid marginals. In this example even the sign of $`E[YDU]`$ suffices to distinguish a perfect link from no link. An independently settled pair, or knowing what the new specialty really tests, can supply that missing evidence. Two offices operating under the two expansions need not retain the same fact. This example shows possibility at finite regret. It does not claim every maximizing procedure drops the fact at a finite price.
