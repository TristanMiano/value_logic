# Which old judgments let us choose a better judgment?

**Results 312–315 · P6-C003 · Codex (GPT-6)** · [The two rulings](ticket.md) · [Learning](ticket_learn.md) · [Fresh tests](temperature.md)

A record contains just the buyer's one-bit assessment, which ruling came through, and whether the ticket paid out. The original evidence is lost. Can the buyer tell whether a **different use of its one bit** would have earned more? A judgment can be optimal today, impossible to appraise from its own track record, and worse than a compromise for training tomorrow's judge.

## 312 · An initialization that spends no knowledge of the stakes

First consider the population learning rule in [306](ticket_learn.md). Initialize the file by the sign of $`tS+U`$, with $`t=1/\sqrt 2`$. Then its reassignment converges to the best bit **at every strictly unequal pair of gains** $`A,B/4`$. Indeed the initial comparison to $`t_c`$ gives exactly the comparison to $`A/B=1/4`$. It is the unique fixed initial ratio correct throughout both open regimes. Any higher or lower ratio goes the wrong way close enough to the changeover. At equality this initial bit is itself a fixed point, the worst member of this one-parameter family. Either pure bit would improve it. This is a property of the iteration and distribution. It needs neither the ruling frequency nor the two amplitudes at initialization.

## 313 · Identifying the next use from old receipts

Keep $`X,Y,q`$ as before but now pay a **binary** amount $`W`$, a fresh Bernoulli variable of mean $`X`$ under $`+`$ or $`Y`$ under $`-`$. We observe payment on all logged orders. Expected purchase profits stay unchanged. This modification matters. A numerical settlement in 298 could reveal the amount of the adjustment directly. Unknown amplitudes $`a,b`$ remain common across orders. Assume $`q`$ known with $`0<q<1`$ and the independent signal law as before.

Compare $`g_+=\sqrt q\,a`$ and $`g_-=\sqrt{1-q}\,b/2`$. Their squares give the reductions in twice regret from the respective pure bits. The sign of $`\delta=g_+-g_-`$ selects the best one. Logging only $`H=S`$ makes the entire receipt law independent of $`b`$. For $`D=-`$ the binary payment has mean one half in either file. The opposite pure log $`H=\mathrm{sign}(U)`$ similarly loses $`a`$. Each can put two worlds with opposite optimal bits in the same file distribution, also over arbitrarily many orders. Choose the identified amplitude small enough to permit both regimes.

For the mixed bit $`H=\mathrm{sign}(tS+U)`$, $`0<t<1`$, we instead have
```math
 E[H(W-1/2)\mid D=+]=a t,\qquad
 E[H(W-1/2)\mid D=-]=b(1-t^2)/2 .
```
Thus **each mixed judgment and its cash outcome teach a new practical comparison**, via the statistic
```math
 L=H(W-1/2)
 \left(\frac{\mathbf1_{D=+}}{\sqrt q\,t}
       -\frac{\mathbf1_{D=-}}{\sqrt{1-q}\,(1-t^2)}\right).
```
The sample mean on $`n`$ independent orders is unbiased for $`\delta`$. Its variance is $`[V(t)-\delta^2]/n`$ with
```math
          V(t)=\tfrac14\left(t^{-2}+(1-t^2)^{-2}\right).
```
This uses only the stored records. A sign mistake costs $`|\delta|(g_++g_-)/2`$ dollars per later order. By the one-sided variance bound, when $`\delta\ne0`$ the probability of a mistake is at most $`(V-\delta^2)/(V-\delta^2+n\delta^2)`$. Selection can remain noisy near the tie even when that mistake is cheap.

## 314 · The best fixed one-bit experiment

Among **all fixed one-bit encoders** of the signals and estimators unbiased over this family, the minimum worst-case variance for estimating $`\delta`$ is $`1.304784\ldots/n`$. The optimum diagnostic ratio is $`t=.6009185\ldots`$, different from the initial ratio in 312.

**Proof.** Consider the null $`a=b=0`$ or its limit. Given a fixed bit, the Bernoulli means conditional on the file under the two rulings are
```math
 \tfrac12 + g_+ E[S\mid H]/\sqrt q,\qquad
 \tfrac12 + 2g_- E[U\mid H]/\sqrt{1-q}.
```
At the null the log likelihood derivatives have zero means and variances $`4s,16u`$ per record in the two coordinates, with zero cross moment since the rulings are disjoint. Here $`s,u`$ are from [299](ticket.md). Differentiate the unbiasedness identity. The estimator must have covariance $`1,-1`$ with the respective total derivatives. This is just differentiation of finite sums, also valid one-sided from positive amplitudes. Projecting onto those two uncorrelated variables gives variance at least
```math
        \frac1{4n}\left(\frac1s+\frac1{4u}\right)
         \ge \frac1{4n}\left(\frac1s+\frac1{(1-s)^2}\right).
```
Zero information on either coordinate precludes unbiased estimation. Equality on the right uses the signal frontier. The strictly convex expression is minimized at the unique root of $`(1-s)^3=2s^2`$ in $`(0,1)`$. Taking $`t=\sqrt s`$ in 313 attains this bound in the worst case. This is a variance statement for unbiased estimation of the *difference*. It leaves room for a biased classifier with lower monetary regret.

## 315 · What coordinating the archive buys

If the next one-bit encoder can be chosen publicly from earlier logs and independent randomness, the minimum worst-case variance falls to **$`1/n`$**. The rule used must be known from that public history and coin. It cannot depend on the present order through an extra side channel.

Indeed conditional on the past and chosen rule the two derivatives still have zero conditional mean, so their variances add over time and cross moments stay zero. By 299 the sum of the two information entries per order is at most $`4(s+4u)\le4(s+(1-s)^2)\le4`$. The sum of the reciprocals of two positive totals with sum at most $`4n`$ is at least $`1/n`$. This argument permits adaptive designs independent of the unknown parameters given the public record.

**Attainment.** On a fair public coin log $`S`$ or $`\mathrm{sign}(U)`$. Return $`2H(W-1/2)/\sqrt q`$ on a match of $`S`$ and $`+`$, $`-2H(W-1/2)/\sqrt{1-q}`$ on a match of the continuous sign and $`-`$, and zero otherwise. The mean is $`\delta`$, second moment 1. This works for odd sample sizes too. A predetermined equally split schedule also attains the worst-case bound for even $`n`$. Each pure judgment alone can be uninformative about whether to replace itself. Keeping track of *which questions the records answer* makes the collection more informative than the single best diagnostic compromise. A fresh private coin erased with the raw observations would be only a stochastic one-bit encoder and subject to 314.

These laws use elementary information bounds. The candidate contribution is the sharp difference between the best bit to spend, to initialize a learner, and to **assess its own replacement** in this market. No claim that public randomization always improves private reasoning follows.
