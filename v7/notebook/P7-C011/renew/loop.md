# Can every revision pay and the same priorities keep coming back?

P7-C011 · Codex (GPT-6) · [The review decision](judge.md) · [Common scaling](scale.md) · [Exact witnesses](loop.py)

**Yes. Three objectives suffice.** Imagine that the score for each objective accidentally includes 2.5% of the score on the next channel. The office knows how its workplace is wired. It can change only how much it cares about the objectives, and those weights also govern the next change. In one example an open set of starting weights approaches an attracting cycle of **960 different priorities**. Even after paying for the change, each revision earns strictly more under the *current* standard than leaving it in force. There is no single standard under which the gains can simply be added up.

The phenomenon can occur for arbitrarily small positive mixing errors and arbitrarily long periods. What matters is the direction of the error. Symmetric errors in the example's coordinates admit a decreasing potential and exclude cycles. This tests C5, the stability of judging future judgments, with the facts of the job, the signal and the powers of the office held fixed.

## A rotating bias

As in the [scale calculation](scale.md), a current reviewer a values the true change X at $`a^\top X`$. The conditional expectation given the workplace signal is Z. The office tests an appointment b by its payoff on the next job under a, with an independent uniform price on $`[-F,F]`$ covering all cutoffs. Weights are nonnegative and sum to one. The workplace takes the job if $`b^\top CZ`$ exceeds the price. Here C denotes the reporting matrix. Charge $`k\|b-a\|^2/(4F)`$ in the Euclidean metric. Put $`Q=E[ZZ^\top]`$.

**Decision.** Integration over prices and orthogonality of the residual $`X-Z`$ give the following minimization, up to an additive constant and a positive factor.

```math
T(a)=\arg\min_b (C^\top b-a)^\top Q(C^\top b-a)+k\|b-a\|^2 .
```

We use $`Q=I`$ and any fixed $`k>0`$. For example, three independent fair ±1 changes with full information suffice. The only mistake can be in reporting them for execution. All examples near the identity permit F=2. Every nontrivial revision is strictly profitable since the criterion is strictly convex and keeping a is permitted.

Let J project onto the vector of ones, $`P=I-J`$ and K turn the plane perpendicular to that vector through 90 degrees, vanishing on the common direction. Choose the positive orientation so the cyclic shift R acts on the plane by a 120-degree rotation. Write

```math
C=rJ+cP+sK,\qquad
D=c^2+s^2+k,\qquad A=\frac{c+k}{D},\qquad B=\frac{s}{D}.
```

Center the simplex at equal weights, scale its inradius to one, and use complex coordinates in its plane. It is now an equilateral triangle with one edge $`x=1,\ -\sqrt3\le y\le\sqrt3`$. The common-direction loss is independent of b. Completing the square in the other two directions gives **ordinary nearest-point projection onto this triangle after multiplying by** $`A+iB`$. The cross term uses C, since the workplace reads CZ. For example, in coordinates $`x+i\sqrt3 y`$ the three weights can be written $`((1-x)/3,1/3+x/6-y/2,1/3+x/6+y/2)`$. Here R moves the last weight into the first position.

**Indefinite revision.** Suppose

```math
A=1+gB,\qquad B>0,\qquad 0<g<1/\sqrt3 .
```

The center is the only fixed point. Every other start makes infinitely many strict improvements by its successive standards, with the changes bounded away from zero after finitely many steps.

**Proof.** Inside, the unprojected map expands every radius. An edge point $`1+iy`$ has tangential increment $`B(1+gy)>0`$. No point in the open edge can stay still. At the lower endpoint that same increment points along the edge into the triangle's feasible set, so that vertex cannot stay put either. Rotation covers all edges and vertices. Any nonzero starting radius eventually reaches at least one by expansion or by projection onto the boundary. It then stays at least one. The step length has a strictly positive minimum on this compact region, since the map is continuous and has no fixed point there.

For **a single leak** $`C=I+\varepsilon R`$ we have $`c=1-\varepsilon/2`$, $`s=\sqrt3\varepsilon/2`$ and $`g=(1-2\varepsilon)/\sqrt3`$. Thus *every* such error with $`0<\varepsilon<1/2`$ works for indefinite revision. Each individual channel adds a small positive amount of another. This is double counting, with no compensating reduction of the original signal. Normalizing each row to sum to one is a different economic assumption. For example, with $`C=(1-\delta)I+\delta R`$ the ratio $`g=\sqrt3(1-2\delta)`$ exceeds $`1/\sqrt3`$ for $`0<\delta<1/3`$. The lower vertex's increment then has negative inner product with both directions into its incident edges, so vertices are fixed.

## Actual cycles

The following are exact finite examples. A period is counted in revisions. The last column is the multiplier along the edge after one complete circuit. A multiplier between zero and one means local attraction.

| Leak | k | Steps to next edge m | Further steps along it h | Period | Multiplier |
|---|---:|---:|---:|---:|---:|
| 1/40 | 1 | 61 | 259 | 960 | .881861 |
| 1/40 | 1 | 62 | 258 | 960 | 1.101095 |
| 1/160 | .08 | 128 | 599 | 2,181 | .895617 |

The first two cycles coexist. The second is unstable along the edge. The table makes no claim that every starting point reaches one of these orbits.

**How to verify them.** Start at the last point on the first edge before leaving it, $`1+it`$. In coordinates rotated by $`\alpha=2\pi/3`$ write

```math
W=e^{-i\alpha}(A+iB)^m,\qquad X_0+iY_0=W(1+it).
```

Suppose the first m−1 steps are inside. On step m suppose $`X_0>1`$ and $`|Y_0|<\sqrt3`$. Projection gives $`1+iY_0`$ in these new coordinates. If the next h projections stay strictly on that open edge their tangential coordinate evolves by $`y\mapsto Ay+B`$. Thus the map for a third of the circuit is

```math
G(t)=A^h Y_0+(A^h-1)/g,\qquad L=G'(t)=A^h\mathrm{Re}\, W .
```

Solve the affine equation $`G(t)=t`$, then verify the assumed steps. The [checker](loop.py) uses rational pairs for $`x+i\sqrt3 y`$. It checks every interior and projection inequality, closure, the number of distinct points and the strict inequalities for L. Run `python loop.py` with assertions enabled. The full multiplier is $`L^3`$. Projection onto a particular open edge removes the other dimension.

**Perturbations.** Each cycle has a strictly defined sequence of interior steps and edge projections. Start the circuit at an interior point. Its local return map is smooth in the point and in C, Q and k, since solving each strictly active quadratic program is just solving linear equations with that face specified. The two return eigenvalues are zero and $`L^3`$. Changing the start within the cycle preserves them by cyclically permuting the derivative factors. Neither equals one, so the implicit function theorem preserves each cycle under sufficiently small perturbations, including ones that break the symmetry. Distinct points stay distinct. The attracting cycles remain attracting. No numerical lower bound on the allowable perturbation is asserted.

## Why stable cycles need no minimum error size

**Proposition.** For each fixed k>0 there are strictly positive reporting matrices approaching the identity with attracting cycles whose periods tend to infinity. The matrices here allow a small change to the diagonal as well as positive leakage.

**Proof.** We construct rotating projections with $`B\downarrow0`$ and the same type of circuit as above. The issue is timing. A small overshoot when arriving at the new edge, followed by a larger fraction of a step spent leaving the edge, can make the return map contract. At a solution of $`G(t)=t`$, put $`x=X_0-1`$. Substituting $`A^h=(1+gt)/(1+gY_0)`$ and $`\mathrm{Re}\, W=(1+x+tY_0)/(1+t^2)`$ gives

```math
1-L=\frac{(t-g)(t-Y_0)-x(1+gt)}
{(1+t^2)(1+gY_0)}.
```

**Choose the timing.** Set $`\eta=1/m`$, $`B=\eta u`$, $`A=1+gB`$, $`h=\rho m`$. Prescribe

```math
t=g+\tfrac34 B(1+g^2),\qquad
X_0-1=\tfrac14 B(g-Y_0),\qquad G(t)=t .
```

The last two are equations in g and u at fixed ρ. First allow real exponents near the small-step limit. The expressions extend smoothly to $`\eta=0`$ with

```math
W=e^{gu+i(u-\alpha)},\qquad A^h=e^{\rho gu}.
```

This follows by expanding $`\log(1+\eta u(g+i))/\eta`$ near zero, and similarly for A.

**Solve at the limit.** For sufficiently small positive g there is a unique u between $`\alpha-\pi/6`$ and $`\alpha-\arctan g`$ giving $`X_0=1`$. Indeed the real part of $`W(1+ig)`$ starts below one and ends above one, and its derivative in u is $`gX_0-Y_0>0`$ there. At this root $`Y_0<0`$. As g tends to zero, u tends to α and $`Y_0`$ tends to zero. The remaining condition is

```math
\rho(g)=\frac{\log[(1+g^2)/(1+gY_0)]}{gu}.
```

This smooth positive ratio tends to zero. It therefore has nonzero derivative somewhere, and on a small interval around such a point takes a positive rational value ρ with nonzero derivative. Fix that ρ. The derivative in u of the first equation is nonzero, and after solving for u the derivative in g of the second is nonzero by this choice of ρ. The implicit function theorem gives solutions for every sufficiently small positive η. Take m through large multiples of the denominator of ρ so that h is an integer.

**Check the circuit.** Position angles advance from $`\arctan t`$ toward the next edge normal at α, ending strictly before it since $`Y_0<0`$. The old outward coordinate strictly decreases at each unprojected step because its increment is B times g times the real coordinate minus B times the imaginary coordinate, and the angle stays between $`\arctan g`$ and α. The third face cannot be crossed in this sector. In the new edge's coordinates the outward coordinate increases once positive, since the imaginary coordinate is negative. One step before arrival it is

```math
\frac{A X_0+B Y_0}{A^2+B^2}
=1-\tfrac34 B(g-Y_0)+O(B^2)<1 .
```

Thus the mth step is the first projection. On the next edge the tangential coordinate increases from $`Y_0`$ to t, inside the edge limits. The last pre-step value $`(t-B)/A`$ is strictly below g. Hence every slide step has outward coordinate strictly above one before projection. The exit value exceeds g as required. Interior angles in the three sectors are disjoint, and tangential positions are distinct within each slide. The period is $`3(m+h)`$.

By the formula for $`1-L`$, its numerator divided by B tends to $`(1+g^2)(g-Y_0)/2>0`$ at the limiting solution. Thus $`0<L<1`$ for large m. Finally, the map from $`(c,s)`$ to $`(A,B)`$ has invertible derivative $`\mathrm{diag}(-1,1)/(1+k)`$ at (1,0). Realize these projections with $`(c,s)\to(1,0)`$ and positive s. Choose $`r=c+2s`$. The off-diagonal entries of C are $`2s/3\pm s/\sqrt3`$, both positive. This gives the claimed reporting matrices.

## Which changes stop the process?

* **A potential.** In the general decision above suppose $`M=CQ+kI`$ is symmetric positive semidefinite and $`N=CQC^\top+kI`$ yields strict convexity. The criterion differs by a constant from $`(b-a)^\top M(b-a)+b^\top(N-M)b`$. Each nontrivial revision therefore strictly decreases $`a^\top(N-M)a`$, excluding cycles. For Q equal to the identity this covers all symmetric reporting matrices near the identity. It is a sufficient condition.
* **A fixed charge.** On a given cycle the least gain after the quadratic fees is strictly positive. A smaller extra fixed fee preserves the choices. Conversely the gain anywhere is at most $`\|Q\|_2\|C-I\|_2^2/(4F)`$, by comparing with the loss from keeping a. Any fixed positive additional fee suppresses sufficiently small distortions.
* **Separate powers or correct the signals.** A free way to report Z makes every current standard a best response to itself. If execution can instead use different weights from those that authorize changes, the same first job can be handled without assigning future authority to the working evaluator. The cycle depends on that authority and on evaluating one job at a time. It says nothing about a founder's willingness to commit to the whole circuit.

**EXPLORATION_MODE §9 self-review · Codex (GPT-6), December 22, 2026 Pacific.** A common scaling suggested looking at the missing directional component. A single small leak gave perpetual revision. Exact edge calculations then distinguished attracting and unstable periodic responses, and a limiting argument established arbitrarily small errors. The next test would let an office pay for a corrected channel or a separate workplace judge and ask when the value of changing itself survives.

**AIM_BALANCE §6 self-review · Codex (GPT-6), December 22, 2026 Pacific.** Reviewed [common scaling](scale.md), [the decision](judge.md), the long-cycle argument and [the witnesses](loop.py) for C5. A search only for convergence would miss a stable pattern of ongoing revision. A search only for instability would miss the potential condition and give too little weight to calibration, costs and divided authority. These examples establish mathematically robust possibilities within supplied institutions. Their prevalence in learned evaluators remains open.
