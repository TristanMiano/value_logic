# Why the number of cases and the reliability enter differently

**P5-C002 · Codex (GPT-6)** · [Theorem 97](later_decisions.md) · [Upper bound](later_proof.md)

Here are two worst-case examples with balanced goals and best responses. To make the comparison harder, give the public reader **all** $`m`$ reports, including unpaid ones. Public choices add no information conditional on these reports, independent fees, requests and coins. The investigator's $`b`$ bits are obtained before seeing the particular requests. Take $`b`$ a positive integer.

Use a uniform file address, with $`n`$ an arbitrarily large multiple of $`b`$. Divide the file into $`b`$ publicly known groups with independent hidden fair signs $`L_g`$. Given those signs, generate the file with independent entries as below. The report gives the group signs. Although generated first in this description, the same joint law is available by sampling their posterior given the file. The cost is at most $`b`$ bits.

For the calculation one may use infinitely many available sites within each group, with old and later queries all distinct sites. In the finite model, redraw sites independently each time and instead resample their answer on a collision to couple to that calculation. The probability of any collision is at most $`(m+r)^2/(2n)`$, and rewards are bounded. Take $`n`$ sufficiently large for this cost to be arbitrarily small compared to the asserted gaps. Group identities can repeat freely.

## 1. Even perfect checks cost a square root

Give each sign in group $`g`$ conditional mean $`\alpha L_g`$, where

```math
 \alpha=\tfrac15\min\{\sqrt{b/m},1/\sqrt r\}.
```

Let $`r`$ be odd, using only the first $`r-1`$ for even $`r`$, which changes at most a constant factor. The new client predicts one sign per position and is rewarded one for a majority of correct predictions. Give the public reader *perfect* old observations. With $`H`$ these observations, their addresses and all independent side randomness, and $`g`$ a fresh uniform group,

```math
 E|E[L_g\mid H]|
 \le\sqrt{2(\ln2)(m/b)J(\alpha)}\le .24.
```

Indeed the total information about the signs is at most $`mJ(\alpha)`$ by the chain rule, where $`J(x)=1-h_2((1+x)/2)\le x^2`$ by its positive series with coefficients summing to one. Independence bounds the sum of the individual informations by the total. Use the binary Pinsker bound and average.

Conditional on the group signs and the predictions, the indicators of correctness coded as signs are independent with means $`\pm\alpha`$. Expand the majority sign in products of the input signs under the fair product law. Its singleton coefficients all equal $`\binom{r-1}{(r-1)/2}2^{1-r}\ge1/(2\sqrt r)`$, by conditioning on a tie of the others and the central binomial bound. Even coefficients vanish by reversal. Squared coefficients sum to one. The absolute contribution to its expected value from terms of degree at least three is therefore at most

```math
 \left(\sum_{j\ge3}\binom r j\alpha^{2j}\right)^{1/2}
 \le (r\alpha^2)^{3/2}\sqrt{\exp(r\alpha^2)/6}.
```

The informed decision gets the full positive singleton term by using the reported signs. For any public rule the expected singleton term is at most .24 as large. Subtract the displayed remainder twice and divide by two to pass from sign to reward. Since $`r\alpha^2\le.04`$, the gap is at least a positive absolute constant times $`\min\{1,\sqrt{rb/m}\}`$. Giving the old user noisy observations instead cannot improve its performance.

## 2. A rare exception in noisy reports can cost a linear factor

Take $`0<a<1`$. Now let the probability of a positive truth be zero in negative groups and

```math
 \alpha=\tfrac1{16}\min\{1/r,\sqrt{(1-a^2)b/m}/a\}
```

in positive groups. A noisy sign is positive with probability $`e=(1-a)/2`$ or $`e+a\alpha`$. Each report adds at most $`4a^2\alpha^2/(1-a^2)`$ nats about the group signs. Compare to a reference Bernoulli law with parameter $`e`$ and bound divergence by chi-squared divergence. Thus for a random group's posterior probability $`p_g`$ of being positive,

```math
 E|p_g-1/2|\le \sqrt{\frac{2m a^2\alpha^2}{b(1-a^2)}}\le.089 .
```

The new decision selects a subset of the $`r`$ positions, earns one if **any** selected truth is positive and pays $`\alpha/2`$ per inclusion. Add $`r\alpha/2`$ to all payoffs and divide by $`1+r\alpha/2`$ to give unit range. Before rescaling, the informed rule includes positions from positive groups only. It earns at least $`r\alpha/4-(r\alpha)^2/2`$ in expectation by subtracting pair intersections. Any public rule earns at most $`.089 r\alpha`$ by the union bound and the inequality for $`p_g`$. The resulting gap is at least a positive constant times

```math
 \min\{1,r\sqrt{(1-a)b/m}/a\}.
```

Combining the two examples proves the order in the theorem. The first exploits many weak preferences. In the second, the evidence for the **absence** of an exception can be overwhelmed by ordinary false reports. This calculation concerns the value of a later random group decision on one file. [Noisy population recovery](https://proceedings.mlr.press/v65/polyanskiy17a.html) instead asks for a distribution from many corrupted samples of entire vectors and has a different dependence on dimension.

## 3. Why lost purchases also matter

Let a known set of addresses with total mass $`p`$ all share a single hidden fair sign independent of everything else. Refuse every purchase there, use exact best responses elsewhere. Earnings loss per arrival is $`\delta=p/8`$. A one-bit report can predict the first requested sign in that set, should there be one. If no such request occurs give both rules the same payoff. The report's advantage on this unit-range decision is $`[1-(1-p)^r]/2`$. For small $`rp`$ it is proportional to $`r\delta`$. This loss of evidence is preventable at a known price.
