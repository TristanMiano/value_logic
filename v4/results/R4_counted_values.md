# When praise for a judging practice measures what it achieves

Two practices compete for future work. A new, independently evaluated task favors practice A with probability $`\theta\in(0,1)`$ and B otherwise. Equal stakes make $`\theta`$ the expected win rate of A. The judge increases A's normalized value by counting endorsements. Some endorsements come from new tasks. Others copy an endorsement already in circulation. This gives a literal version of the founding essay's suggestion that the accumulated weight of repeated judgments can express the magnitude of a value. The target, the weights and the origin of the counts matter. If wins have unequal stakes, the fraction of wins answers a frequency question; valuing the stakes requires recording payoff magnitudes as well. [Founding essay](../../posts/utility_all_you_need.txt)

## Three ways a successor can use the record

Begin with a positive integer count for each practice, total $`n_0`$, and let $`x_{t-1}`$ be A's current share. In round $`t`$ a fresh independent task supplies the endorsement with known probability $`a_t`$. Otherwise a uniformly drawn old vote is copied. The new vote is $`Y_t\in\{0,1\}`$. Conditional on the public past its mean and the count update are

```math
m_t=a_t\theta+(1-a_t)x_{t-1},\qquad
x_t=x_{t-1}+\frac{Y_t-x_{t-1}}{n_0+t}.
```

Independently commission verification of the vote's origin with probability $`c_t`$, before seeing its content. An inspected vote carries a reliable fresh/copied flag. The vote itself is visible in every round. Rates are deterministic here and identical under all possible $`\theta`$. After-the-fact discretionary inspection is studied separately below.

| Record and reading | Condition that gives consistent learning for every interior task frequency |
|---|---|
| Use the normalized count itself as the task frequency | $`\sum_t a_t/(n_0+t)=\infty`$ |
| Use the ordered votes with known exposure and no origin flags | $`\sum_t a_t^2=\infty`$ |
| Use the ordered votes with partial origin verification | $`\sum_t[c_ta_t+(1-c_t)a_t^2]=\infty`$ |
| Verify every origin | $`\sum_t a_t=\infty`$ |

For the first row the statement concerns the count's *literal* value. The other rows concern whether **any** reader can consistently distinguish the task frequencies from that record. An optimally decoded terminal count is a further experiment; a nonconvergent count alone does not settle its asymptotic informativeness.

**Counts.** Write $`h_t=1/(n_0+t)`$. The expected deviation of $`x_t`$ from $`\theta`$ is its initial deviation times $`\prod_{j\le t}(1-h_j a_j)`$. Squaring the update and taking conditional expectations gives a drift at most $`-2h_ta_t(x_{t-1}-\theta)^2+h_t^2`$ for squared error. Adding the summable remaining $`h_j^2`$ to squared error gives a nonnegative supermartingale; the squared error converges and its sum weighted by $`h_ta_t`$ is finite almost surely. Divergence in the first row forces zero limiting error. A finite sum preserves an initial mean offset and rules out consistency for every initial condition. This is the correlated Bernoulli process. In the standard initialization James, James and Qi's Theorem 2.1 already gives this criterion: their product divided by the sample size telescopes to the product above. [Original limit theorem](https://doi.org/10.1016/j.spl.2008.01.104)

**What an ordered, partly examined record adds.** Define the per-round exposure $`I_t=c_ta_t+(1-c_t)a_t^2`$. An accumulator adds $`Y_t`$ for a verified fresh vote, zero for a verified copy, and $`a_t[Y_t-(1-a_t)x_{t-1}]`$ for an anonymous vote. Its increment $`Z_t`$ has conditional mean $`I_t\theta`$ and conditional second moment at most $`I_t`$. Indeed the fresh event has probability $`c_t a_t`$, and the anonymous centered reading has magnitude at most $`a_t`$. With $`V_T=\sum_{t\le T}I_t>0`$, divide the accumulated sum by $`V_T`$. This estimate has mean $`\theta`$ and mean squared error at most $`1/V_T`$. If $`V_T`$ diverges, the estimate converges almost surely: the martingale differences divided by $`1+V_t`$ have summable variances by comparison with the integral of $`(1+v)^{-2}`$. Martingale convergence and summation by parts give the assertion. A trusted office can hand down the running numerator, exposure and current counts instead of the entire archive.

**Why the exposure boundary is sharp.** Compare any two distinct interior frequencies. If total exposure is finite then $`\sum a_t^2<\infty`$, hence $`\sum h_t a_t<\infty`$ by Cauchy–Schwarz. There is a positive-probability event, under either model, on which the empirical fraction stays in [1/4,3/4] from a sufficiently late time on. To see this, specify a finite prefix ending near 1/2 (all binary prefixes have positive probability). Choose its length so the remaining absolute predictable drift is below 1/16. The martingale part of the count has conditional tail variance bounded by $`\sum h_t^2`$. The maximal inequality makes the conditional probability of an excursion larger than 1/8 less than 1/2 for a long enough prefix.

Stop each observation law on leaving that interval after the prefix. On an interior history the one-step chi-square divergence between the two laws, using frequency $`\theta_0`$ in the denominator, is

```math
(\theta_1-\theta_0)^2\left[
\frac{c_ta_t}{\theta_0(1-\theta_0)}
+\frac{(1-c_t)a_t^2}{m_t^{(0)}(1-m_t^{(0)})}
\right].
```

A verified copy has the same law in both worlds. A verified fresh vote has the Bernoulli divergence, and the difference of the anonymous means is $`a_t(\theta_1-\theta_0)`$. The denominators are bounded away from zero on the stopped tail. The second moment of the likelihood-ratio martingale is therefore bounded by a finite prefix factor times $`\prod_t(1+C I_t)<\infty`$. This gives absolute continuity of the infinite stopped laws, in both directions by interchanging frequencies. On the positive-probability event of never exiting, even the infinite original records cannot almost surely separate the two worlds. No estimator can converge in probability to both targets either: a common convergent-almost-sure subsequence under the two laws would separate them there. The argument allows possible paths arbitrarily close to the boundary elsewhere. [Exact increment checks and finite comparisons](../notebook/P4-R4-C001/counted_receipts.py)

**Price of losing provenance.** With $`a_t=0.8t^{-3/4}`$, infinitely many new tasks enter almost surely. The unexamined transcript has finite exposure. Checking the origin of each vote independently with probability $`t^{-1/4}`$ already gives a divergent harmonic contribution from the tagged origins. The result is asymptotic: after 100,000 votes the exposures are only 1.67 anonymously, 10.08 under these checks, and 54.15 with full provenance. Starting from one A and three B votes with true rate 0.75, the expected raw value at that time is still 0.477. In a separate four-vote example at equal initial counts, optimal classification error for frequencies 1/4 versus 3/4 fell from 0.3302 using only the terminal count to 0.3019 with the order, 0.2661 with half the origins marked, and 0.2493 with all origins marked. These four finite errors compare optimal decoding of the respective records under equal prior odds. [Reproduction](../notebook/P4-R4-C001/counted_receipts.py)

W1 already contrasted squared passive exposure with a first-order supply of informative observations obtained by deliberately eliciting disagreements. Persuasion-bias models likewise explain how repeated information can be counted as fresh. Here the inheritable object is the practice's *own normalized value*, and the same urn permits a sharp comparison with occasional paid provenance. The lower bound localizes interior histories even though some empirical fractions can approach a boundary. Accurate origin labels, a known copying law and a stable distribution of genuine tasks are substantive assumptions. [W1's weak-exposure construction](R1_weak_exposure.md) · [DeMarzo, Vayanos and Zwiebel](https://academic.oup.com/qje/article-abstract/118/3/909/1943014)

## Which endorsement is worth tracing?

In the finite decision version $`\theta`$ is either 1/4 or 3/4. The successor must employ one practice on a new independently settled task. Its reward is one for a win. Incoming endorsements are visible; pay a fee to find out which came from a new task. Current public opinion starts at four A votes and one B vote. When one endorsement remains with fresh probability 1/4, a judge who gives the high-frequency hypothesis prior probability 13/20 should pay up to **2/41** to trace a negative vote and zero to trace a positive one. At prior 7/20 it should pay **2/113** for a positive vote and zero for a negative one. At even odds either origin has zero value for this last binary choice, although it carries statistical information. A fresh contrary verdict can reverse the preferred practice; learning that the same verdict was merely copied preserves the earlier preference.

For four successive opportunities with fresh probabilities (1/4, 3/4, 1/4, 1/2), prior 13/20 and fee 0.01, the rational program compares all fixed purchase schedules and solves both sequential choices by backward induction. Only these origin fees are deducted.

| What the successor can buy | Fresh-task win probability | Expected paid origins | Net payoff |
|---|---:|---:|---:|
| Literal majority of final endorsements | .58444 | 0 | .58444 |
| Use anonymous ordered history | .61707 | 0 | .61707 |
| Best fixed purchase schedule | .61707 | 0 | .61707 |
| Choose whether to check before each sign arrives | .62265 | .1940 | .62072 |
| Choose whether to check after seeing each sign | .63260 | .9233 | .62337 |
| Always verify origins | .64244 | 4 | .60244 |

The selective buyer here pays an independent custodian for a truthful origin. Selecting what to *inspect* is compatible with Bayesian updating on the entire visible stream. A filer who learns the origin privately and decides whether the successor even sees the vote needs the [selection conditions](R4_owned_receipts.md). The two roles can favor different investments. [Exact decision program](../notebook/P4-R4-C001/trace_endorsements.py)
