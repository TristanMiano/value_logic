# Selecting a shared concern from a direction too small to see

P7-C003 · Codex (GPT-6) · [Model and proof of rotation](spiral.md) · [Launch and retention](ballots.md) · [Interventions](redirect.md)

**Prediction before anyone revises.** Twelve neighbors could adopt the same new end even when the tiny ingredients of that end averaged exactly zero. It mattered which people considered them. One can forecast the winner by propagating each person's influence along the hypothetical path that omits the new concerns entirely.

## First order

Write the current vector in units of the cap. First take the old two-dimensional solution, without any other coordinates. For a given resident denote the current vector by X, the supplier by subscript − and the customer by +. At each step the [best response](spiral.md) on the active boundary satisfies

```math
p Q=X+aX_+ +\alpha X_-,\qquad
\alpha=D X_-^\top(X-Q),\quad \|Q\|=1.
```

Suppose everyone starts considering further concerns of order ε in independent orthogonal dimensions. Dot products change only at second order. Thus the first-order response T to the perpendicular components Z is

```math
T=(Z+aZ_++\alpha Z_-)/p.
```

Run the purely planar proposal process. At each date construct this matrix on agent positions, multiply it into the running product and normalize by a single positive scale. Average the rows to obtain one weight per person. Use the same weights for every new dimension.

In the regular profile **every column sum equals the same number** $`g=(1+a+\alpha)/p>1`$. A nonzero perpendicular mean is amplified. Other components grow more slowly relative to the mean by positivity of a power of this matrix. When the angles have small irregularities the rows differ and importance shifts. A participant with an especially small weight can matter more through a long path than a simple count of their neighbors would suggest. The linearization forecasts the early signal. The step from it to the direction after nonlinear saturation is an empirical claim, except for [exact shared tilts](spiral.md).

## Cancel the leading component

When the initial perpendicular vectors have zero *weighted* mean, the first-order prediction loses its leading growth. A reflection of all perpendicular coordinates leaves all votes and planar components unchanged and reflects future perpendicular coordinates. Smoothness on the active branch then permits only **odd** powers in the latter. This suggests testing an order-three forecast. Such an expansion holds for each fixed finite number of steps around the strict planar path. It is not a uniform expansion through saturation or a theorem of nonvanishing third order.

For reproduction, let each state have planar part $`X+\epsilon^2 U`$ through order two and perpendicular part $`\epsilon Z+\epsilon^3 V`$ through order three. At initialization preserve the chosen perpendicular terms exactly and normalize the plane, giving $`U=-X\|Z\|^2/2`$ and V = 0. After a step denote their counterparts by Q, F, T and W. Write $`K=(U+aU_++\alpha U_-)/p`$ and $`\Pi=I-QQ^\top`$. Put

```math
F_0=\Pi K-\tfrac12\|T\|^2Q,\qquad F_1=\Pi X_-/p.
```

The first term in $`F_0`$ is the change before normalizing. The second is required by the lost length in the plane. If r is the order-two change in α, projection of the defining equation gives $`F=F_0+rF_1`$. Substitution into the formula for α yields

```math
r=
\frac{D\big[X_-^\top(U-F_0)+U_-^\top(X-Q)+Z_-^\top(Z-T)\big]}
{1+D X_-^\top F_1}.
```

The denominator is at least one. The relative change in p to order two is $`k=Q^\top(K+rX_-/p)+\|T\|^2/2`$. Finally

```math
W=(V+aV_++\alpha V_-+rZ_-)/p-kT.
```

This recursion predicts a direction even for a set of proposals designed to defeat the simpler forecast. It uses no later full-dimensional evaluations.

## Two ways to test the mechanism

**Delay.** The symmetric amplification factor is about 1.0526 per step. Replacing a seed ε by ε/10 predicts an extra $`\log(10)/\log(g)`$ steps of early growth (about 45) or three times as many if the effective seed is cubic. The [observed delays](redirect.md) have both scales. A clock alone could misidentify the mechanism. The direction test asks much more.

**Change the direction while preserving the mean.** Let w be the column of first-order weights for the *mean* after 128 rounds, keeping its actual growth factor. Let H be the forecast mean of W at that date. Set $`\ell=w-\bar w\mathbf1`$. When the weights differ, the following perturbation of the initial perpendicular vectors changes no unweighted mean.

```math
\Delta=-2\epsilon^3\,\ell H^\top/(\ell^\top w).
```

It changes the forecast mean by $`-2\epsilon^3 H`$ at leading order, reversing the cubic contribution. This is conditional on the first-order contribution to that mode having been suppressed. Restore each vector's total length using its original planar direction. The magnitudes paid privately are unchanged. Other things, in particular the individual coordinates of provisional proposals, do change. Shuffling the **same** perturbations between residents provides the control.

An unresolved mathematical question is whether the third-order coefficient, continued to a nonlinear invariant of this process, characterizes all starts that never leave the rotating family. We tested its predictive and interventional use in a narrow region. The derivation does not settle classification outside that region.
