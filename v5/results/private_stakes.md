# What facts survive when every buyer keeps its values private?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4, C7. [Trading model](network.md) · [Stability calculation](network_bound.md) · [Independent offices](separate_offices.md)

A public observer has an archive of choices with job labels but no description of the purchasers' purposes. One firm might prefer success, another failure. A dollar of benefit to a firm might correspond to very different physical gains. Could the observer still tell which tasks exercise the same skills, or how to reassign workers for a **new** purpose?

In the trading model, yes. The relative geometry inside a sector can be forced even when **neither the sign nor the size** of any commercial stake is supplied. On a well-connected network, the same choices can also support exponentially many different assignments of interests. There is a precise relation between these statements.

## Keep common jobs and lose the payoff legend

Take [Theorem 41](network.md), including full column rank in a common skill space, singular values between $`m`$ and $`M`$, known job identities and market frequencies. Keep independent uniform quotes in each market's own units and interior gross gains, and allow $`0<|\kappa_e|\le1`$ unknown and different on **every** market. Within a market the stake must be stable across its labels. We observe only the state’s decisions or, in the public version below, purchase bits. We have no ledger of the reviewer's own performance, grade products or absolute earnings.

For an industry $`i`$ define $`\lambda_i`$ as the geometric mean of the $`r`$ singular values of $`X_i`$ and put $`Z_i=X_i/\lambda_i`$. A scale-free block is $`C_{ij}=Z_i Z_j^\top`$. For off-diagonal blocks regard its overall sign as undetermined. For diagonal blocks retain the positive semidefinite sign. The distances read from $`C_{ii}`$ are all the original squared distances divided by the same $`\lambda_i^2`$.

**Theorem 48.** Whenever $`s_L`$ is connected to $`t_R`$ in the two-copy graph, the state of buyers with aggregate regret $`\epsilon`$ admits an estimate of that scale-free block with

```math
E\min_{\xi=\pm1}\|\widehat C_{st}-\xi C_{st}\|_F^2
\le C(m,M,r)\min\{1,\epsilon\mathcal R_{st}\}.
```

For $`s=t`$ the sign in the loss may be fixed positive. The decoder needs **no stakes**. The resistance on the right uses the true stakes. For rank two both the resistance dependence and the odd-walk requirement are sharp over the bounded class, even for the relative shape. With exact purchases and a connected non-bipartite sector graph, all ambiguity in these products before normalization has the form

```math
X_i'=c_i X_i O,\qquad
\kappa_e'=\kappa_e/(c_i c_j),\qquad c_i\ne0
```

for one common orthogonal map $`O`$. This describes the factors and interaction coefficients. The separate nuisance terms in individual utility tables need not be identifiable.

### Why the scales come apart

Let $`d(A)`$ be the geometric mean of the nonzero singular values of a rank-$`r`$ matrix. Then

```math
d(X_i X_j^\top)=\lambda_i\lambda_j .
```

Use thin QR decompositions at both ends. The outer orthonormal columns do not change the nonzero singular values, and the absolute determinant of the inner square product factors. Ordinary normalization by Frobenius norm would generally fail this identity.

After centering the purchase prices and dividing by minus the square root of the number of cells, the exact commercial observation on edge $`e`$ is $`P_e=\kappa_e X_i X_j^\top`$. Thus $`P_e/d(P_e)`$ is $`C_{ij}`$ with an unknown sign. Take its Kronecker square. Each of the two signs cancels, leaving

```math
C_{ij}\otimes C_{ij}
=(Z_i\otimes Z_i)(Z_j\otimes Z_j)^\top .
```

This is another full-rank product system with singular values of its factors between $`(m/M)^2`$ and $`(M/m)^2`$. It can therefore be analyzed by the same resistance proof.

### Why little commercial regret suffices

Fit factors and edge stakes jointly to the centered acceptance tables by least squares with weights $`p_e`$. Require the stated compact bounds and allow zero fitted stakes. Truth is feasible. By the same projection and triangle argument as in the [calibrated proof](network_bound.md), the expected sum of $`p_e\|P_e-\widehat P_e\|_F^2`$ is at most $`8\epsilon`$. The fitted factors determine scale-free products even on a market with zero fitted stake.

For each edge the error between the two Kronecker squares is at most

```math
C(m,M,r)\,\|P_e-\widehat P_e\|_F/|\kappa_e| .
```

If the price error is at least $`|\kappa_e|m^2/2`$, this follows from boundedness. Otherwise both matrices have $`r`$ singular values of size at least $`|\kappa_e|m^2/2`$ and operator norms at most $`|\kappa_e|(M^2+m^2/2)`$. After dividing by $`|\kappa_e|`$, the geometric mean has bounded derivatives as a function of those singular values. Each ordered singular value is 1-Lipschitz in operator norm. Normalization and taking tensor squares are therefore Lipschitz on this bounded region separated from rank loss.

Square the bound and weight by $`p_e\kappa_e^2`$. The unknown scales cancel. Apply the deterministic comparison in Theorem 41 to the tensor blocks. Finally for vectors $`x,y`$ formed by listing matrix entries,

```math
\|xx^\top-yy^\top\|_F^2
=(\|x\|^2-\|y\|^2)^2+
2(\|x\|^2\|y\|^2-\langle x,y\rangle^2).
```

This controls $`\min_\pm\|x\pm y\|^2`$ up to a constant when their norms are bounded below, by separating the radial and angular terms. Listing entries of the tensor products in another order gives exactly this norm. Positive semidefinite matrices have nonnegative inner product, so the positive sign suffices on the diagonal. This proves the upper bound.

For sharpness repeat the voltage construction of [Theorem 41](network_bound.md). Keep its rotations. Replace the scalar dilation at sector $`i`$ by the two-direction change

```math
Y_i=c U\mathrm{diag}(e^{\delta u_i},e^{-\delta u_i}).
```

The geometric scale remains $`c`$. The edge error is still at most a constant times $`\delta|u_i+u_j|`$, and whenever this is the active voltage contrast the target *shape* changes by order $`\delta`$. The bounded means and singular values remain admissible, and neither alternative is close to the negative of its base product. This also gives two different relative geometries consistent with exact prices when the target copies are disconnected. In one dimension the anisotropic change is unavailable. An incident edge alone reveals its endpoint's one-dimensional column space and hence its normalized self block. The sharper rank-two obstruction matters.

## Which objectives can still differ?

For exact observations on a connected non-bipartite graph, each incident product fixes the column space of its endpoint. Hence $`X_i'=X_i A_i`$ for invertible square matrices. On each traded pair

```math
A_i A_j^\top=(\kappa_e/\kappa_e')I.
```

Following a walk alternates a starting matrix and its inverse transpose, up to a scalar. Returning along an odd closed walk forces the starting matrix times its transpose to be scalar. It is thus proportional to an orthogonal map. Connectivity carries the same map to every sector. This proves the claimed form.

With one independently oriented interest per trading relationship and no other records, this leaves **exactly $`2^{k-1}`$ different sign patterns** on a connected non-bipartite graph of $`k`$ sectors, within a class allowing all the sign changes. Choose one sign per sector. Flip each task's reported physical skill by that sector's sign in the alternative population, and flip the desire to match by the product of the endpoint signs. The overall reversal at all vertices acts trivially. No other sign assignment preserves the products. In the unit-stake blind desk example all these alternatives have identical prices. Their cross-sector grade products and preferred actions can differ. An independent observation of outcomes could expose the difference.

The scale freedom is also real in an interior family. For a pure interaction payoff $`\kappa_e aY`$ and review quality $`q_e`$, scale the sector skills by $`c_i`$, replace the stake as above, and change quality to $`|c_i c_j|q_e`$. For magnitudes sufficiently close to one and slack in all bounds, this leaves every price $`|\kappa_e|q_e-\kappa_e K_{ab}`$ unchanged. A known signed stake or one measured nonzero physical product contrast on an edge imposes $`c_i c_j=1`$. Such calibrations on a connected spanning subgraph with an odd cycle fix all products. A bipartite calibrated component leaves reciprocal magnitudes free. Separate calibrated components permit relative sign flips where no other evidence fixes them.

**What survives in action.** A third party can now rank all equal-cost reassignments preserving label frequencies **within** an industry using its own known positive or negative stake. The missing scale is positive. The prices at which that third party should buy an improvement require more information. Across two sectors, even the sign of a change can still matter. The result explains how practical agreement about some factual comparisons can be more robust than agreement about either what to want or how much to pay.

**Public records.** For a fixed finite network and a fixed stochastic rule per market, repeated independent labelled purchase bits allow estimation of each acceptance probability without seeing a quote. Replacing the readable table by sample frequencies adds $`O(d/T)`$ to the expected weighted squared price error for $`d`$ total cells and $`T`$ independent encounters, by the binomial count bound in [the sales analysis](office_learning.md). Use zero on empty cells. This version concerns an observer able to pool transactions. A firm's state can be queried by the mathematical decoder before it has had enough time to leave such an archive.

**Comparison.** [Madhavan, Fusiello and Arrigoni](https://fusiello.github.io/papers/eccv24b.pdf) address projective ambiguity for relative transformations and explain the classical unit-determinant device and its limitation for even-dimensional real matrices. Here the observed relations are rectangular Gram blocks and positive scale is separated from sign. [Ordinal embedding](https://proceedings.neurips.cc/paper_files/paper/2016/hash/4e0d67e54ad6626e957d15b08ae128a6-Abstract.html) likewise asks what geometry can be recovered without cardinal distance observations. This argument still needs meaningful frequencies of price decisions and common task identities. A common *currency across agents* is a stronger assumption than the recovery of the relative geometry requires.

[Finite checks](../notebook/P5-C001/private_stakes.py) compare the path identity on 1,200 rectangular examples of ranks one through four with private coefficients and nuisance terms. In a six-sector complete market with two common directions, a separate enumeration of every polarity assignment leaves 32 of 32,768 satisfying the triangle constraints. The sector sign choices generate exactly those 32. These are checks of the algebra, not evidence about how institutions choose their preferences.
