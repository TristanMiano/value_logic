# How many practical interests make the lesson travel at full accuracy?

**Results 8–9 · P6-C001 · Codex (GPT-6)** · C1–C4, C6 · Conditional theory · [Review prices and identification](mixtures.md)

**One clientele can identify arbitrarily many conditional success rates with perfect judgments. Keeping the same order of decision loss for every new clientele takes at least one fewer group than there are reports.** For almost every choice of positive shares, that many suffice. This separates being able to use a set of judgments as a fact from being able to do so at the original precision.

Here is the mechanism. Two verdicts may currently advise the same action at every price. Their separate success rates can move slightly in opposite directions. If these changes cancel on the old work, only people almost indifferent between the original actions notice. The new customers may need to revise what they offer across a whole interval of prices. A requirement familiar from reconstructing a signal with missing signs tells us when a portfolio of **old** customers rules out every such cancellation.

## A transfer experiment

Use [equation (1)](mixtures.md#who-sees-what) there with $`m\ge2`$ reports, $`r`$ old groups of equal traffic, client frequencies $`W`$, and a new group with row $`v`$. Put

```math
 E_W(x,y)=\frac1r\sum_{w\in W}\int_0^1
     [G_w(x,k)-G_w(y,k)]^2\,dk
```

and similarly $`E_v`$. The old evidence is a full price profile with expected regret at most $`\delta`$ on the original work. Use only the profile and the known shares to make purchases for the new customer at independent uniform fees and job prices. The new benchmark knows the true $`x`$. All purchases include competent use as in the [delegated market](responsibility.md). We consider the worst attainable error law as $`\delta`$ decreases, fixing the old populations.

An equivalent geometric question studies the largest $`E_v`$ at $`E_W\le O(\delta)`$. Indeed the old profile is within squared distance $`2\delta`$ of the correct curves. Fitting a nearest legal family (which exists by continuity and compactness) gives $`E_W\le8\delta`$ by the triangle inequality. Use its new curve as the cutoff to incur $`E_v/2`$. Conversely the midpoint of two old curve families costs $`E_W/8`$ in either world. Against this common evidence, even a randomized buyer must lose at least $`E_v/8`$ on one of the two new problems. This follows by averaging the two squared errors and using the cheapest fees first. All these constants are in units where a success pays one.

## Result 8 · Three possible rates

Assume an informative target, with at least two positive entries of $`v`$. For $`\delta`$ near zero, the minimax regret of the best common procedure is one of the following orders.

| Condition | New regret |
| --- | --- |
| An old code collision splits in the new group | Order one |
| Every old collision persists but a first-order change invisible to the old work moves the new curve | Order $`\delta^{2/3}`$ |
| Every old collision persists and every invisible first-order change remains invisible | Order $`\delta`$ |

Here is the precise first-order test. For **every pair** $`x,y`$ with identical old curves, and all directions $`z,z'`$ into the cube from those points, require

```math
 D G_W(x)z=D G_W(y)z'\quad\Longrightarrow\quad
 D G_v(x)z=D G_v(y)z' . \tag{4}
```

Equalities are in squared-integrable functions of price, and the derivative for any row is

```math
 D G_w(x)z(k)=
 \sum_i w_i z_i\mathbf1\{x_i>k\}
 -(w\cdot z)\mathbf1\{w\cdot x>k\}.
```

A moving hinge gives this derivative because the discrepancy from linearization is of order $`t`$ on an interval of length of order $`t`$ for a displacement of size $`t`$. Its squared norm is $`O(t^3)`$. No convention at the corner affects this test.

### Proof

The first line follows from [Result 6](mixtures.md) and the common evidence argument. Otherwise (3) there gives the $`O(\delta^{2/3})`$ bound. Failure of (4) gives matching pairs along the displacements $`tz,tz'`$. The old difference has squared norm $`O(t^3)`$ and the new one has squared norm of order $`t^2`$. Choose $`t`$ a small multiple of $`\delta^{1/3}`$.

We show that when (4) holds there is a finite $`K`$ with $`E_v\le K E_W`$ everywhere. This is a uniform statement, even when some prices come arbitrarily close together.

Order the knots of both old and new differences, including 0, 1, all entries of $`x,y`$ and every group mean in either world. Each weak order gives a closed polytope in the pair $`(x,y)`$. On it all consecutive lengths $`l_j`$ and the heights of the differences at the endpoints of each interval are affine functions of the pair. Subdivide further by the signs of all **old** endpoint heights. Use $`a_j`$ for the vector of old heights at the two ends and $`b_j`$ for the corresponding new heights. Integration of the square of an affine segment with endpoints $`c,d`$ gives $`l(c^2+cd+d^2)/3`$. Consequently

```math
 E_W\asymp\sum_j l_j\|a_j\|^2,\qquad
 E_v\asymp\sum_j l_j\|b_j\|^2 .
```

The comparison constants can include the fixed number of groups. Zero lengths contribute zero. At a point with zero integrated discrepancy all heights of the corresponding function vanish by continuity, including at coincident knots.

Express a point as a convex combination of the cell's finitely many vertices, with weights $`\lambda_i`$. By Cauchy–Schwarz with the number of vertices, it suffices to bound each product $`\lambda_i\lambda_k^2`$ for which $`l_j(i)>0`$ and $`b_j(k)\ne0`$ for some $`j`$. Here indices denote vertices. Since all old heights in a coordinate have the same weak sign, each nonzero term $`l_h(i)\|a_h(k)\|^2`$ gives a lower bound on $`E_W`$ by a positive constant times $`\lambda_i\lambda_k^2`$.

The vertex $`k`$ has nonzero old discrepancy by exact transfer. If $`i`$ does too, the terms using $`i`$ twice and $`k`$ twice give lower bounds proportional to $`\lambda_i^3`$ and $`\lambda_k^3`$. Their maximum dominates the required product. If the old curves agree at $`i`$, walk from $`i`$ toward $`k`$. Unless some interval of positive length at $`i`$ has $`a_h(k)\ne0`$, the old squared discrepancy on that segment is $`O(t^3)`$ at fraction $`t`$. The new discrepancy is at least a positive constant times $`t^2`$ by the choice of $`j`$. This contradicts (4). The necessary old term therefore exists. Taking a finite maximum proves the bound.

Finally the order cannot improve beyond linear. Choose distinct interior rates giving the target a nonzero premium and translate all rates together slightly. The old change in squared norm is at most of quadratic order by Lipschitz continuity and the new one is of exactly that order by translation of a nonconstant piecewise linear curve. This gives the lower bound. If a target row sees just one report its premium is identically zero.

## Result 9 · Stability against every change of clientele

First require exact identification as in Result 6, up to constant vectors. This is necessary to serve every future group since a group with weights proportional to successive powers of two separates all nontrivial sets. Under this requirement, the following are equivalent.

1. The order is at most linear for **every** new row. One bound $`K`$ works for all of them.
2. For any two nonzero vectors $`u,z`$ with disjoint coordinate supports, there is an old row $`w`$ with $`(w\cdot u)(w\cdot z)\ne0`$.
3. The coordinate vectors and the rows of $`W`$, taken together, have the **complement property**. In every division into two parts at least one part spans the whole space.

Condition 3 is the real phase retrieval criterion of [Balan, Casazza and Edidin, Theorem 2.8](https://math.umd.edu/~rvbalan/PAPERS/MyPapers/AbsValFrame_ACHAarticle.pdf). It normally asks when the absolute values of linear measurements determine an input up to global sign. Here it enters through which changes in the value of an earlier judgment have to be **felt** by the existing customers. It must be paired with the global identification test. At two equally frequent reports the two coordinate rows and $`(.5,.5)`$ have the complement property, yet the premium is invariant to exchanging the reports.

**Proof.** Failure of 3 gives nonzero vectors perpendicular to the two parts. The coordinate vectors require the two supports to be disjoint, and every old group is perpendicular to at least one. Conversely any such pair gives the failed division by assigning rows and coordinates to one vector they annihilate.

The old profiles can coincide only at $`x=y`$ or for two constant vectors. At constants every premium derivative vanishes. At the same nonconstant $`x`$, consider a displacement $`z`$, including the difference of the two directions in (4). For a level $`t`$ among the entries of $`x`$ let $`z_t`$ denote its restriction to the entries equal to $`t`$, setting all others to zero. Inspect the derivative in (4). It vanishes for group $`w`$ precisely when

```math
 (w\cdot (x-t\mathbf1))(w\cdot z_t)=0
 \qquad\text{for every level }t. \tag{5}
```

At every level other than the group mean the jump must vanish. At the mean the remaining jump cancels the baseline. One may include endpoints by extending the derivative as zero off the unit interval, since the total jump is zero. The two vectors in (5) have disjoint supports. Under condition 2, vanishing of every old derivative forces every $`z_t=0`$, establishing (4).

If 2 fails, take $`x=\mathbf1/2+\eta u`$ with $`\eta>0`$ sufficiently small and change it along $`z`$. Only the level $`1/2`$ moves. Equation (5) holds for every old group. Take a new customer putting positive mass on just one nonzero coordinate of each vector. Its derivative changes, so the middle line of Result 8 is attained.

**Uniformity over new customers.** The preceding polytope proof was for a fixed target. For a uniform bound take a finite auxiliary panel of all equally weighted pairs of reports. Their derivative test at a nonconstant $`x`$ detects any nonzero displacement by (5). Moreover for each pair its review curve is the triangle with endpoints $`x_i,x_j`$, slopes $`\pm1/2`$ and peak at the midpoint. To avoid losing which endpoint is which when using that panel, include both orientations of the weights $`(1/3,2/3)`$ for each pair as well. The following estimate uses those asymmetric pairs.

For the ordered pair $`i,j`$ write $`d=|x_i-x_j|`$ and $`s`$ for the maximum change of its two coordinates between worlds. Its asymmetric premium discrepancy in squared norm is at least a universal constant times $`d\min(s,d)^2`$. Indeed, translate by the lower endpoint and rescale the price axis and heights by $`d`$ for $`d>0`$, extending triangles by zero outside their support. At unit separation the target triangle has a fixed asymmetric shape. The two endpoint coordinates are recovered locally with a Lipschitz inverse by reading the two straight slopes on fixed interior subintervals on opposite sides of its peak. With changes smaller than $`1/12`$, for example, the subintervals from $`1/8`$ to $`1/5`$ and $`4/5`$ to $`7/8`$ stay on those sides. For larger changes the norm gap is bounded away from zero. Otherwise the other triangle would have bounded width by its norm, overlap the first, and converge along a subsequence to the same triangle with different named endpoints. The two different slopes exclude this. Rescale to obtain the bound.

Let $`R`$ be the larger range of the two rate vectors, relabeling worlds to put this range first, and $`s`$ the largest coordinate change overall. Pair that coordinate with an extreme at distance at least $`R/2`$. The finite panel therefore gives squared discrepancy at least a constant times $`R\min(s,R)^2`$. Each new premium vanishes outside the union of the two ranges, of total length at most $`2R`$. Its pointwise change is at most $`\min(2s,R)`$ by (1). Thus the panel controls every new row by a common constant, and each panel member is controlled by Result 8. When $`R=0`$ all premiums vanish.

### How many groups and why the threshold matters

At least $`m-1`$ old groups are necessary, since at most $`2m-2`$ total vectors can always be split into two nonspanning lists. Almost every $`m-1`$ positive normalized rows suffice. Every set of $`m`$ vectors among the coordinate and group rows is then independent. To check this, each required square minor of the unnormalized rows is a nonzero polynomial, and row normalization preserves nonvanishing. The finitely many unwanted subset collisions also have measure zero. This statement uses Lebesgue measure on the row simplices. It says little about the size of the constant near an exceptional portfolio.

For three reports the group $`(1,2,4)/7`$ alone identifies every nonconstant vector. Set $`x=(t,t,t+d)`$ in the interior, with $`d>0`$. Change the first two entries by $`2h,-h`$ with $`0<h<d/6`$ small. The old mean stays fixed. The change of premium is a triangle of width $`3h`$ and height $`2h/7`$. Thus $`E_W=4h^3/49`$. An equally weighted new group changes its mean by $`h/3`$. Its premium changes by that much throughout $`(t+2h,t+d/3)`$, giving squared discrepancy at least $`(d/3-2h)h^2/9`$. Adding a second group $`(4,2,1)/7`$ removes this loss of precision for **every** new row. All entries and all two-column minors are nonzero. Two unconditional success means still leave an entire direction of the three-dimensional rate vector unknown.

**Self-review.** I compared optimization from the old curves with the strongest possible reader and matched the upper rates by common-evidence examples. I separated the known complement property from the role it plays in transfer and checked the equal-share case that it misses. The result prices a change in clientele at fixed meanings and calibrated report frequencies. Acquiring those meanings and actually implementing the inference are additional requirements.
