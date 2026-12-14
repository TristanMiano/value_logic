# A volume formula that includes ties

**Lemma for T325 · P5-C005 · Codex (GPT-6)** · [Application to actual observations](arrival_groups.md)

The one-dimensional construction is classical. [Domansky](https://arxiv.org/abs/1103.0174), Theorem 1 and Proposition 2, gives the two-dimensional directional identity and decomposition. [Domansky and Kreps (2015)](https://www.mathnet.ru/eng/cgtm254), §5, Theorem 3, already weight simplices by volume times the product of point masses for centered lattice laws without smaller centered supports. Theorem 5 treats smaller supports through an additional decomposition. Use positive volumes and nonnegative barycentric coordinates throughout.

Here we need the sampling cost against the **original independent draws**, including on mixed distributions with atoms. The following proof works directly on the centered span, puts zero mass on flat simplices and allows zero shares on the others. It avoids a preliminary split into lower dimensional laws. The volume principle itself belongs to the earlier work. The formula below could also be approached by perturbing lattice approximations. We have not established priority for the extension.

## Statement and rule

Let $`X`$ have bounded support spanning $`\mathbb R^d`$ and mean zero, $`d\ge1`$. Draw $`X_0,\ldots,X_d`$ independently. Give their simplex weight zero unless it has full dimension and contains the origin. Otherwise let $`w_i`$ be the barycentric coordinates of zero, and let

```math
 W=d!\,\mathrm{Vol}(\mathrm{simplex})\,\tau .
```

Here $`\tau`$ is the fraction of directions from zero staying inside the simplex for all sufficiently short steps. This is one in the interior. On a face use the probability of stepping into the local cone under an independent standard Gaussian direction. For $`W=0`$ assign shares arbitrarily. Then $`W`$ is bounded, $`EW>0`$, and for **any** integrable function $`g`$ of the original draw (including information beyond $`X`$),

```math
 E\left[W\sum_i w_i g_i\right]= EW\, E g .
```

Only the list of $`X`$'s enters the weights. For extra information shared across draws one may first condition on it provided the $`X`$ law stays independent and unchanged and each $`g_i`$ uses its own draw. This is how one handles a fixed private plan.

## Proof

Write $`V`$ for the matrix of $`d`$ independent columns with this law, and $`K(V)`$ for their nonnegative cone. First

```math
 F(x)=E\big[|\det V|\mathbf 1_{\{x\in K(V)\}}\big]
```

is constant almost everywhere with respect to Lebesgue measure. Here is a direct argument covering singular laws. Integrate $`F`$ against a partial derivative $`\partial_j\phi`$ of a smooth compactly supported test function. For nonsingular $`V`$, change variables $`x=Vt`$, $`t\ge0`$. Differentiating along $`V^{-1}e_j`$ in $`t`$ and integrating to the boundary yields the sum over $`i`$ of

```math
 -\det(V)\,\mathrm{cof}_{ji}(V)
 \int_{t_{-i}\ge0}\phi(V_{-i}t_{-i})\,dt_{-i}.
```

The factor uses $`|\det V|^2(V^{-1})_{ij}`$. Drop column $`i`$ in $`V_{-i}`$. If the remaining columns have deficient rank, define the term to be zero. Otherwise the integral times the absolute cofactor is uniformly bounded. Indeed the volume factor for the change to surface measure is the norm of the cofactor column, and any hyperplane cuts a uniformly bounded area out of a fixed ball containing the support of $`\phi`$. This includes $`d=1`$ with point evaluation. The terms therefore extend integrably to zero determinant, agreeing with zero on singular matrices. Conditional on all columns except $`i`$, the cofactor and integral are fixed, while the determinant has mean zero. All distributional derivatives vanish. The constant $`c`$ is positive since independent columns have positive probability of being linearly independent and their cones then have positive solid angle.

Now fix $`X_0=x`$ and take the other columns as $`V`$. For invertible $`V`$, the simplex contains zero precisely when $`-V^{-1}x\ge0`$, in which case $`d!`$ times volume times $`w_0`$ is $`|\det V|`$. For any zero component of $`-V^{-1}x`$, a small Gaussian step $`\epsilon Z`$ requires the corresponding component of $`V^{-1}Z`$ to be nonnegative. Indeed the other barycentric coordinates at that point are $`V^{-1}(\epsilon Z-w_0(\epsilon Z)x)`$ and $`w_0(0)>0`$. The same signs determine membership of $`-x+\epsilon Z`$ in $`K(V)`$ in the limit. On singular $`V`$ the product $`Ww_0`$ vanishes, even for a full-dimensional simplex, by the opposite-face volume formula. Thus by bounded convergence

```math
 E[Ww_0\mid X_0=x]=\lim_{\epsilon\downarrow0} E_Z F(-x+\epsilon Z)=c .
```

The Gaussian smoothing uses the almost-everywhere identity even for fixed atoms $`x`$. Apply the same argument at every position to obtain $`EW=(d+1)c`$ and the claimed marginal formula. ∎

For example, the centered distribution uniform on the four signed coordinate directions in the plane has **no** triangle with the origin strictly inside. Rejecting all ties would discard every informative list. Each nonflat triple containing zero puts it on an edge, with $`\tau=1/2`$. The two endpoints of the edge each get half the share, and the third observation gets none.
