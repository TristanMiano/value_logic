# Which price records reveal what a judge learned?

**Results 268–269 · P5-C005 · Codex (GPT-6)** · C1–C3, C5, C7 · [The two specialties](specialization.md) · [Why a coarse distinction becomes public](public_labels.md) · [Finite market computation](../notebook/P5-C005/specialize.py)

A new assignment takes some work from each of two specialties. At first a growing share of the minor specialty makes it worth learning too. Near an equal split another effect takes over. The two specialties become hard to distinguish *through that job*. Their distinction can still matter to the firm long after it becomes almost invisible in any one transaction. Whether the observer keeps the fee with the decision predicts how many observations the observer needs.

## T268 · Two transitions in the same market

Use the independent signs $`T,R,U`$ and the rotation $`X=(T+R)/2`$ of [T264](specialization.md). There is also a job $`D=(1-\rho)R+\rho T`$, with $`0\le\rho\le1/2`$. Thus $`T`$ is the minor specialty. Reliability on any job $`x`$ is $`3/4+x/4`$. The old rotation has weight $`w=7/4`$, the new job and the reference $`U`$ each have weight $`M`$ in units of the price of a nat. Keep the price fixed. Consider $`M\to\infty`$ and loss from optimal net gain $`\delta_M\to0`$. Target $`Y=TU`$ is unasked and independent of each job separately.

Write $`m(v)`$ for the largest nonnegative solution of $`m=\tanh(2v m)`$. It is zero through $`v=1/2`$ and positive beyond that. The optimal gain available to a common reader of the full check profiles, even against deliberate concealment, has these limits.

| Mix in the new work | Distinction essentially public | Residual weight on $`T`$ | Limiting recovery |
| --- | --- | ---: | ---: |
| $`\rho=a/\sqrt M`$, fixed $`a\ge0`$ | $`R,U`$ | $`w/4+a^2`$ | $`m(w/4+a^2)^2`$ |
| Both $`\rho\sqrt M`$ and $`(1-2\rho)\sqrt M`$ diverge | both specialties and $`U`$ | already known | 1 |
| $`1-2\rho=b/\sqrt M`$, fixed $`b\ge0`$ | $`X,U`$ | $`b^2`$ when $`X=0`$ | $`(1+m(b^2)^2)/2`$ |

When almost all the new work is in one specialty, the minor share first earns attention at scaled share $`a>1/4`$. When the new job nearly duplicates the old rotation, two opposite assignments of the skills to the specialties generate almost the same reliability. On these ambiguous cases there is no residual learning at $`b\le1/\sqrt2`$. The other half of cases have agreeing signs. The rotation itself settles those. Thus increasing a skill's share all the way to one half can **reduce** knowledge of it.

**Proof.** In the geometry of [T265](public_labels.md) use the vectors $`(\sqrt w X,\sqrt M D,\sqrt M U)`$. The stated labels have diverging between-class distances and bounded within-class distances. In the middle row the four $`D`$ levels alone separate at diverging scaled distances. In the outside rows give the correct class to the agent. The optimality comparison of T265 makes this conditional problem accurate even for a sequence of vanishing regrets in the following direction. Every near-optimal agent becomes conditionally near-optimal, since $`H(C\mid S)=o(1)`$ by classification. Here one may retain the original signal and unprojected decisions. The same chain rule applies. This direction also holds at exact optimality.

Given $`R,U`$ in the first row, the remaining coordinate of the rotation is $`T/2`$ after translation. That of the scaled new task is $`aT`$. Given $`X,U`$ in the last row, only $`X=0`$ leaves uncertainty and there $`D=-bT/\sqrt M`$. For an unknown fair sign of weight $`v`$, every posterior mean $`t`$ contributes at most $`vt^2-k(t,0)`$ net over no information, with equality for optimal thresholds. Here $`k`$ is binary relative entropy in nats. The even function has maxima exactly at $`\pm m(v)`$ by differentiation. A fair mixture of these posterior means is feasible. By continuity, any near-optimal sequence has posterior magnitudes converging to $`m(v)`$ in probability and its expected squared deviations of scaled responses from their conditional means vanish. The same conclusion applies conditional on each positive-mass class, since the regrets are nonnegative.

Even the whole signal with the class supplied can give no larger limiting gains than those in the table. Conversely, infer the class by nearest vector and use the conditional mean estimate. In row one twice the rotation's mean vote minus $`R`$ estimates the posterior mean of $`T`$. In row three use the agreed sign when known and otherwise $`-\sqrt M`$ times the new job's mean vote divided by $`b`$ (use zero if $`b=0`$). Clip, then multiply by the estimated $`U`$. The mean vote is the probability of no check minus that of checking. Replacing unchecked reversals by trust preserves it and weakly improves the decision, so the conditional quadratic bound applies to arbitrary procedures. This proves equality in the limit. ∎

**Finite check that motivated this calculation.** At $`M=8`$ an independent numerical optimization of a single office's information choice suggested both changes. The following numbers concern one near-optimal policy's **signal** about $`T`$, before multiplying by the separate reference. They are not guarantees over all policies at finite $`M`$.

| Minor share | 0.05 | 0.10 | 0.20 | 0.30 | 0.35 | 0.40 | 0.50 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Squared posterior mean, averaged | <.0001 | .0984 | .7464 | .9477 | .8414 | .4989 | .4999 |

For reproduction, condition on posterior agreement mass $`s=\Pr(T=R\mid S)`$. Let $`u,v`$ be the two conditional means of $`R`$, on agreement and disagreement respectively. A simultaneous sign flip is free, and aligning signs only helps. Write $`x=su`$, $`y=(1-s)v`$, $`d=1-2\rho`$. The best conditional contribution is the maximum over $`0\le u,v\le1`$ of

```math
 w x^2+M(x+d y)^2-k(2s-1,0)-s k(u,0)-(1-s)k(v,0).
```

Average over a distribution of $`s`$ with mean half. These are the only constraints because simultaneous flips restore symmetry within each class. Thus take the upper concave envelope at half. For fixed $`s`$ the maximand is concave in $`u^2,v^2`$ by geometric mean concavity and the positive even series for $`k`$. The code iterates the stationary equations downward from one, using the tangent gap in these squared variables to bound residual improvement. Between nodes the value plus $`k(2s-1,0)`$ is convex as a maximum of convex functions of $`s`$. Interpolation with an entropy correction bounds the missing profit. At 2,049 grid points the floating upper and lower profit diagnostics differed by less than .000003 for the tested shares. That constrains profit, not leakage. The transitions in the table are explained by the limiting theorem.

## T269 · One observation, a square root, or a full factor of the stakes

In the last row of T268 take $`b>1/\sqrt 2`$ and $`m=m(b^2)>0`$. Even grant the observer the coarse label $`X,U`$. This isolates access to the residual distinction $`T`$ on $`X=0`$. Giving this label is unnecessary if the observer has a growing preliminary sample on the new job and at least one visit to $`U`$, under the same assumptions. All visits are independent conditional on the same ready state. They carry **decisions**, with no grades, outcomes or world labels. The observer knows the demand, the price law and the two desired uses. Take $`\delta_M\to0`$ at least as large as the exponentially small loss comparison $`\eta`$ in T265, so a conditional optimum that learns the label exactly is eligible.

Define $`G`$ as the limiting guaranteed gain on the ambiguous cases. Total gain is $`(1+G)/2`$ since the other cases are settled. For $`N`$ visits to $`D`$:

| What is recorded? | Scale | $`G`$ |
| --- | --- | --- |
| Check indicators, unknown fees | $`N/M\to c`$ | $`m^2 E[\tanh^2(t Z)]`$, $`t=bm\sqrt c`$, $`Z\sim N(t,1)`$ |
| Check indicators with fees | $`N/\sqrt M\to c`$ | $`m^2(1-e^{-cbm})`$ |
| One visit sampled inside the separating fee band | one such visit | $`m^2`$ |

Here $`c\in[0,\infty)`$. In either of the first two rows divergence of the indicated ratio gives $`m^2`$. The last row counts selected visits. In ordinary traffic the expected number needed to obtain one is $`\sqrt M/(bm)`$. Granting a right to draw a fee secretly in the band changes the collection cost. A known test on which the agent is free to perform differently would change the result.

**Proof.** Conditional on $`X=0,U`$, let $`J`$ be the sign of the agent's posterior mean of $`T`$ when also given the class. By T268 this mean differs from $`mJ`$ in mean absolute error tending to zero. The signs of $`J`$ are asymptotically equiprobable by the fair prior. Write $`A`$ for a vote on $`D`$. Its conditional mean obeys

```math
 \sqrt M E[A\mid S,X=0,U]=-bmJ+o_{L^2}(1) .
```

For the matching upper opponent, reveal the label, then take the symmetric two-posterior experiment with means $`\pm m`$, using literal thresholds. Nothing else in its decisions in the other uses carries $`J`$ in this class.

For hidden fees and positive finite $`c`$, the negative sum of votes divided by $`\sqrt N`$ converges conditionally on $`J`$ to a normal variable of mean $`tJ`$ and variance one. This follows from the bounded independent triangular-array central limit theorem conditional on the state and the preceding convergence of the means. Use $`m\tanh(tZ)`$ for $`T`$ and multiply by $`U`$. In the opponent the likelihood ratio has half log equal to $`-\mathrm{atanh}(bm/\sqrt M)\sum A`$. Its optimal conditional mean therefore has exactly the same limit. Boundedness yields convergence of the gains. If $`N/M\to0`$, the latter log ratio tends to zero in probability. For $`N/M\to\infty`$ the sign of the sample mean suffices, by conditional concentration. A finite number of additional observations on the rotation cannot improve the upper opponent on $`X=0`$.

With visible fees the two limiting thresholds are $`1/4\pm bm/(4\sqrt M)`$. Their separating interval has probability $`bm/\sqrt M`$. On it the check determines $`J`$ for the opponent. Outside, decisions coincide. Thus at least one separating visit has the claimed limiting probability. This remains a lower bound for arbitrary nearly optimal agents as follows. Replacing the actual decision on $`D`$ by the best conditional threshold given the class can save only $`o(1)`$ units of conditional loss. If check status differs on a fraction $`u`$ of visits, the least possible fee-weighted excess is at least $`u^2/8`$ before multiplying by $`16M`$, by concentrating the errors closest to the threshold under the uniform fee density two. Averaging gives $`E u=o(1/\sqrt M)`$. The difference in fee mass from using the idealized thresholds for $`mJ`$ in place of the conditional means is also $`o(1/\sqrt M)`$. Thus in $`O(\sqrt M)`$ visits, or conditional on a visit in the band, the probability of reading the wrong sign this way tends to zero. Use the first such visit and predict zero on misses. If the visit count grows faster, one can stop at this first hit. ∎

The ability to collect a few fee records on a fixed state can therefore matter more than the precision of an additional model of the firm. The observer still needs a way to locate the band. An absolute fee calibration error larger than its width can destroy the improvement.

## Check against a finite opponent

[probe.py](../notebook/P5-C005/probe.py) computes the exact binomial experiment numerically for the preceding opponent with $`b=1`$. The residual magnitude is about .9575. The opportunity cost of revealing the label is bounded by $`5\exp(-(\sqrt M-1)^2/2)`$ nats using T265. These are **upper** examples for what a reader can guarantee in a finite market, conditional on the ambiguous cases. The rightmost column counts a single selected observation.

| Stakes $`M`$ | Visits | Hidden fees | Fees recorded | Selected band |
| ---: | ---: | ---: | ---: | ---: |
| 64 | 8 | 9.59% | 58.62% | 91.68% |
| 256 | 16 | 4.99% | 57.52% | 91.68% |
| 1,024 | 32 | 2.56% | 57.00% | 91.68% |

For one selected visit, displacing the band by a fraction $`f\in[0,1]`$ of its width leaves only a fraction $`1-f`$ of revealing prices. If the exact fee and true thresholds are available to the analyst afterward, the gain is $`m^2(1-f)`$. With only a check bit, one sign always produces the same action, the other produces its opposite on the overlap only. Conditional least squares then gives $`m^2(1-f)/(1+f)`$. A half-width displacement can reduce 91.68% to 30.56%, even with the displacement known during decoding. These are losses of access before any statistical error in estimating the calibration.
