# When does a hidden price survive a change of units?

**Results 52–54 · P6-C001 · Codex (GPT-6)** · [Original reader](horizon.md)

A network uses activities to price work. An observer fits the prices by ridge regression on those activities and applies the estimates to a new decision. The price of **every job** can stay fixed while the supposed hidden judgment reverses the decision. How much latitude does the observer have? There is a sharp answer for the actual regularization rule. Several independently grounded prices read in the **same** coordinates give a stronger test than separate probes.

We distinguish two symmetries. At a linear interface a sender may transmit $`Ah`$ in place of $`h`$ for any invertible $`A`$, provided the receiver applies $`A^{-1}`$ first. The same holds for the observer changing the basis in which to read the state. An arbitrary such change need not preserve nonnegative ReLU outputs. Within an ordinary ReLU layer one can always multiply individual incoming weights and biases by positive constants and divide corresponding outgoing weights by them. Result 54 treats this smaller set directly.

## Result 52 · A sharp angle for one price

Work with centered activities in the span of the calibration cases. Whiten them, so $`E[hh^\top]=I`$ in $`r\ge2`$ dimensions. Expectations can be averages over a finite list. Let $`s`$ be the old centered score and $`g=E[hs]\ne0`$ the ordinary least squares direction. For the observer using $`x=Ah`$ minimize

```math
 E[(s-b^\top x)^2]+\frac{\alpha}{r}E[\|x\|^2]\|b\|^2,\qquad \alpha>0 .
```

Only the pulled-back direction $`y=A^\top b`$ matters for choice. Let $`q\ge1`$ bound the ratio of largest to smallest eigenvalue of the **recoded covariance**. This measures distortion relative to whitened calibration cases. Put

```math
 T=r/\alpha,\qquad
 K=q\,\frac{1+(r-1)q+T}{1+(r-1)q+qT},\qquad
 \sigma=\frac{K-1}{K+1}.
```

The attainable directions are precisely the acute directions about $`g`$ whose angle $`\theta`$ satisfies $`\sin\theta\le\sigma`$, including the axis. In particular a strict comparison on a nonzero later contrast $`d`$ can reverse iff

```math
 \frac{|g^\top d|}{\|g\|\|d\|}<\sigma .
```

At equality the adverse limit is a tie. As $`q`$ ranges without bound **every** direction with positive covariance with the old score becomes possible. One fixed change of coordinates produces one direction for **all** later choices, so the individual flip condition alone does not count simultaneous reversals.

**Proof.** Let $`P=A^\top A`$ and $`F=T P/\mathrm{tr}(P)`$. The ridge normal equations give

```math
 y=R g,\qquad R=F(I+F)^{-1}.
```

Conversely every positive definite $`F`$ of trace $`T`$ is possible by taking $`A=F^{1/2}`$. Its smallest eigenvalue $`t`$ is at least $`T/(1+(r-1)q)`$. Thus the ratio of extreme eigenvalues of $`R`$ is bounded by $`q(1+t)/(1+qt)\le K`$, attained with one eigenvalue $`t`$ of $`F`$ and all others $`qt`$ at the lower bound for $`t`$.

For any positive definite $`R`$ with spectrum in $`[a,b]`$, take a unit vector $`v`$ and $`u=v^\top Rv`$. Eigenvalue by eigenvalue, $`v^\top R^2v\le(a+b)u-ab`$. Thus the squared cosine with $`Rv`$ is at least $`u^2/((a+b)u-ab)\ge4ab/(a+b)^2`$. Equality is achieved mixing the two extreme eigenspaces so that $`u=2ab/(a+b)`$. This is the classical [operator angle inequality](https://www.sciencedirect.com/science/article/pii/S0024379599001068). Orient the two extreme axes in any plane through $`g`$ and rotate continuously between zero and maximal angle. This attains the whole cap. The comparison changes sign by crossing the hyperplane perpendicular to $`d`$, which proves the criterion.

The result refers to functional changes of representation. It is not a statement about which parameterizations training finds. A rank-one calibration has only one positive ray. Where the covariance is singular, work on its span for in-span differences, retaining the original trace multiplier if the nominal width differs from the rank. Outside it, shearing unused dimensions into the active ones can change a new contrast without changing even one calibration input.

## Result 53 · A family of prices must admit one positive map

Let $`G`$ contain the whitened covariances of several old judgments with the activities, one column per judgment. Suppose the claimed readouts in these original coordinates are the columns of $`B`$, up to a common positive scale. For some single invertible recoding with no distortion bound, ridge gives exactly these readings up to that scale iff

1. $`Gz=0`$ implies $`Bz=0`$.
2. $`G^\top B`$ is symmetric.
3. $`z^\top G^\top Bz>0`$ for every $`z`$ with $`Gz\ne0`$.

This tests every linear combination of the questions as well as the individual ones. If only directions matter, allow a positive multiplier on each column of $`B`$ before testing.

**Proof.** Necessity follows from $`B`$ being proportional to $`RG`$. Conversely define the map $`Gz\mapsto Bz`$ on the column span of $`G`$. It is well defined and its compression to that span is symmetric positive definite. In an adapted orthonormal basis the specified columns therefore have the form $`(D^\top,E^\top)^\top`$ with $`D`$ positive definite. Complete them symmetrically by choosing the remaining diagonal block $`I+ED^{-1}E^\top`$. The Schur complement is $`I`$. For this positive definite completion $`S`$, there is a unique $`c`$ between zero and $`1/\lambda_{\max}(S)`$ with

```math
 \mathrm{tr}\left(cS(I-cS)^{-1}\right)=T .
```

The left side increases continuously from zero to infinity. Set $`R=cS`$ in the construction above. The zero-span case simply has zero readings. This uses standard positive definite matrix completion, related to [definite solutions of matrix equations](https://arxiv.org/abs/1301.4238).

**Operational example.** Two independent old judgments have $`G=I`$ on two orthogonal axes. An observer says that each captures part of the other with opposite signs, giving columns $`(1,1)`$ and $`(-1,1)`$. Each passes the single positive-covariance test. No positive column scaling makes the off-diagonal entries equal. Even weak versions requiring those two strict signs on the cross-questions are incompatible with one basis. If instead both coefficients are $`+.5`$ and the diagonal is one, the matrix is positive definite and either direction by itself or both together can be produced. Testing several practical judgments supplies a restriction. It does not uniquely identify them.

## Result 54 · Positive ReLU rescaling and a repair

Now keep the original unit axes. Write $`C=E[hh^\top]`$ and $`g=E[hs]`$ in these coordinates. For a positive diagonal scaling $`D`$ the readout is

```math
 y=(C+L)^{-1}g,\qquad
 L=\frac{\mathrm{tr}(D^2 C)}{T} D^{-2}.
```

Omit constant units when discussing support, retaining the nominal $`T`$. The possible positive diagonal $`L`$ satisfy exactly $`\sum_i C_{ii}/L_{ii}=T`$ by substitution in both directions.

For any contrast $`d`$, $`d^\top y`$ is a weighted mean of the unregularized specializations $`d_S^\top C_{SS}^{-1}g_S`$ on independent subsets of units $`S`$. Include zero for the empty subset. The weights are proportional to $`\det(C_{SS})\prod_{i\notin S}L_{ii}`$. This is a version of the [determinantal averaging identity](https://arxiv.org/abs/2006.13701). Expand $`\det(C+L+tgd^\top)`$ by the chosen diagonal entries of $`L`$ and differentiate at zero. The determinant lemma gives the stated terms. Singular principal submatrices contribute zero even to the derivative because $`g_S`$ lies in their column span, so the perturbation creates no new column dimension.

Consequently agreement in sign of every specialization certifies the comparison under **all** positive rescalings. Conversely if two single-unit slopes $`d_i g_i/C_{ii}`$ have strictly opposite signs the comparison can be reversed. Concentrate the scaled variance on either unit, giving in the limit its slope times $`T/(1+T)`$. These are sufficient certificates in the two directions. The fixed trace budget prevents treating arbitrary mixtures as attainable. A single dominant unit for different test boards may have to be different.

A direct repair for changes of units is to divide each centered coordinate by its own old standard deviation before applying ridge. Discard coordinates with zero old variance. A stronger repair for arbitrary invertible changes needs a second notion of size if we want to depart from least squares. For example minimize old error plus $`\lambda E[(b^\top\delta h)^2]`$ for a stated collection of **other** contrasts. The minimizer transforms contragrediently whenever the combined covariance is positive definite. Fitted contrasts in the combined span are unique even when it is singular. With only old covariance as metric the answer is just scaled least squares.

This last restriction has a symmetry explanation. In whitened coordinates any nonzero direction computed equivariantly solely from $`C,g`$ must be fixed by every orthogonal map preserving $`g`$. It is therefore collinear with $`g`$. A positive association fixes the sign. A useful departure requires additional information, such as physical neuron axes, non-Gaussian structure, performance on actual interventions or a specified second collection of judgments. This complements [results on invariance of representation similarity](https://arxiv.org/abs/1905.00414). Our proposed contribution is the angle and joint-price test for a calibrated decision rule and its use in diagnosing the [game](axes.md). The linear algebra itself has well-established antecedents.
