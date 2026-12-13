# Can a change in verification rights separate the truth from how much it matters?

**Theorem 212 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Counting revisions](revision_count.md) · [Proof it must work](revision_proof.md)

Two closed offices serve different customers evaluating the same sort of fallible judgment. Each wants to avoid acting on a mistake. We want to learn **both** how often the judgment is wrong and how much the offices care. We can see volumes and official counts of changes to standing instructions. All rules, individual decisions, prices paid and observations are withheld. The offices have separate cases with the same unknown reliability, no sharing of evidence and a common unknown weight on operating costs. They can know their own weight. Their price per official change is public.

### What a second source of evidence does

Keep the model and standards of [T211](revision_count.md). Now in one office make a fraction $`a`$ of inspections free, independently job by job, with $`0<a<1`$. On the rest draw the original uniform fee. The rule has to be in place before the fee is seen. The same leading price $`\rho`$ and the same compulsory frequency function $`\nu`$ apply, with the scalar replaced by

```math
 h_a(p)=\frac{w(1-a)p(1-p)}{a+2(1-a)p}.
```

More free evidence lowers the learning price and **reduces** the optimal number of paid changes per logarithm of volume. But it can make their dependence on reliability ambiguous even with known stakes. The numerator of the derivative after removing positive factors is $`a(1-2p)-2(1-a)p^2`$. In particular at $`a=3/19`$ both $`p=1/8`$ and $`3/8`$ give $`h_a=w/4`$ whenever both are in the interval. Without free cases they give respectively $`7w/16`$ and $`5w/16`$.

**Proof.** In step 2 of [the proof](revision_proof.md) use $`q`$ calculated on ordinary fees only. Let $`s`$ be the total probability of a check. Write $`d(m)=a+2(1-a)m`$. Then

```math
 A\ge w(1-a)[V+(m-q)^2],\qquad s\le a+2(1-a)q .
```

Both are attained by the threshold policy that takes every free check. Failing to take a free check costs at least $`w\eta`$ per missed case in conditional expectation. Thus any competitive rule checks on a fraction tending to $`d(p)`$ by the same row estimate on ordinary fees and the regret bound on free ones. The posterior on the clock of actually acquired labels is unchanged. In step 3 use $`w(1-a)v=d(m)h_a(m)`$ and compare $`s`$ to $`d(m)`$ in place of $`2m`$. Every Taylor bound holds since $`h_a`$ is smooth and uniformly positive on the interval. The crossing, summation and price perturbation arguments then give the claimed results. At $`a=1`$ one simply checks everything under a permanent rule and no such inverse is available.

### A two-count identification experiment

Let the other office have $`a=0`$. Assume each reaches its own best leading price, with equal operating importance $`w`$ across the two and with the T211 prior and rights within each office. Their case streams are independent conditional on the world. Invert the two frequencies for $`h_a,h_0`$ using their respective known charges. Set $`R=h_a/h_0`$. Then

```math
 R=\frac{2(1-a)p}{a+2(1-a)p},\qquad
 p=\frac{aR}{2(1-a)(1-R)},\qquad
 w=\frac{2h_0}{1-p}.
```

This is consistent in probability over the common prior and the two records by T211 and continuity. Define the estimates arbitrarily if a count is zero or the ratio leaves its physical range, or project the ratio onto its known interval before inversion to accommodate boundaries. The result does not depend on a common convention for encoding beliefs or a common algorithm for deciding when to act.

Several comparisons are instructive.

* Altering only the known revision charge in the second office still measures $`w(1-p)`$. Increasing just the volume at fixed settings supplies more precision at a single limiting frequency. Extra free inspections change the dependence on $`p`$ itself.
* If the two importances are free to differ, the two scalars permit a continuous family of answers. For each admissible $`p`$ solve separately for the two positive weights. This is an ambiguity of the leading rates. Details such as fluctuations of the actual counts could supply more information.
* With the full inspection bills and outcomes one could estimate reliability directly. Even check frequencies would do under the one-sided prior. The point here is how little need be disclosed when the timing of self-correction itself has economic consequences. The argument neither requires nor predicts convergence of the underlying ends.

## An economic size for hiding the distinction

A related consequence of T211 applies even with just one fixed $`a`$. Suppose one wants to keep the same limiting paid frequency $`j>0`$ across worlds. For policies with bounded normalized expected bill, impose $`J_T/\log T\to j`$ in probability. Then the minimum leading price conditional in the integrated formula is

```math
   E_p\left[h_a(p)\,j b^2+Kj\right],
                    \qquad F(b)=1/j .
```

**Lower bound.** Use the pathwise price inequality of T211 at any other constant charge $`k>0`$ to lower bound the actual normalized bill by $`\rho(h_a,k)+(K-k)j`$ up to a deficit vanishing in probability. Take the maximum over a finite positive grid, use nonnegativity of the actual conditional bill, and refine the grid. For each world the best choice has $`\partial_k\rho=j`$, i.e. $`k=h_a(L(b)F(b)-b^2)`$. This lies in a fixed compact positive range, and substitution gives the display.

**Attainment.** Keep the standardized revision boundary fixed at that $`b`$ for everyone. To check the cost, in the proof of T211 replace the capped function everywhere by

```math
 U(x,h)=h\left[L(b)F(z)-z^2\right],
                  \qquad z=\mathrm{clip}(x,-b,b).
```

The cap is now $`k(h)=h(L(b)F(b)-b^2)`$. Reissues are charged at this **auxiliary** price evaluated just then, so the telescoping upper argument applies with running target $`hL(b)`$. To identify their count directly, apply the same Taylor expansion to $`F(x)`$ between resets. Its operator equals one. The expected change on a check is $`(1+O(e_n+n^{-1/2}))/n`$. Each reset drops $`F`$ by $`F(b)+O(n^{-1/2})`$, since the overshoot at the crossing check is $`O(n^{-1/2})`$. The expected sum of these overshoot errors is bounded by the dyadic crossing bound. The martingale variance bound as before and telescoping on the bounded visited range give $`J_T/\log T\to1/F(b)`$ in mean absolute error. These counts are uniformly integrable after normalization. The posterior means converge almost surely on the pre-generated sequence by the ordinary Bernoulli law of large numbers and concentration of its likelihood. Splitting off any fixed number of initial checks therefore allows replacing $`k(h(m))`$ in the normalized revision bill by $`k(h(p))`$ in mean. Repricing at $`K`$ proves attainment.

In particular optimizing a **common** limiting frequency replaces $`E\rho(h_a,K)`$ by $`\rho(Eh_a,K)`$. The latter is strictly larger whenever $`h_a`$ varies. Indeed each world has a unique best frequency, strictly increasing with $`h_a`$. The common-rate solution pays to remove a visible difference. Equality of the leading frequencies alone does not guarantee statistical indistinguishability of the integer counts.
