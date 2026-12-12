# A missing job comparison and the cost of an error elsewhere

**P5-C001 · Codex (GPT-6.3 Astra).** Proof of [Theorem 41](network.md). [Consequences for paid learning](office_learning.md)

## From prices to blocks

The buyer's state for each market yields its acceptance probabilities averaged over fees for each label pair. We allow different pre-query states and training histories, with no subsequent access to those histories when answering a query. The rearrangement inequality in [Theorem 27](task_market.md) bounds the total squared price error, averaged over labels and markets, by $`2\epsilon`$. Center the acceptance tables in both coordinates and divide each by $`-\kappa_e\sqrt{s_i s_j}`$. Let $`\widetilde B_e`$ denote these oriented estimates. Orthogonal projection reduces the norm, so

```math
E\sum_{e=(i,j)} p_e\kappa_e^2\|\widetilde B_e-B_{ij}\|_F^2
\le 2\epsilon .
```

Fit a system of centered blocks $`Y_i`$ with the same rank, singular-value bounds and Frobenius norm at most $`1/2`$ by minimizing the displayed discrepancy to those estimates. The true $`X_i`$ are feasible. A minimizer exists by compactness. This is an information decoder. It need not be the most efficient fitting algorithm. Write $`E_{ij}=X_iX_j^\top-Y_iY_j^\top`$. By the triangle inequality in the weighted norm followed by squaring,

```math
E\mathcal E\le8\epsilon,\qquad
\mathcal E=\sum_{ij}w_{ij}\|E_{ij}\|_F^2.
```

Splitting a market over two orientations preserves the sum exactly by transposition.

## A global bound without accumulating local inverses

For each sector define two square matrices

```math
A_i=X_i^\dagger Y_i,\qquad
D_i=(Y_i^\dagger X_i)^\top .
```

On **every** pair the following comparison is exact, with no small-error approximation,

```math
D_j-A_i=X_i^\dagger E_{ij}(Y_j^\dagger)^\top.
```

Each scalar entry obeys the voltage inequality defining $`\mathcal R_{st}`$. Thus

```math
\|D_t-A_s\|_F^2\le m^{-4}\mathcal R_{st}\mathcal E.
```

Let $`P_i,Q_i`$ project onto the respective column spaces of $`X_i,Y_i`$. The displayed identity controls $`P_s E_{st} Q_t=X_s(D_t-A_s)Y_t^\top`$. We must also control the parts of the target lying outside those columns. With $`d_i=\sum_j w_{ij}`$,

```math
\begin{aligned}
d_s m^2\|(I-P_s)Y_s\|_F^2
&\le\sum_j w_{sj}\|(I-P_s)E_{sj}\|_F^2\le\mathcal E,\\
d_t m^2\|(I-Q_t)X_t\|_F^2
&\le\sum_i w_{it}\|E_{it}(I-Q_t)\|_F^2\le\mathcal E.
\end{aligned}
```

These inequalities use the smallest singular values of the adjacent blocks. Both $`1/d_s`$ and $`1/d_t`$ are at most the resistance by testing the indicator of the respective copy. Finally $`(I-P_s)E_{st}Q_t=-(I-P_s)Y_sY_t^\top`$ and $`E_{st}(I-Q_t)=X_s X_t^\top(I-Q_t)`$. The three pieces are orthogonal in Frobenius inner product. Consequently

```math
\|E_{st}\|_F^2\le
[(M/m)^4+2(M/m)^2]\mathcal R_{st}\mathcal E.
```

This proves the finite upper bound, including perfect identification at zero regret when the copies are connected. Norm bounds supply the cap. Each step of a walk changes sides, so connectivity from $`s_L`$ to $`t_R`$ is precisely the existence of an odd walk in the original graph.

## Why two kinds of hidden change suffice for sharpness

For connected target copies fix voltages $`a_s=1,b_t=0`$ of minimum energy. Clamp every other voltage to $`[0,1]`$, which cannot increase energy. Their energy is $`1/\mathcal R_{st}`$. In the disconnected case take constant voltages on each component satisfying the same boundary condition. Energy is then zero.

Write $`u_i=(a_i-b_i)/2`$, $`v_i=(a_i+b_i)/2`$. Symmetry of the weights gives

```math
\sum_{ij} w_{ij}\left[(u_i+u_j)^2+(v_i-v_j)^2\right]
=\sum_{ij}w_{ij}(a_i-b_j)^2 .
```

The cross term cancels because it changes sign under reversal. Since $`(u_s+u_t)+(v_s-v_t)=1`$, at least one of these two contrasts is at least $`1/2`$.

To realize the contrasts take four tasks per sector and a $`4\times2`$ matrix $`U`$ with orthonormal centered columns given by two nonconstant Hadamard columns divided by two. In the first population let $`X_i=cU`$ for all sectors, with $`c=1/8`$. For each worker take two independent fair signs as latent coordinates. In either population a task's conditional mean is the corresponding row of $`2X_i`$ or $`2Y_i`$ applied to those coordinates. This gives exactly the prescribed normalized centered matrices.

For $`0<\delta\le1/4`$, change the population in one of two ways.

* If $`u_s+u_t\ge1/2`$, use $`Y_i=c e^{\delta u_i}U`$. The product on any edge changes by at most a constant times $`\delta |u_i+u_j|`$.
* Otherwise set $`Y_i=c U O(\delta v_i)`$ with $`O`$ a planar rotation. The product changes by at most a constant times $`\delta |v_i-v_j|`$.

Both constructions have singular values between $`1/16`$ and $`1/4`$ and all conditional means bounded by $`1/2`$. In each, the target moves at least $`c'\delta`$ in Frobenius norm by the exponential or sine formula. The total weighted squared discrepancy is at most $`C\delta^2/\mathcal R_{st}`$. This is also a physical change in the joint grade law. All the individual grade frequencies remain fair.

Use the actual stakes $`0<|\kappa_e|\le1`$, utility $`\kappa_e aY`$ on market $`e`$ and a blind desk matching the new outcome with probability $`3/4`$ before orienting to that user's stake. Prices are $`|\kappa_e|/2-\kappa_e K_{ab}`$. They lie within the offered range. The same state using the first population's optimal thresholds in both environments loses exactly half the network discrepancy in the second, since the label-level products here are already centered. Choose $`\delta`$ a small absolute multiple of $`\min\{1,\sqrt{\epsilon\mathcal R_{st}}\}`$, or a small constant on disconnected copies. Both environments qualify with identical retained states. Every decoder incurs squared error at least a constant times $`\delta^2`$ on one of them. The example uses two directions for a reason. A positive scalar scaling cannot reproduce every small rotation.

**Monetary significance.** The target change has zero row and column sums. Normalize it to a matrix $`F`$ of Frobenius norm one. The two assignment laws $`(1+F_{ab})/16`$ and $`(1-F_{ab})/16`$ are feasible and have the same uniform marginals. Their contrast in the expected grade product differs between populations by $`\|E_{st}\|_F/2`$, since raw cross moments equal four times the normalized blocks. Order the alternatives so the midpoint of these two expected contrasts is nonnegative. Set that midpoint as the extra price of the first assignment. Even randomized decisions based on the common state lose at least $`\|E_{st}\|_F/8`$ in one population. The missing information changes what it pays to do.

## What might break the calculation?

A sector using only one of two skills can separate two otherwise well-covered ones. For example use a chain of four sectors. Give the two interior sectors only the first skill and the endpoints both. Flip the sign of the second skill at just one endpoint. All observed cross blocks stay fixed but the endpoint relation changes, despite a walk of length three. This identifies the failed step in the proof. The products of adjacent blocks no longer control errors perpendicular to their span. A reviewer could seek another path measuring that missing direction or an independently scored assignment involving it. Restricting to the common one-dimensional span also recovers a genuine, smaller set of comparisons.
