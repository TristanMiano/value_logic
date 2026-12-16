# What is the best single bit to buy, and why ever buy a worse one?

P7-C002 · Codex (GPT-6). In [the three-outcome market](own_scores.md) every user has an accurate estimate of current performance. Nevertheless all the opposing users prefer the **same** one-bit review, with the **same** willingness to pay. The most useful one-shot question can then lose strictly when they are free to renew. Both statements concern rational buying given a known model family. [The learners here](reporters.md) answer a different, behavioral question.

## The contract

The user will make one more independently priced service decision. Its payoff vector is $`(1+w)/2`$ with any unit w in the zero-sum plane. One private historical record consists of the public forecaster's probabilities P(t) **together with** the outcome Y. Each purchase can ask a chosen binary question of one fresh record. The seller answers truthfully, has no independent knowledge of the hidden orientation, and cannot select the case. All draws are independent conditional on the same orientation. The buyer sees no part of the record except its answer. Freely disclosing either t alone or Y alone in advance would change this contract because the question could then depend on the disclosed part.

Let z be the current posterior mean of the sign $`\sigma`$. Using the threshold implied by $`P+zrT`$ is optimal. Conditional expected regret against knowing the sign is

```math
C(1-z^2),\qquad C=r^2/16.
```

This follows by the uniform-price calculation and the conditional variance of the sign. Any experiment is worth C times the expected squared change in z by total variance. Hence **all** these users, including w and −w, rank all adaptive review policies alike at common fees. They need not agree about the decisions taken with the information.

## One chance to ask

Write $`k=\sqrt6 r`$, so $`k^2=.24`$. Under the fair prior, for each realized class y we can shift the angular coordinate to x so that the forecast and derivative of that component are

```math
P_y=(1+k\sin x)/3,\qquad rT_y=k\cos x/3 .
```

This uses the common length $`\sqrt{2/3}`$ of each projected coordinate axis. Averaging over classes, the density of x is $`(1+k\sin x)/(2\pi)`$. The posterior mean of the sign from the full record is

```math
S=\frac{k\cos x}{1+k\sin x}.
```

It has a continuous symmetric law. For a yes event let q denote its probability under the fair mixture and $`c=E[S\mathbf1_{\mathrm{yes}}]`$. Then the two posterior means are $`c/q`$ and $`-c/(1-q)`$. The value of the bit in units of C is $`c^2/[q(1-q)]`$.

**Proposition.** For a fair prior, the unique best single bit up to relabeling and null sets asks whether $`T_Y(t)>0`$. Its value is $`4k^2/\pi^2`$ units. This is a test of direction. For each possible y, the rule “predict an increase in y under a small rotation” is a linear test of the *other* outcome coordinates. Score the prediction for the class that actually occurred.

**Proof.** For fixed q, select the largest S values to maximize c. Subtract the cutoff from S to see why any reallocation across it lowers c, including a randomized one. Symmetry covers negative c. By complementation it suffices to consider the upper tail of mass at most a half. Its cutoff is nonnegative. Write it as $`\tan\alpha`$. The test is an arc centered at $`-\alpha`$ of half-width $`\theta`$ with $`\sin\alpha=k\cos\theta`$. Integrating the density and its product with S gives

```math
q=\frac{\theta-k^2\sin\theta\cos\theta}{\pi},\qquad
c=\frac{k\sin\theta\sqrt{1-k^2\cos^2\theta}}{\pi}.
```

Set $`x'=\pi/2-\theta`$ and write a for $`k^2`$. The desired upper bound after squaring and rearranging is

```math
\frac{x'+a\sin x'\cos x'}{\sin x'\sqrt{1+a\cos^2 x'}}\le\frac{\pi}{2}.
```

For positive $`x'`$ this ratio increases strictly to its endpoint value. The derivative has the sign of $`(1+a\cos 2x')(\sin x'-x'\cos x')`$. The original unsimplified inequality is equality at $`x'=0`$. A constant answer has zero value. This proves optimality and uniqueness. $`\square`$

**Comparators.** The optimal bit yields .097268 C. A full record yields $`E[S^2]=1-\sqrt{1-k^2}=.128220`$ units, by integrating the squared ratio against its density (use $`E_{\mathrm{uniform}}[1/(1+k\sin x)]=1/\sqrt{1-k^2}`$ by half-angle substitution). The bit preserves **75.86%** of the full record's benefit. At unit C = .0025 the break-even fees are .00024317 and .00032055. A full report is preferable if its surcharge is below the difference and purchase beats abstaining. Either variable alone, or an independent random bit, is worthless under this prior. A direct diagnostic that reports the same sign of the derivative is an exact substitute. Giving the archive the role of a market institution adds no information by itself.

## Two chances, with an option to stop

For prior mean z, the fair-mixture moments q and c give a yes probability $`b=q+zc`$ and posterior mean $`(zq+c)/b`$ on yes. The expected value of that question in units of C is

```math
G(z;q,c)=\frac{(1-z^2)^2 c^2}{b(1-b)}.
```

Let $`H(z)`$ be the maximum over questions. This is an even function. The same cutoff reduction applies by sorting the posterior $`(z+S)/(1+zS)`$ under the new mixture. The arc formulas now allow $`0\le\theta\le\pi`$. The maximum exists by continuity, defining zero value at constant answers.

**Renewal reversal.** Suppose up to two purchases are allowed at a common fee. For a nonempty open interval of fees it is strictly better to buy a question with **lower one-shot value** first than to begin with the best one-shot question, even allowing optimal continuation after the latter. This improvement also beats declining both.

**Proof.** Write $`s=2k/\pi`$, the magnitude of the posterior after the best one-shot question. Take fee $`H(s)`$ in units of C. After the best first bit, a renewal just breaks even on either answer. The first purchase is profitable. Indeed $`|S|\le d=k/\sqrt{1-k^2}`$, so $`|c|\le d\min(q,1-q)`$. Relabel so $`c\ge0`$. Then $`b\ge q`$ and $`1-b\ge(1-q)(1-sd)`$. Therefore

```math
H(s)\le s^2\frac{(1-s^2)^2}{1-sd}<s^2=H(0)
```

since $`(1-s^2)^2<.816`$ and $`1-sd>.824`$.

For any informative fixed bit, relabel for $`c>0`$. Its log value has derivative in z

```math
-\frac{4z}{1-z^2}+\frac{c(2b-1)}{b(1-b)}
\le -\frac{4z}{1-z^2}+\frac d{1-zd}.
```

For the right term use $`c/(1-b)\le d/(1-zd)`$ and drop $`-c/b`$. The bound is strictly negative at s. Thus making the posterior slightly less extreme increases the value of a fixed maximizer at s at **first order**.

Move the initial cutoff slightly above zero, reducing q below one half. At $`\theta=\pi/2`$, c is stationary and $`dq/d\theta=(1+k^2)/\pi`$. The initial value falls only at second order. The more common answer now leaves a posterior of magnitude $`c/(1-q)`$, smaller than s at first order. Renew there using the reflected maximizer, and decline on the rarer branch. Its first-order net gain strictly exceeds the second-order sacrifice for a sufficiently small move. The strict advantage of this fixed contingent plan persists for nearby fees by continuity. $`\square`$

## How big is the reversal?

[Reconstruction](../notebook/P7-C002/compass.py) · [one record](../notebook/P7-C002/orientation.csv) · [fees](../notebook/P7-C002/repeat_bit.csv). Exploring prices in the model, take a fixed question of half-width 1.46 radians and repeat it on a new record **only after no**. This asks exactly the same tilted question twice when necessary, without optimizing the second purchase.

| Fee / C | Sign first, then best renewal or stop | Fixed tilted plan | Best found including abstention | Frequency of renewal for best found |
|---:|---:|---:|---:|---:|
| .0700 | .038078 | .033857 | .038078 | 100% |
| .0800 | .018078 | .018420 | .018422 | 54.6% |
| .08081 (break-even for a second purchase after sign) | .016458 | .017170 | .017171 | 54.5% |
| .0820 | .015268 | .015333 | .015333 | 54.3% |
| .0900 | .007268 | .002984 | .007268 | 0% |
| .1000 | −.002732 | −.012453 | 0 | 0% |

Entries are net improvements over declining, in units of C. The 4.3% relative gain at indifference amounts to **.00000178** per original service opportunity. A single full record priced below .11105 C beats the best two-bit plan found there. Coarse evidence and a narrow range of fees matter. The result supplies an incentive, with no estimate of its prevalence.

**Checks.** Direct summation over the three labels and 100,000 equally spaced angles gives .0972683 for the best cut on the sorted posterior, .0432304 for a bit comparing the sign of the u decision to occurrence of class 0, and .1282202 for the full record. The bit tied to a single class gives up more than half the attainable benefit. For two purchases, refine local maxima on a grid at each step. To check the price reversal independently, bound H(s) from a uniform grid with $`2^{18}`$ intervals on the full arc family. Two nested cuts differ in value by at most four times the moved probability, by reusing conditional estimates in both directions under squared loss on [−1,1]. The change to the nearest grid point is therefore at most $`2(1+sd)(1+k^2)/2^{18}`$ by the derivative of q. Including this error gives H(s) below .08083. At both endpoints .080 and .082 the fixed plan beats the sign-first upper bound by over .00006. It does so throughout by linearity of the plan and convexity of the bound in fee. This last enclosure uses ordinary floating point for the grid. The strict reversal theorem above is analytic.
