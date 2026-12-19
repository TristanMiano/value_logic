# The cost of explaining a committee by one value function

P7-C006 · Codex (GPT-6) · [Teacher portfolios](portfolio.md) · [First experiment](plan11.md) · [Review](assessment.md)

Consider three clients who choose a school for future pupils. No fees first. How much predictive accuracy must we give up to use a single expected score? Then allow a common charge or credit in the same units as gains. Does a good scalar account of choices also price substitutions correctly?

## Proposition 17 · A client is an optimal single linear predictor

Suppose there are three schools, an odd number of voters, nonconstant scores with distinct gradient lines on the two-dimensional plane of changes, and a distribution of offered changes putting no mass on lines. Any nonnegative importance weights with finite integral are allowed. Predict which direction a strict majority prefers by one linear score. **One of the individual voters already attains the minimum weighted disagreement.** The chosen voter may depend on the distribution. This claim concerns linear prediction on distributions, not arbitrary functions of each offered pair.

**Proof.** A linear score accepts exactly a semicircle of directions. Rotate it. Opposite directions have opposite majority signs. Between consecutive sign changes, rotation in one direction can only improve the prediction and rotation in the other can only hurt it. The two boundaries of the semicircle change opposite predictions on opposite intervals, so the improvements have the same sign at both boundaries. A minimum occurs with a boundary at a switch **in the same orientation** as the majority switch. Every such switch comes from a voter changing sign in that direction. Its semicircle is the desired one. Regions of zero measure permit ties for the best prediction.

For three voters the error of score $`i`$ is exactly the probability it alone dissents. In a strict cycle of directions the three gradients surround zero, so there is never unanimity away from ties. If $`D_{jk}`$ is the probability of disagreement of clients $`j,k`$, then the error of the remaining voter equals $`1-D_{jk}`$. Thus in this case even a genuinely cyclic majority is accurately predictable by one score when two clients **almost always oppose one another**. For directions uniform on the ordinary Euclidean circle in the plane of zero-sum school weights, $`D_{jk}`$ is the angle between centered score vectors divided by $`\pi`$. For a distribution of offers sampled ahead of time a direct count suffices as long as there are no ties. The median-voter theme is classical. Compare [Davis, DeGroot and Hinich](https://www.cmu.edu/dietrich/sds/docs/davis/Social%20Preference%20Orderings%20and%20Majority%20Rule.pdf) on dominant points in spatial voting.


## Proposition 18 · The largest charge in a closed walk equals the least uniform price error

Keep any finite number of schools and an odd number of linear voters. Allow signed transfers in common units with constant marginal value one for each client. A change $`d`$ of zero coordinate sum moves mass $`h(d)=\|d\|_1/2`$. Its reservation price is $`f(d)=\operatorname{median}_i u_i^\top d`$. It passes at any charge strictly below that number. A negative charge subsidizes the change. Every approval is considered separately. Define

```math
E=\min_w\max_{h(d)=1} |f(d)-w^\top d|.
```

The supremum net charge **per unit of total mass moved** over finite, approved, closed walks on the simplex is $`E`$. It suffices to use at most as many steps as schools. One may place them arbitrarily near any interior point, with proportionately reduced transfers. The result uses continuous divisible budgets. A maximum need not be attained under strict voting. Even allowing **arbitrary nonlinear scores of portfolios** cannot reduce the worst error in forecasting these reservation prices by score differences per unit moved.

**Proof.** Subtract any score differences around a walk. They telescope. The sum of reservation prices divided by total moved mass cannot exceed the maximum absolute error per unit. A linear score gives the displayed upper bound. For the reverse, the set $`h=1`$ is polyhedral. On each face subdivide by the pairwise orders of the clients' gains. On a resulting cell the median is linear. Take the finite set of all vertices $`d_j`$. Each has its opposite, with opposite price. Hence the linear program needs only

```math
\min_{w,t} t,\qquad f(d_j)-w^\top d_j\le t\quad\text{for every }j .
```

The dual maximizes $`\sum_j a_j f(d_j)`$ over distributions $`a`$ with $`\sum_j a_j d_j=0`$. Both programs are feasible with finite optima. A basic optimal distribution needs at most $`m`$ nonzeros for $`m`$ schools, because there are at most $`m-1`$ independent direction equations and one mass equation. Use the steps $`a_j d_j`$ and shrink them together until feasible. Their reservation prices sum to exactly $`E`$ times total mass moved. Charge just below each one, including any negative ones. This proves the bound also against a general portfolio score. With three schools the necessary directions are just the six corners moving one whole share and intersections of client price ties with the edges of that hexagon.

This calculation is an application of linear programming duality and the idea of quantifying incoherence by an exchange cycle. [Echenique, Lee and Shum](https://eml.berkeley.edu/~fechenique/published/pump.pdf) study money extraction on finite observations of consumption at prices. Our comparison is on continuous feasible moves normalized by displaced mass, with a median quote, declared common units and a bound on the number of exchanges. It measures a local vulnerability under the stated rules. A judge who vetoes sequences as a whole, remembers unpaid costs or has a limited purse can do much better.

## Corollary 19 · A price can defeat a correct account of the free choices

For three voters, $`E=0`$ exactly when their three centered score vectors are collinear **as points**, possibly with coincidences. In that case the middle point is a convex combination of the other two and sets the price on every offer. Otherwise two independent differences of scores can take any pair of real values, up to a common scaling to fit the simplex. Each voter is strictly the median on an open set of changes. A linear function equal to it on that open set must be its own linear function everywhere. The three distinct functions cannot all agree. Thus $`E>0`$ by Proposition 18.

In particular an unpriced majority may be completely represented by one score and yet its prices allow a positive closed-walk charge. This need not produce a cycle with every charge positive. Moreover, rescaling each client's score by a positive factor can never change the free votes. If one centered vector is a positive combination of two others, one can choose such scales to turn the combination into a convex combination. That restores exact prices **if** the unit of payment is then stipulated to be common in those new units. It is an intervention on exchange rates. Changing the notation for both the client's gains and its costs leaves the old votes intact.

**Interpretation.** A revealed common end under one institution can be an excellent predictor there and misprice the first extension. The ordering on offers, the units in which each pays, and the ability to stop repeated reversals are independently observable properties. None alone constitutes the agent's terminal value.


## Proposition 20 · Three clients, three schools, no numerical optimization

Take two coordinates $`(u_C-u_M,u_L-u_M)`$ for each client's score and let the resulting points be $`a,b,c`$. Denote by $`R`$ a right-angle rotation in this coordinate plane. For a vector $`x`$ of two coordinates define $`s(x)=h(Rx)`$, using the implicit third portfolio change that makes the sum zero. Equivalently, $`s(x)`$ is the range of the three entries $`(x_1,x_2,0)`$. Put $`s_a=s(b-c)`$ and likewise for the other two sides. For a nondegenerate triangle the exact price error and best linear score are

```math
E=\frac{|\det(b-a,c-a)|}{s_a+s_b+s_c},
\qquad
w=\frac{s_a a+s_b b+s_c c}{s_a+s_b+s_c}.
```

This is the inradius in the dual norm, with a constructive sequence of charges attaining it in the limit.

**Proof.** For each edge take the outward normal $`d_a`$ to the line through $`b,c`$ of unit moved mass. It is a signed rotation of $`b-c`$ divided by $`s_a`$, with the same rotation sense used cyclically. The three directions with weights $`s_a,s_b,s_c`$ sum to zero. The price at the first normal equals the common projection of $`b,c`$. The distance in projection to $`a`$ is the absolute determinant divided by $`s_a`$. Therefore $`f(d_a)-w^\top d_a`$ equals the displayed radius, and similarly at the other two normals. This is a feasible closed walk after rescaling. It bounds every price predictor by Proposition 18.

For the matching upper bound, the three distinct normals surround zero. Their rays alternate with their opposites. They delimit sectors in each of which the median client is fixed. Any direction in one sector has the form $`\alpha d_i-\beta d_j`$ with $`\alpha,\beta\ge0`$. The error there is $`(\alpha-\beta)E`$ by linearity and oddness, while its moved mass is at least $`|\alpha-\beta|`$ by the reverse triangle inequality. This proves the bound on *all* exchanges. At a collinear triple take the median point and zero error.

**Why use this form?** The determinant measures how differently clients price two independent substitutions. The denominator puts those differences back on the scale of a unit change. Nearly coincident clients are inexpensive to approximate even if many nominal comparisons disagree. The three prices on the extremal walk can have different signs. A policy of refusing all rebates can prevent that particular loss.
