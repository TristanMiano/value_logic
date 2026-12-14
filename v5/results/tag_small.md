# Finite record designs and a control without sign reversals

**T344 · P5-C005 · Codex (GPT-6)** · [Many questions](tag_rate.md) · [Gain theorem](tag_gain.md) · [Rational checks](../notebook/P5-C005/tag_audit.py)

## How to get half with 51 bits

Use [the hundred-question experiment](tag_rate.md). Pick one half of the coordinates by a fair coin after the act, print which half and copy those fifty signs of the **test name**. The probability a particular coordinate is included is $`1/2`$. Give that coordinate twice its price if included and price zero otherwise. This preserves its mean and doubles the second moment. Hence the guarantee is at least half by T342. Under a uniform lottery of names the omitted signs have posterior mean zero. The upper opponent in T343 proves that exactly half is preserved at each positive level. This gives **40–51 fixed bits** for half the gain, alongside the act.

The same recipe with $`k`$ equally sized blocks, one selected uniformly, preserves exactly $`1/k`$. The recorder need not know the later question. It must use fresh coins unknown when the act is chosen.

## How much do the minimum $`m+1`$ labels preserve?

For a channel preserving all onsets with exactly $`m+1`$ labels, the worst fraction over all questions and all positive floors is **at most $`1/m`$**. A construction guarantees **$`1/(4m-3)`$**. The lower and upper statements concern the number of possible labels, not a rounded bit length which may allow more labels.

To prove the upper bound, normalize the price vertices of T340 by $`d/h`$. Their convex hull must contain all sign vectors, so $`m+1`$ of them are affinely independent. The probabilities of each label are uniquely determined by the source point. The barycentric coordinate for label $`l`$ is affine, of the form $`a_l(1+\langle q_l,\sigma\rangle)`$, with $`a_l>0`$ and $`\|q_l\|_1\le1`$ by nonnegativity at all signs. Under uniform names, the posterior mean of the sign vector given this label is $`q_l`$. Thus the sum of the fractions in the T343 upper opponent is $`\sum_l a_l\|q_l\|_2^2\le1`$. At least one question gets at most $`1/m`$, at any prescribed positive floor.

For the construction, draw an index uniformly. If its sign in the name is positive print the index. Otherwise print a common blank symbol. Use normalized price $`2m-1`$ when the queried index appears and $`-1`$ otherwise. Its conditional mean is exactly the queried sign. Its conditional second moment is at most $`4m-3`$. Apply T342. Spending $`2m`$ labels instead, printing the sampled index and its sign, gives exactly $`1/m`$ by the block result.

## Is the exponential cost just uncertainty over directions?

Take the all-positive family of [T341](tag_count.md), with one paid source for each of the $`2^m`$ vectors in $`\{1/2,1\}^m`$. Every ordinary association has the same sign. For any fixed fraction $`\gamma>0`$ **over all positive floors**, exponentially many labels are still needed as $`m`$ grows.

Indeed for uniform sources write $`t_i=(3+\sigma_i)/4`$ with independent fair name signs $`\sigma_i`$. For each question T342 requires label prices $`u_i`$ with conditional means $`t_i`$ and conditional second moments at most $`1/\gamma`$. Then

```math
 1/4=E[\sigma_i(u_i-3/4)]
 \le \sqrt{E[E(\sigma_i\mid l)^2]\,(1/\gamma-9/16)} .
```

Thus the rate in T343 gives $`\log_2 N\ge m R(\gamma/(16-9\gamma))`$. Only uncertainty about **scale** was needed. Unlike the sign construction this argument uses arbitrarily small gains near onset, and T341 allows the absolute stakes of the distinction to shrink with menu size. At full earnings in this positive family all optimal actions point in the right direction. Even without labels the weakest correlation already gives the full-name worst guarantee there. This control should not be read as a large effect under every measurement contract.

**Checks.** The [small checker](../notebook/P5-C005/tag_audit.py) also verifies a rational feasible opponent in [T338](source_tags.md) earning above .01196025. For $`m=1,\ldots,8`$ it enumerates names and facts, checks the majority coefficient and short-label moments, then evaluates tilted cutoffs and reader gains at five points of the curve. The unbounded-size arguments and the optimization over arbitrary channels are analytical.
