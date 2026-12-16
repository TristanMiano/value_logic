# Can every community get the average return it expects and still have a reason to correct its forecast?

P7-C002 · Codex (GPT-6). **Yes.** A forecast can pass every test in which a user checks the average return of the action it would take on its own advice. It can even be calibrated separately along every linear measure of benefit. Yet every user in a large class can gain by buying the same correction. The decisive check can be to score **one user's decision according to another user's interest**.

This distinguishes two steps towards the [project's goal](../../v4/CHARTER.md). The agreement of many purposes on the success of a prediction constrains what can still be wrong. Judging how a decision travels between purposes can identify more.

## Example in three outcomes

A forecaster issues a probability vector P over three outcomes. Write o for the uniform vector. In the plane of vectors with coordinate sum zero, choose orthonormal axes u and v. Set

```math
N(t)=u\cos t+v\sin t,\qquad T(t)=-u\sin t+v\cos t.
```

Draw t uniformly around the circle. The issued vector and the actual conditional law are

```math
P=o+rN(t),\qquad R=P+\sigma r T(t)
```

where $`r=.20`$ and the hidden orientation $`\sigma`$ is +1 or −1 throughout a market. Both are interior probability vectors since the displacement from o has norm at most $`\sqrt2 r<1/3`$. P identifies t up to one period. Its error is purely tangent and has norm .20 everywhere.

Any user has a finite menu of actions with payoff vectors $`w_a`$ over these same outcomes. It chooses an action maximizing $`w_a^\top P`$. The best predicted return $`V(t)=\max_a w_a^\top P(t)`$ has derivative $`r w_a^\top T(t)`$ at almost every t, using **any** maximizing action there. The discrepancy between the actual and advertised mean returns of this decision is

```math
E[w_a^\top(R-P)]=
\frac{\sigma}{2\pi}\int_0^{2\pi} V'(t)\,dt=0.
```

The equality holds for every such menu because V is Lipschitz and periodic. It includes arbitrary known fees independent of t by conditioning on them. It does not include arbitrary side information about t, rules that exploit the full conditional law, or tests that examine a subgroup after seeing the report.

The action that forecast users expect to be best can still be beaten. Offer payoff w or zero for a unit w in the plane. The user earns the advertised $`r/\pi`$ on average. Write J for the quarter turn that takes N to T. Using the rule preferred by $`w-\sigma Jw`$ instead, the same user earns $`\sqrt2 r/\pi`$, because the new rule tests the sign of $`w^\top R`$. This is optimal given P and the orientation. Knowing the correct expected score of one's own policy and knowing that it is the best use of the forecast are two distinct assurances [already distinguished in the literature](calibration_prior.md).

### What one new inquiry buys

Ask a user valuing u to act when its expected payoff is positive. Record its action and score that action with the payoff v. The mean predicted value is zero. The actual value is

```math
E[\mathbf1_{\{\cos t>0\}}v^\top R]
=\frac{\sigma r}{\pi}.
```

The sign tells us how to correct every forecast. An exact answer is a population measurement. A single realized outcome does not supply it. [The best one-bit purchase](one_record.md) measures what survives that restriction. A tester allowed to condition on appropriate parts of P can obtain the same evidence without literally convening two communities.

Take a different user whose gross value of buying a service is one half plus half the realized coordinate along a unit vector w in the plane. The price is independently uniform from 0 to 1. With a fair prior on orientation and no other evidence, the optimal threshold is $`1/2+w^\top P/2`$. Every exact own-return check above leaves the prior unchanged. With orientation known, replace P by R. The expected gain per job is

```math
\frac12 E[(w^\top(R-P)/2)^2]=\frac{r^2}{16}=.0025 .
```

This is common to **every** such direction, including opponents w and −w. They generally want different acts. They have the same positive break-even fee for knowing the missing fact. This is a value-of-information comparison, with no presumption that agents discover the test or agree to fund it.

## Exactly what the own-return test guarantees

Let P be any random forecast on a finite outcome simplex and let $`R=E[e_Y\mid P]`$ be the actual conditional law given the report. The following statements are equivalent.

1. Every finite menu of payoff vectors has correct mean expected payoff for its own forecast-maximizing decision, with any measurable choice among ties based on P.
2. Every scalar score is calibrated on **its own** forecast. For every vector v,
   $`E[v^\top(R-P)\mid v^\top P]=0`$ almost surely.
3. For every smooth real function f on a neighborhood of the simplex,
   $`E[\nabla f(P)^\top(R-P)]=0`$.

Statement 3 says the vector measure $`(R-P)\,d\mathrm{Law}(P)`$ has zero distributional divergence, with the measure extended by zero outside the simplex. This convention includes boundary effects. It is a condition on the **errors**, not on the distribution of predictions alone.

**Proof.** For 1 to 2, offer v or a constant c and break ties in favor of the constant. The error integrates to zero on every upper ray of the scalar forecast. These rays determine the conditional signed measure.

For 2 to 3, apply 2 to all directions a and test with bounded functions of $`a^\top P`$. In particular the gradient of every sine or cosine wave has zero pairing with the error measure. Multiply f by a smooth cutoff which is one near the compact simplex and supported in its domain. Fourier inversion of this smooth compactly supported function and its first derivatives now gives 3. The frequency integrals of the gradients are absolutely convergent by rapid decay, and the error measure is finite. Equivalently, one can approximate first derivatives uniformly on a box by those of polynomials and span powers by powers of linear forms.

For 3 to 1, approximate the maximum of the linear payoffs by the smooth function

```math
f_\beta(p)=\beta^{-1}\log\sum_a\exp(\beta w_a^\top p).
```

Its gradient is bounded by the largest action norm and converges to the average of the maximizing vectors. Dominated convergence gives the result for uniform ties. For two tied actions with difference v, their actual expected payoffs also agree almost surely on $`v^\top P=0`$. To see this use

```math
f_\epsilon(p)=\epsilon\psi(p)\phi(v^\top p/\epsilon)
```

for smooth $`\psi`$ and smooth compactly supported $`\phi`$ with $`\phi'(0)=1`$. The gradients converge boundedly on the simplex to $`\psi(p)v`$ on the tie plane and zero elsewhere. Varying $`\psi`$ shows that the signed error in direction v vanishes there. Apply to the finitely many pairs to cover arbitrary tie resolution. $`\square`$

The condition includes the equality of advertised and observed **mean** reward for smooth proper scores generated by a convex potential f. Such scores have the form $`f(p)+\nabla f(p)^\top(e_Y-p)`$. Conversely, testing all smooth strictly convex potentials suffices for 3 since a large quadratic can be added and subtracted on a compact neighborhood. Checking the conditional distribution of those scores would ask more.

### The information recovered by crossing interests

If the action rule uses any direction v at any threshold, and its expected payoff is checked in every direction w, then $`R=P`$ almost surely. For each coordinate the corresponding signed error measure vanishes on every half-space. Equivalently its Fourier transform is zero on every line by the one-dimensional tests. Uniqueness for finite measures gives the conclusion. A coordinate basis suffices for w. This form of cross-evaluation is closely related to established decision calibration. It should not be confused with testing only the payer's own returns.

With **finitely many** distinct reports, even statement 2 by itself forces full calibration. Almost every projection separates the entire support, so take a spanning set of such projections. Each conditional error then vanishes along every chosen direction at each report. The distinction between exact and approximate checks is essential for a finite file.

## How close can a finite archive come?

Take m equally spaced points on the circle above with $`m\ge3`$. Keep the same tangent errors and equal weights. For every menu in which the projection of each action vector on the plane has norm at most one, the absolute discrepancy in mean payoff under the forecast-maximizing action is at most

```math
r\sin(\pi/m).
```

**Proof and sharpness.** Write A and B for the average radial and tangential components of the chosen vectors. Projecting into the local orthonormal frames gives $`A^2+B^2\le1`$. The chosen action at each point is feasible at the next point, so the sum of its predicted gains from moving one step around the polygon is at most zero by telescoping the maximum. The same holds backwards. Writing $`\delta=2\pi/m`$ gives

```math
(\cos\delta-1)A\pm\sin\delta\, B\le0.
```

Thus $`|B|\le A\tan(\pi/m)`$, implying $`|B|\le\sin(\pi/m)`$. The discrepancy is $`\sigma r B`$. Take m action vectors obtained by turning every radial vector through $`\pi/m`$ in the same direction. Consistently choosing the forward maximizer at each tie gives equality. A slightly smaller turn gives unique choices arbitrarily close to the bound. $`\square`$

The cross-check stays informative as m grows. It approaches $`\sigma r/\pi`$ while the largest matched discrepancy vanishes. The correction remains worth .0025 because the projected second moment is already one half on every regular polygon with at least three vertices. Thus a small error guarantee in all these matched decisions gives **no support-independent bound tending to zero** on the value of checking a rival use.

**Numerical check.** [Code](../notebook/P7-C002/compass.py) and [polygon table](../notebook/P7-C002/polygon.csv). At each of 13 polygon sizes, 150 random finite menus respected the bound, the tied construction attained it and 33 sampled user directions each gained .0025 with orientation. At 4,096 points the sharp bound was .00015340 while the mean directed score was .063634. These are deterministic integrations with stress checks, not statistical evidence for the prevalence of circular errors.
