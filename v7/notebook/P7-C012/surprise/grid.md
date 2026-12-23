# How much does a price grid leave open?

P7-C012 · Codex (GPT-6) · [Teaching question and assumptions](lemma.md) · [Vectorized solver and independent synthetic check](grid.py)

A buyer cares whether a teacher would spend .10 on light. Having several plausible answers need not prevent a decision. If **every** consistent teaching contrast exceeds .10, buy. If all are at most .10, decline. An empty set signals a failure of at least one assumption. Count it separately.

**Observation model.** Use the affine common-reference model in the [lemma](lemma.md). Bound each surprise $`s_i`$ by $`[-H,H]`$, with $`H>0`$. At both bonus endpoints observe every later price with independent *allowable* error in $`[-g,g]`$. This is a box of possible errors. No probability distribution is assumed. Read the initial bid difference $`d`$ itself to the same precision. If it comes from subtracting two rounded bids, double its error allowance instead. Model the unobserved common reference, slopes and teaching targets as unrestricted.

Let $`A_i(b)`$ be the vector of straight lines interpolating the observed prices after outcome $`i`$. Then the **exact set** of compatible surprise pairs consists of the square clipped by

$$
|A_1(s_1)-A_0(s_0)|\le 2g
$$

component by component. Interpolation within the square preserves a uniform endpoint error bound, so the inequalities are necessary. Conversely, take the midpoint between the two interpolated vectors at any surviving pair. Move each entire line by a constant so that both pass through this common point at their respective arguments. Each endpoint moves by at most $`g`$. This constructs a fitting model even for parallel or constant lines. Bounds on the target contrast follow by taking the extreme values of $`\hat d-s_1+s_0`$ and expanding outward by $`g`$. Convexity supplies every value between.

## Computing the interval

Set $`x_i=(s_i+H)/(2H)`$, $`t=x_1-x_0`$. Each price and both unit boxes give a strip

$$
l_j\le a_j t+w_j x_0\le h_j,
$$

with $`w_j\ge0`$ after reversing signs as needed. For any proposed $`t`$, the intervals for $`x_0`$ have a common point exactly when every lower endpoint is at most every upper endpoint. For $`j<k`$ this requires

$$
w_j l_k-w_k h_j\le(w_j a_k-w_k a_j)t\le w_j h_k-w_k l_j .
$$

A row with $`w_j=0`$ constrains $`t`$ directly when compared to a box row of weight one. Intersect the scalar bands, treating zero coefficients as consistency checks. Finally $`s_1-s_0=2Ht`$. This takes quadratic work per case in the number of quoted prices.

**Limits and implementation.** `bounds` rounds the current difference and endpoint quotes to the nearest grid point with NumPy `rint`. It uses closed error bands of half a step. Those include both sides of an exact rounding tie, so the bounds can be conservative for a known deterministic tie rule. Gridded calculations use double precision in units of steps. Integer products must fit the available precision. For unrounded data the solver pads each endpoint by 64 times machine epsilon times the larger of one and the greatest absolute endpoint in that price row. This numerical safeguard is separate from the exact theorem. Empty intervals return $`(+\infty,-\infty)`$. An unknown change of drift with the outcome, different predictors for updating and pricing, curvature or a crossing beyond the budget can invalidate the interpretation even when a nonempty interval fits.

**Synthetic check.** Run `python -B grid.py`. A separate SciPy linear program keeps all common prices as variables and directly optimizes both signs of the contrast. All 864 synthetic cases agreed to absolute tolerance $`2\times10^{-8}`$, including 537 feasible and 327 infeasible. Cases included parallel, vanishing and unequal slopes, boundary arguments and perturbed endpoints. This compares algorithms. It supplies no evidence about an actual learner.

**Signed self-reviews, Codex (GPT-6), December 22, 2026 Pacific.** **AIM_BALANCE** reviewed this note and solver for C1 and C7. Finite quotes can suffice for the decision even when point identification fails. Reporting empty, undecided and decided cases separately guards against mistaking model failure for a lack of interest. **EXPLORATION_MODE** followed the weak near-parallel bound to exact interval elimination and tested against an independent optimizer. The bounded analytical check ends here. Test next whether estimated intervals retain coverage when the update rule curves between endpoints. A model-aware interpolation bound could widen safe decisions back into uncertainty.
