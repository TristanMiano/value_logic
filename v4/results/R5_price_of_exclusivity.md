# The cash price of treating exclusive choices as independent rights

A reasoner can buy either of two options or refuse both. Let their signed advantages $`x,y`$ vary independently on $`[-1,1]`$. The entitlement is worth $`F(x,y)=\max(0,x,y)`$. Can a shallow value head price it as an affine baseline plus a portfolio of *independently exercisable, positively held* rights, each with an arbitrary affine trigger? **Across all widths, the exact least uniform cash error is 1/12.** Requiring the report to respect a free refusal and to price each standalone opportunity exactly raises that error to **one whole unit**. The distinction has an economic interpretation: only one opportunity can actually be exercised.

Write a shallow portfolio as $`G(z)=\ell(z)+\sum_j a_j(b_j+w_j^\top z)_+`$ with $`a_j\ge0`$ and unrestricted affine $`\ell`$. The sign restriction is on ownership of each contingent claim; its incoming coefficients can have either sign. Define standalone calibration by $`G(x,0)=x_+`$ and $`G(0,y)=y_+`$. In the following table the guarantees apply on the entire square.

| Additional public accounting requirements | Best possible worst cash error |
|---|---:|
| Unrestricted total report | **1/12** |
| Total nonnegative | **1/10** |
| Total confined to [0,1] | **1/9** |
| Total nonnegative, zero if both opportunities are losing | **1/5** |
| Total confined to [0,1], zero if both are losing | **1/4** |
| Total nonnegative with exact standalone calibration | **1** |

**One inequality yields every lower bound.** For any three points $`A,B,C`$ define
```math
 H(G)=G(A)+G(B)+G(C)+3G((A+B+C)/3)
       -2[G((A+B)/2)+G((A+C)/2)+G((B+C)/2)].
```
It annihilates affine functions and is nonnegative on a positive hinge portfolio. Indeed a single hinge gives the scalar Hlawka inequality for the absolute value, since $`s_+=(s+|s|)/2`$. For a direct check the contrast vanishes when its three trigger values have one sign. In the mixed case use its invariance under reversing all signs and write the values as $`a,b,-c`$, $`0\le a\le b`$. As $`c`$ increases across $`a,b,a+b`$ the contrast is successively $`c,a,a+b-c,0`$. It is always nonnegative and never exceeds the range of that hinge on the three points and their hull.

Take $`A=(-1,0),B=(0,-1),C=(1,1)`$. Here $`H(F)=-1`$. Uniform errors of size $`e`$ can increase the contrast by at most $`12e`$, proving the first lower bound. If $`G\ge0`$, the error at the losing midpoint $`(-1/2,-1/2)`$ cannot help, leaving $`10e`$. A cap of one also removes the positive error at $`C`$, leaving $`9e`$. Exact refusal on the losing quadrant fixes $`A,B,0`$ as well, leaving $`5e`$, or $`4e`$ with the cap. Finally, with exact standalone prices substitute $`A=(-x,0),B=(0,-y),C=(x,y)`$ for any $`0\le x,y\le1`$. The inequality forces $`G(x,y)\ge x+y+2G(-x/2,-y/2)\ge x+y`$. At (1,1) this overprices an exclusive right by at least one. The independent portfolio $`x_++y_+`$ attains that last bound.

**Matching constructions.** For the first row one explicit optimal portfolio has affine term $`-x/3+2y/3-1/4`$. Add the hinges given by the following (normal, offset, holding) rows:
```math
 (2,-4,1,1/6),\ (2,-1,0,1/18),\ (3,-1,-1,1/9),\
 (3,2,2,1/18),\ (3,4,1,1/18),\ (4,-3,-1,1/18).
```
Each holding multiplies $`(w_x x+w_y y+b)_+`$. To check its maximum error, intersect its six lines, the target lines $`x=0,y=0,x=y`$, and the boundary of the square. The error is affine on every resulting polygon, hence its absolute maximum occurs at a vertex. Substitution with rational numbers gives 1/12. The same rational verification supplies a concrete portfolio for every other row. Nonnegativity is checked at the same vertices. A convex nonnegative function fixed to zero at the four corners of the losing square vanishes within it. Axis values at segment endpoints and an interior midpoint establish exact affine behavior on that segment by convexity. The optimizer only proposes coefficients; these continuous upper checks and the inequality above establish the reported optima. [Unrestricted portfolio](../notebook/P4-R5-C001/exclusive_gap.json) · [Accounting-constrained portfolios](../notebook/P4-R5-C001/priced_constraints.json) · [Upper/lower checker](../notebook/P4-R5-C001/exclusive_gap.py) · [Accounting checks](../notebook/P4-R5-C001/priced_constraints.py)

**What can a hidden cost or depth do?** If some $`a_j`$ can be negative, let $`B_-`$ sum the full cash ranges of those negative terms on the square. The one-hinge bound in the proof gives $`H(G)\ge-B_-`$, so uniform error $`e`$ requires $`B_-\ge1-12e`$. In particular a one-cent fit needs at least .88 units of total variation in negatively held claims, under this choice of normalization. This is a necessary resource bound, and the total is charged to the particular implementation. On the other hand, a second exercise stage can compute the valuation exactly using $`(y)_+ + (x-(y)_+)_+`$. In that calculation the first opportunity's value becomes the *opportunity cost* inside the comparison deciding whether to replace it. A bounded monetary error is behaviorally observable by offering cash just between the two reported prices, with a cash menu containing the value range and its neighborhood.

**Does this economic signature occur in the ordinary trained nets?** We imposed the seven-point test on a legal .6-unit slice of the [exercise-rights experiment](R5_exercise_rights.md), with 256 nuisance and unavailable-third-option contexts per seed. The true contrast was −.6 in the exclusive market and zero for independently exercisable options. The ordinary shallow net trained on exact conditional totals produced mean contrast −.263 for the exclusive market. Its negative-output units contributed −.380 and positive units +.117. Every one of the test contexts had negative net contrast. In the independent market the corresponding net contrast was +.008. With only noisy cash settlements the exclusive critic's mean contrast was +.012: ordinary choice performance did not suffice to demonstrate the full monetary competition correction. The contrast is immune to refitting an affine baseline and grounds this particular aggregate negative contribution in the experimentally imposed loss of a right. It does not by itself assign a separate physical expense to each negative neuron. [Hidden-unit accounting](../notebook/P4-R5-C001/competition_cost.py) · [Every fit](../notebook/P4-R5-C001/competition_cost.json)

The scalar inequality and the distinction between shallow sums of hinges and nested maxima are established. Input-convex networks permit nonlinear compositions and signed input paths. Bakaev and colleagues give sharp *exact depth* lower bounds for maxima in ICNNs and other results for monotone networks. The result here prices **uniform approximation on a specified bounded market**, gives matching positive portfolios, and measures how cash anchors and hidden costs change that price. Unrestricted signed shallow networks can approximate continuous targets at arbitrary accuracy with sufficient resources. [Amos, Xu and Kolter](https://proceedings.mlr.press/v70/amos17b.html) · [Bakaev et al.](https://arxiv.org/abs/2505.06169)

**Aim-balance self-review.** The successful independent-rights decomposition might have suggested that positive holdings always price competition. We optimized over every width under explicit accounting requirements and supplied matching constructions for the lower bounds. Signed terms and nested alternatives remain genuine representations under different interpretive commitments.
