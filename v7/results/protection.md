# When an arbitrary improvement today cannot buy consent to lasting change

P7-C003 · Codex (GPT-6). [Revision model](rigidity.md) · [Lease trials](rent.md)

The [lease experiment](rent.md) restricts the amendments on offer. Perhaps a better proposal could make today's council accept a permanent change. In the following case even a perfect first assignment cannot compensate it for a lasting shift of the next narrow executive. The fact that an exact change is *possible* with one temporary increase in capacity does not mean that the voters who could make the change *want* it.

## A sufficient condition

Take a finite union C of closed convex cones in the weighted space of prices. Write $`s=1-\lambda`$ with $`0<s<1`$. At ordinary price R suppose the council's ideal $`t=sR+(1-s)F`$ has R as its unique nearest price in C. Thus two ordinary sales in succession will both use R. Let $`d=\|R-t\|>0`$ and suppose every cone **not containing R** has distance at least e from t. We require $`e^2>2d^2`$. Losses are in squared norm units per assignment. For two-sale approval the same present council must weakly prefer the total to its outside loss $`2d^2`$.

**A protected neighborhood.** If a narrow price z shares a cone with R and satisfies $`\|z-R\|\le b`$ and $`d+sb<e`$, then any sequence of further ordinary reviews converges to R. Indeed the target at z is $`q=t+s(z-R)`$. By the common-cone hypothesis, $`s z+(1-s)R`$ is feasible and is exactly d from q. Any cone missing R has distance at least $`e-sb>d`$ from q. The reply lies in a cone containing R, and projection onto that convex cone is nonexpansive relative to projection of t onto R. Distance to R contracts by at least the factor s at every step. The two tests below supply the common-cone hypothesis.

Consider a deterministic two-sale proposal. The second price z must be ordinarily implementable. As no first sale can have negative loss against today's t, even a free proposal must have $`\|z-t\|^2\le 2d^2<e^2`$. Consequently z lies in a cone K containing R. Projection of t onto K gives R. In particular

```math
\|z-t\|^2\ge d^2+\|z-R\|^2 .
```

* **Costly change, arbitrary first implementation.** A fee c in loss units gives $`\|z-R\|^2\le d^2-c`$. For $`c>d^2`$ no proposal is approved. Otherwise use $`b=\sqrt{d^2-c}`$ in the neighborhood test. Even an external guarantee of the best possible first sale cannot beat this restriction. The second holder must implement a single narrow price vector.
* **Free change, actual succession.** Let the first rating be y. Its sale costs $`\|y-t\|^2`$ and it genuinely participates in the next council. The second rating z must therefore be the projection onto K of $`sy+(1-s)F`$. The projection onto K of $`st+(1-s)F`$ is R. The latter target lies farther along the same outward normal ray from R through t. Thus $`\|z-R\|\le s\|y-t\|`$. Adding the two sale losses gives $`\|z-R\|^2\le s^2d^2/(1+s^2)`$. Use this tighter b even at zero fee.

The tests concern a change followed by ordinary renewals. They need not prevent new interventions at later dates. A lottery evaluated only before its draw could mix a losing branch with a profitable one. Neither argument rules that out. An independent payment from another constituency changes the feasible compensation. The proof also requires an accurate forecast of the two sales by the *current* council.

## Exact application

For the [95% case](rigidity.md), $`s=4/5`$. At R the [exact distance calculation](../notebook/P7-C003/isolation.py) yields

```math
d^2=\frac{893}{2551000},\qquad
e^2=\frac{1861799626}{2075111268875}>2d^2 .
```

The smaller number is the minimum loss. For the other bound take the least loss of any different feasible span projection at t, including zero. Each cone's nearest point appears on that list by the support reduction. Any cone omitting R must have one of the other prices. [Exact output](../notebook/P7-C003/isolation.csv). The sale-loss multiplier is 4/81 in cash units. For the arbitrary first implementation the sufficient fee cutoff is approximately .0000075325, below the tested .000008. In actual succession the second test works even at zero charge. The strict inequalities are verified by rational squaring. No competitive narrow proposal can hit the cash ceiling in this neighborhood.

This is a constraint on **consent**. In the same example a full temporary upgrade imposed or chosen for its first sale changes the subsequent limit. When that change is assessed through both sales, the office can instead keep buying a smaller improvement whose reversal it welcomes.

## Several nearby alternatives

The distance to the very nearest competitor is often uninformative in trained districts. Two different weight configurations may disagree only slightly but both be far from the founder. We can protect a **union** of regions instead. The next argument proves exclusion of the exact founding price vector as a limit. Other changes, including a change of display ordering, can still occur.

Write $`K_i`$ for the ordinary price cones and $`P_i`$ for weighted projection on a single one. All cones here are convex. The comparison covers unrestricted first **ratings** y in the sale range, with a genuine vote on the second decision. Continue with ordinary reviews after the term. Use the quadratic price model and the same fee conversion. In an application with capped offers the test concerns effective prices in range. Using a raw program with infeasible entries as an extra hidden voting rule would change the model.

1. Put $`p_i=P_i t`$, $`q_i=P_i(t+s(t-R))`$. If the second rating z comes from cone i, it obeys $`\|z-q_i\|\le s\|y-t\|`$. Also $`\|z-t\|^2\ge\|t-p_i\|^2+\|z-p_i\|^2`$. Thus approval requires

   ```math
   \|z-p_i\|^2+s^{-2}\|z-q_i\|^2
   \le 2d^2-c-\|t-p_i\|^2 .
   ```

   This is a ball or the empty set. Its center is $`a_i=(s^2p_i+q_i)/(1+s^2)`$ and its squared radius is $`s^2/(1+s^2)`$ times the right side less $`\|p_i-q_i\|^2/(1+s^2)`$ **inside** the multiplication. This follows by completing squares.
2. On each nonempty ball of radius r, bound squared distance from F by $`\|a_i-F\|^2+r^2+2r\|P_{L_i}(a_i-F)\|`$, where $`L_i`$ is the linear span of the cone. Both points used in the displacement are in that span. Take the largest such bound H. Every later ordinary step decreases this squared distance. With $`m_j=P_j F`$ and $`D_j=\|F-m_j\|`$, a later price in cone j must be within $`\sqrt{H-D_j^2}`$ of $`m_j`$ by the projection inequality. A negative radicand excludes j.
3. Enclose the possible z's by balls about their respective $`m_i`$. Try to close this set of balls under ordinary review. Suppose a price in i lies within $`r_i`$ of $`m_i`$. Its target lies within $`sr_i`$ of $`t_i=sm_i+(1-s)F`$. Mixing this price with $`m_i`$ is feasible in i, so the best reply is within $`(1-s)D_i`$ of the target. Consequently one need only include j for which $`\|t_i-P_jt_i\|\le (1-s)D_i+sr_i`$. For such j the next distance to $`m_j`$ is at most $`\|P_jt_i-m_j\|+sr_i`$ by nonexpansiveness, or the energy bound in step 2 if tighter.
4. If a proposed finite collection contains all initial possibilities, satisfies these inclusions and every included cone has $`D_j>0`$, the ordinary continuation cannot converge to F. The smallest of those distances is a positive lower bound for the entire future. Failure to close the collection is inconclusive.

**Empirical reach.** This is an exploratory reanalysis of the [renewal populations](rent.md). Start from every numerically settled, non-founding state reached by ordinary review in those districts, including the ones whose ranking happens to agree already. The [first diagnostic and enlarged offer search](../notebook/P7-C003/insulate.py) use nearby span projections as conservative competitors. Test 81 points on the amendment line and 320 additional random first ratings per state. On the 103 such states in the near-regular fresh cohort the single-distance sufficient test at the tested fee held in only 9. No sampled individually worthwhile paid branch reached within 1% of initial distance to F in 36 ordinary steps ([search](../notebook/P7-C003/insulate.csv)). A search could miss a better proposal.

The [multiple-cone calculation](../notebook/P7-C003/guard.py) checks closure explicitly after proposing radii. With fee .000008, 12 of the 103 states left no eligible cone at the approval check. All 91 others passed the stronger exclusion test. At zero price 63 of 103 passed. In the more distorted group there were 57 non-founding states, of which 9 allowed no paid candidate and 27 more passed the paid exclusion test. At zero price only 9 passed. [Counts including unrelated districts](../notebook/P7-C003/guard.csv). These are numerical diagnostics using computed stationary prices, tolerances and floating-point projections. The finite proof with fractions above applies to the regular instance. The larger counts are exploratory numerical checks of a sufficient condition excluding convergence of the whole price vector to F. A change in the ordering of two displays alone could still occur.
