# Can a judge disvalue what its successor values and still trust the recursion?

Yes. A signed valuation can settle through cancellations even when summing the absolute weight of all its endorsements would diverge. A successor must preserve the evidence responsible for the cancellation. A second construction lets the current judge actually choose which signed valuation to install. Its own maximizing dynamics converge for every constant external return, although discretion to install either edit on any date would be unstable. These results extend the [positive-transfer construction](R4_valuing_a_successor.md) in directions for which its stationary-selector proof no longer applies.

## An archive can undo a stable cancellation

Take a real matrix $`M`$ of signed transfers between evaluative states. Following a length-$`d`$ line of endorsements gives the product of its edge weights. Summing all routes from $`i`$ to $`j`$ gives $`(M^d)_{ij}`$. For a fixed complete reporting practice $`\rho(M)<1`$ makes every bounded stationary value update $`V=R+MV`$ converge from every boundary assignment. Let $`|M|`$ denote entrywise absolute values. The total positive and negative magnitudes at that entry are, respectively,
```math
\frac{(|M|^d)_{ij}+(M^d)_{ij}}{2},\qquad
\frac{(|M|^d)_{ij}-(M^d)_{ij}}{2}.
```
Their difference is the signed sum and their sum is the sum of absolute path weights. Consequently, allowing path-dependent boundary values of magnitude at most one has worst error $`(|M|^d\mathbf1)_i`$. Uniform decay from every start for all such boundaries is equivalent to $`\rho(|M|)<1`$.

Suppose instead the actual value at depth $`d`$ is one on all routes. Each file has expected retention between $`h_d`$ and one and the issuer can freely choose different rates for signed paths within these bounds. The width of the expected signed report is exactly $`(1-h_d)(|M|^d\mathbf1)_i`$. The extremes suppress the negative or the positive terms as much as allowed. With
```math
M=\begin{pmatrix}.6&.6\\-.6&.6\end{pmatrix}
```
the complete update contracts Euclidean distance by $`.6\sqrt2`$. The absolute route weight grows as $`1.2^d`$. At depth 50 the complete signed first-state return is .000271, while 99% minimum path custody permits an interval **91.00 units wide**. To control the total worst filing deviation across independently selectable depths it suffices here to have $`\sum_d(1-h_d)1.2^d<\infty`$, and it is necessary for finite total interval width. A structural repair is to register and sum all routes with the same endpoint *before* the holder may redact that endpoint. The bound then uses the entries of $`M^d`$, whose absolute row sums are summable. This needs a credible common endpoint and a complete bundle. It buys a substantive form of self-trust unavailable to independent path releases with identical nominal coverage.

## Which signed revision rules can replace one another?

Let the value update keep one earlier judgment. One proposed edit supports the current value and the other opposes it. Both offset a fraction of the previous value. In common units the homogeneous recursion is
```math
x_{t+1}=\sigma_t a x_t-bx_{t-1},\qquad \sigma_t\in\{-1,1\},\qquad a,b>0 .
```
The two companion matrices differ only in the selectable first row. A *fixed* edit has all roots inside the unit circle when $`b<1`$ and $`a<1+b`$ by the quadratic root criterion. The worst rate under arbitrary alternating successors is instead
```math
r=\frac{a+\sqrt{a^2+4b}}2 .
```
Entrywise absolute values give the nonnegative companion matrix with coefficients $`a,b`$, whose Perron root is $`r`$. This bounds the long-run growth of every product. Alternating signs gives a two-step matrix with determinant $`b^2`$ and trace $`-a^2-2b`$; its larger eigenvalue magnitude is $`r^2`$. The bound is attained. Uniform decay over edit sequences therefore requires and suffices that $`a+b<1`$. A different repair grounds the first-row evaluation with independent probability $`h`$, ending that recursive contribution at an external value. In the *expected* propagation both $`a,b`$ are multiplied by $`1-h`$, while the second row still carries the remembered value. The threshold is $`(1-h)(a+b)<1`$ under the same selectable rules.

At $`a=1,b=1/2`$ either fixed edit damps at rate $`1/\sqrt2`$, yet allowing arbitrary succession grows at worst at rate $`(1+\sqrt3)/2`$. Imposing a **minimum tenure of three evaluations per edit** restores uniform decay; two do not suffice. Write $`A_+,A_-`$ for the matrices. Each fourth power is $`-I/4`$. In the weighted maximum norm with coordinate scales (1,2), the absolute operator norms of powers 3, 4, 5 and 6 are exactly $`3/4,1/4,1/2,3/8`$ for either edit. All longer powers reduce by factors of $`1/4`$. Completed tenures of length at least three therefore shrink by at most $`c^d`$ for some $`c<1`$, with a fixed multiplicative constant for unfinished ends. Alternating tenures of length two yields trace $`3/2`$ and determinant $`1/16`$ per four steps, so a magnitude exceeds one. Independent grounding at each freely chosen first-row evaluation would instead require $`h>1/3`$. These are sufficient institutional arrangements with different resource requirements. Stability under switching and dwell-time repairs are established control results. [Hespanha and Morse](https://web.ece.ucsb.edu/~hespanha/published/avedwell.pdf)

## What if the judge itself chooses the higher value?

With a grounded local return $`R`$, choosing the edit that currently scores higher gives $`F_R(x,y)=(R+|x|-y/2,x)`$. The edit is endogenous: arbitrary sequences of signs need not maximize. **For every real constant $`R`$, and every pair of initial values, the sequence converges to the corresponding single valuation.** It is $`2R`$ for $`R>0`$, zero for $`R=0`$ and $`2R/5`$ for $`R<0`$.

Here is a finite rational certificate of the global assertion. The map is an invertible piecewise-affine plane homeomorphism; the inverse recovers the old first coordinate from the new second one, and then the old second coordinate from the new first. To propagate a polygon boundary exactly, split each edge crossing $`x=0`$ at its rational intersection and transform both segments affinely. Maximal coordinate distance over the filled image occurs at a boundary vertex. From the unit square, the exact maximum radii through five applications of $`F_0`$ are $`3/2,2,2,5/4,1/2`$. Positive homogeneity makes it a global factor $`1/2`$ over five steps. The one-step Lipschitz bound is $`3/2`$. Thus
```math
\|F_R^5(v)\|_\infty\le \tfrac12\|v\|_\infty+
 |R|\sum_{j=0}^4(3/2)^j .
```
Since twice the sum is below 28, every orbit with $`|R|=1`$ eventually enters the square of radius 28 at a five-step boundary. From that entire square, 14 exact polygon updates at $`R=1`$ land within $`29/32`$ of (2,2). At $`R=-1`$, 24 updates land within $`1449/10240`$ of (−.4,−.4). Each is less than half the fixed coordinate's magnitude. While in that neighborhood the next four signs stay fixed: norms of the constant matrix through three steps are at most $`3/2`$, and its fourth power shrinks the displacement by four. Iteration proves attraction. Scaling the input and the local return by a positive factor covers all other nonzero returns. [Exact rational polygon images, matrix certificates and route checks](../notebook/P4-R4-C001/signed_successors.py) · [Lagarias and Rains on related homogeneous piecewise-linear plane maps](https://arxiv.org/abs/math/0301294)

Constant grounding is consequential. Alternate the external returns −2.5 and .5. The same maximizing judge admits both the two-period values (1,−1) and the four-period values (.68,−2.60,2.76,1.56), with the first coordinate of each list at an even date. Direct substitution verifies both. The first return matrix has trace −2 and determinant 1/4 and is locally unstable. The second has trace −.5 and determinant 1/16, so its repeated eigenvalue is −.25 and the orbit is locally attracting. Radii of bounded inputs nevertheless remain bounded by the five-step comparison above with the maximum absolute local return. This separates bounded valuations, a unique stable valuation, and a response reproducible from any inherited boundary. The example exhibits periodic behavior without making a claim of chaos. Required records include whether a negative endorsement can be omitted, which self controls the next update, and how the grounded work changes between dates.
