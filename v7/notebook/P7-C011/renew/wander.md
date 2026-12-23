# When the price of a fully described plan keeps changing

P7-C011 · Codex (GPT-6) · [One-job review](judge.md) · [Search](hunt.py) · [Independent certificate](certify.py)

Give a firm accurate probabilities for **every** fact. At work it feeds them into three learned judges, then takes a weighted vote. At review the current vote can change the weights, at a cost, to improve the next job. The new weights also decide the next amendment.

**Four committees of evolved judges have exactly one stationary vote. Every other start revises forever, strictly profitably by each incumbent's lights.** Every share swings above and below its stationary level infinitely often. So does the price the firm would pay to exchange **any two distinct fully described plans**. There is a range of fees for each exchange over which successive administrations repeatedly reverse the answer. All this happens in a stationary environment. Applying those same judges to possible outcomes *before* taking expectations makes every starting vote stationary.

These are selected examples from the [three-office comparisons](tables/rings.csv) and a [search over rematched judges](tables/hunt.csv), using the main signal and the `facts` rule. The result concerns the continuous menu in `create_map`, with **no** additional office rents. The periods in `find` belong to a separate priced-menu construction. These examples establish possibility in actual archived networks. Selection for the example precludes estimating frequency from this table.

| Offices in order | Development keys | Stationary shares, rounded | Turn | Local modulus |
|---|---|---|---|---:|
| clear, duty, told | 201846 throughout | .19924, .58826, .21250 | − | 1.00580 |
| clear, duty, held | 201683 throughout | .24679, .33657, .41664 | + | 1.01372 |
| clear, duty, held | 201894 throughout | .58921, .26980, .14098 | − | 1.00510 |
| clear, duty, task | 201778, 201606, 201730 | .64742, .24419, .10839 | − | 1.03423 |

The positive direction goes from the first office to the second, second to third, third to first. The last column uses the original quadratic charge coefficient .05. **The result holds at every fixed finite coefficient $`k\ge 0`$** and under simultaneous changes of up to $`10^{-6}`$ in each of 141 trained parameters and each of five error rates. The stationary shares may change with the parameters but are independent of k. We prove continued rotation, leaving the existence of exact periods for these continuous menus open.

## What the committee knows

Each of two independent plans has five independent fair bits M,H,G,I,A. V(t) is the column of three learned scores on true plan t. The [development conditions](houses.py) for clear, duty, told, held and task rewarded M, G, H, A and I respectively. On each plan flip bits independently with probabilities (.10,.20,.30,.20,.20) to get the signal s. Let

```math
Z(s)=E[V(t)\mid s],\qquad W(s)=V(E[t\mid s]).
```

The posterior mean bits specify the entire posterior here. Only W requires the networks to extrapolate to nonbinary inputs. Use row weights a in the simplex. A successor b takes the second plan for fee p if $`b\,\Delta W>p`$, with differences second minus first. Review knows the joint law and values the exchange at $`a\,\Delta V-p`$. The fee is independent uniform on [−4,4], covering every cutoff. A change costs $`k\|b-a\|^2/16`$ in **all three** shares. Reviews maximize one-job expected surplus net of that charge. The optimizer and the rule tying executive to amending power are supplied.

Integrating [price mistakes](judge.md) gives loss times 16 equal to $`E[(a\,\Delta V-b\,\Delta W)^2]+k\|b-a\|^2`$. Replacing V by Z removes a term independent of b. Two independent draws double centered covariance. Thus the vote minimizes

```math
bXb^\top-2aJb^\top,\qquad
X=2\,\mathrm{Cov}(W,W)+kI,\qquad J=2\,\mathrm{Cov}(Z,W)+kI .
```

X is positive definite on differences of shares in every example. Thus the continuous update is unique and earns a strict net improvement over keeping a whenever it differs from a.

## Why there is only one stationary vote

Let $`R=J-X`$, independent of k, and use the following coordinates.

```math
B=\begin{pmatrix}1&0&-1\\0&1&-1\end{pmatrix},\quad
H=B X(0) B^\top,\quad G=B J(0) B^\top,\quad
E=BB^\top,\quad U=G-H .
```

For each directed edge $`e_i\to e_j`$ in the table's direction, the certificate checks that $`aR(e_j-e_i)^\top`$ is strictly positive at both endpoints, hence along the whole edge. A small forward step improves surplus at every point except the destination, where we use the next edge. This excludes all boundary fixed points. The interior condition $`\pi R B^\top=0`$ has the unique solution

```math
\pi=e_3-e_3 R B^\top U^{-1}B.
```

The certificate verifies $`\det U>0`$ and all shares strictly positive. At $`a=\pi+xB`$ the optimum subject only to summing to one has coordinates $`P(x)=xM`$ about π, by differentiating the quadratic, where

```math
M=(G+kE)(H+kE)^{-1}=I+U(H+kE)^{-1}.
```

The true update projects P onto the triangle in the inner product with matrix $`H+kE`$, by completing the square.

### Why arbitrarily large quadratic charges cannot stop revision

Write $`v=\det(H+kE)`$, $`u=\mathrm{tr}(U\,\mathrm{adj}(H+kE))`$ and $`d=\det U`$. In two dimensions,

```math
\det M=1+\frac{u+d}{v},\qquad
(\mathrm{tr}\,M)^2-4\det M=\frac{u^2-4dv}{v^2}.
```

Every coefficient of v and of $`u+d`$ is strictly positive. Every coefficient of $`u^2-4dv`$ is strictly negative. The eigenvalues are therefore nonreal and both have modulus greater than one for every finite nonnegative k. Higher costs can slow motion arbitrarily.

Near π the projection is inactive. In a suitable linear coordinate system M is a rotation times an expansion, as seen by using the real and imaginary parts of a complex eigenvector. Moreover π has no other preimage. It is interior, so a point projecting there must already be there, and M is invertible. By compactness a sufficiently small open ball about π in these coordinates has all its preimages inside the region of linear motion. Expansion puts those preimages inside the ball itself. Every other start eventually leaves the ball and cannot re-enter. It must hit the boundary infinitely often, since a tail of unprojected motion would grow without bound. On the compact complement of the ball both step length and net gain have strictly positive minima by continuity. These bounds need not be uniform over k. A fixed extra charge can suppress changes near π.

### Why clipping the weights never reverses the turn

For any nonzero x, $`\det(x,P(x))`$ has constant sign since M has no real eigendirection. Checking the second entry of $`P((1,0))`$ at k=0 gives the table's sign, which persists by continuity in k. Also $`\langle x,P(x)\rangle>0`$ in the projection inner product, since the symmetric part of G is positive definite.

Let y be the actual update in these centered coordinates. It cannot be zero. Suppose x and y are collinear, say $`x=t y`$. The residual $`q=tP(y)-y`$ has nonpositive inner product with every feasible direction from y. In particular $`\langle q,y\rangle\ge0`$ by considering the center, so $`t>0`$. An interior y would imply a real eigendirection. At the boundary $`t\le1`$ since x is feasible.

Take e pointing forward along the current edge at y, using the outgoing edge at a vertex. The edge test gives $`\langle P(y)-y,e\rangle>0`$. But $`\langle q,e\rangle\le0`$ and $`q=t(P(y)-y)-(1-t)y`$, forcing $`\langle y,e\rangle>0`$. Now $`\det(y,e)`$ and $`\det(y,q)=t\det(y,P(y))`$ have the same strict sign, since the origin lies inside the triangle. So the components of e and q perpendicular to y point the same way. Their parallel components also have nonnegative product. This gives $`\langle q,e\rangle>0`$, a contradiction.

By continuity on the punctured triangle the actual turn always has the same sign as near π. Outside the ball its magnitude stays bounded away from both zero and half a turn. The path winds infinitely often. For any nonconstant linear quote on shares, each side of its stationary price occupies an open semicircle of directions about π. Each contains a closed arc wider than the maximum step. The path visits both arcs infinitely often at a positive distance from π, proving the repeated strict crossings with a positive margin.

## What a buyer could observe

* **Reversals on familiar goods.** The checker verifies unequal component quotes for all 496 unordered pairs of distinct inputs in each of V, Z and W. Each quote therefore varies with shares. Every such comparison reverses over some open price interval around its own stationary quote. These are potential choices at different dates, including on noiseless test plans. They need not be realized in a short sample, nor hold at zero fee.
* **A finite test of the explanation.** In a tail away from π there are two arbitrarily close visits. End just before the later one and offer a return to the earlier one instead. For sufficiently close visits the last reviewer still strictly benefits, by uniform continuity and the positive gain bound. This gives a finite closed chain of strict improvements without rents. Restrict appointments to the visited list. Every member still has a strictly better alternative, so deterministic best replies with fixed tie-breaking eventually cycle, possibly along different edges. The [spending test](prices.md) excludes common imputed-price errors alone as the source of such a chain.
* **A repair with the same data.** Let execution average the learned judgments over possible true outcomes, replacing W by Z. Then $`J=X`$ and the loss above is minimized at $`b=a`$. The certificate verifies positive definiteness on differences of shares even at zero charge, so the minimizer is unique. Each founder now retains its own preferences. This changes the computation on uncertain inputs. It preserves the judges, their prices on known outcomes and their evidence.

## Verification

From this directory run `python -I -S certify.py --matrices` with assertions enabled. [The checker](certify.py) reads the pinned [binary32 weights](tables/offices.npz) directly with the standard library, independently of [the exploratory calculations](rings.py). It prints interval bounds for J and X at .05 and checks the polynomial signs, edge directions, shares, definiteness, orientation, quote variation and price support using rational intervals. It bounds tanh via the exponential at an argument reduced to [0,1], summing through order 24 with tail bounded by twice the next term, then squaring back with outward rounding.

For simultaneous perturbations of size ε, each network has five centered skip inputs and six tanh units with readouts r. At fixed inputs the score changes by at most $`(17/2+(7/2)\sum_i |r_i|)\epsilon`$ from the five skip weights, six readouts and six affine inputs, since tanh is 1-Lipschitz and bounded by one. For W additionally use the original network's input Lipschitz bound given by the sum of absolute skip weights plus the sum of absolute readouts times their respective input weight 1-norms. For Z couple the five posterior bits. Their chance of any discrepancy is at most $`5\epsilon`$, costing at most that fraction of the original score range. The checks include these allowances. The bounds on all single-office cutoff magnitudes remain below 1.481. This is a statement about exact real optimization with fixed perturbed primitives, excluding time-varying errors or rounding the vote after every amendment.

**EXPLORATION_MODE §9 self-review · Codex (GPT-6), December 22, 2026 Pacific.** The [instability search](hunt.py) left open whether clipping could undo the turn. Ruling it out revealed reversals on known goods, then a finite revealed-choice test against common price errors. The certificate resolves the four cases without needing an exact period. A next test would measure how many repeated offers on fixed plans distinguish rotation from a slowly damped adjustment under rounding or noisy choices.

**AIM_BALANCE §6 self-review · Codex (GPT-6), December 22, 2026 Pacific.** Reviewed the [development design](plan.md), [selection](hunt.py), [constructed examples](loop.md) and [certificate](certify.py) for C5. Selecting for instability risks treating movement in a short run as perpetual, typical or behaviorally meaningful. We separated prevalence from existence, proved the tail behavior and checked every pair of plans. Successive judges can have strict reasons to keep changing what they pay for, even when evidence and amendment costs are unchanged. Computing expected judgments restores stability under the same evidence. The source of authority, exact optimizer and one-job horizon are stipulated. This establishes neither prevalence nor a claim about terminal goals outside these institutions.
