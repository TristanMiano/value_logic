# A single linear translation of many people's judgments

**Theorem 241 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [All scalar decoders](unasked.md) · [Finite certificate](fleet_certificate.md)

A listener has access to the judgments on a given list of topics. The listener wants to use the same matrix to predict a vector of other facts, no matter how the service acquired its expertise. This is a stronger requirement than fitting a separate regression once each representation is known. A spectral calculation gives an exact minimax answer for squared scores, and a practical bound even for very large menus of possible records.

Use the setting of [T240](unasked.md), now with any finite number of columns of $`Y`$. Use row vectors, centered targets $`X,Y`$ and reported judgments $`H`$. Write $`\mathcal G_X(H)=E(2X H^\top-\|H\|^2)`$. For unconstrained real reports take this to be the gross saving. For decisions made with the option to check it upper bounds actual saving by T182. The translation $`H B`$ gives measured saving $`\mathcal G_Y(HB)`$.

## Completing a square changes the market

For any $`\lambda>0`$ and fixed matrix $`B`$ with $`M=I-\lambda BB^\top`$ positive definite, put

```math
                 W=(X-\lambda YB^\top)M^{-1/2}.
```

Then exactly

```math
 \mathcal G_X(H)-\lambda\mathcal G_Y(HB)
     = E\|W\|^2-E\|W-HM^{1/2}\|^2 .
```

Thus to upper bound **every** seller's net gain less the credit for the other facts, it suffices to upper bound the net value of a file for the ordinary prediction problem $`W`$. This works even when actual reports are deliberately miscalibrated to hide $`Y`$. The translated score must be read from the actual responses, with the same centering and units used to compute $`B`$.

## Unrestricted scores and records

Represent the two centered tables by matrices $`X,Y`$ with rows multiplied by square roots of the world probabilities. With no restriction or charge on recording, the least upper bound over choices of $`B`$ in the squared-score game equals

```math
 \mathrm{tr}(XX^\top-\lambda YY^\top)_+ ,
```

where the notation means sum of positive eigenvalues. One matrix $`B`$ in the closed contraction ball $`\lambda BB^\top\preceq I`$ attains it against all reports. Supremum over reports includes randomized ones.

**Proof.** Write $`A=XX^\top-\lambda YY^\top`$. For the lower bound take $`H=P_+ X`$ with $`P_+`$ the orthogonal projection on its positive eigenspace. This scores the squared norm of $`P_+ X`$, whereas $`HB`$ can score at most that of $`P_+ Y`$. For the upper bound first suppose $`[X,Y]`$ has full column rank. Take a matrix $`U`$ of orthonormal columns spanning the negative eigenspace. By inertia it has as many columns as $`Y`$. The matrix $`U^\top Y`$ is invertible by strict negativity. Solve

```math
                U^\top X=\lambda U^\top Y B^\top .
```

Strict negativity gives $`I-\lambda B^\top B\succ0`$. For this choice $`U^\top W=0`$. Also, by multiplication,

```math
 WW^\top=A+\lambda (Y-XB)(I-\lambda B^\top B)^{-1}(Y-XB)^\top .
```

The added positive semidefinite term has rank at most the number of columns of $`Y`$. On the negative eigenspace it cancels $`A`$ and has no off-diagonal block there. This uses all its rank, so $`WW^\top=A_+`$. The square identity proves the claim. Without the rank assumption append small independent orthogonal rows to the weighted matrices, use a convergent subsequence of contractions and pass the inequality to the limit for each fixed report augmented by zero rows. Independent coins can be included by replication or by averaging the inequality for each realization.

For finite fee decisions, an unrestricted extremizing report can leave the probability box. The result is still an upper bound and can be sharp. For example rescale a finite centered $`X`$ and its extremizer together in physical units about interior base probabilities, retaining the stated scoring units.

## Restricted and priced files

A method $`j`$ in a finite menu has probability-weighted conditional-mean matrices $`X_j,Y_j`$ on its cells and charge $`c_j`$. For method shares $`\theta`$, stack $`\sqrt{\theta_j}X_j`$ vertically to make $`X_\theta`$, and similarly form $`Y_\theta`$. The exact least constant for a **single** linear translation across services in the real-score game is

```math
 \max_\theta\left\{
  \mathrm{tr}(X_\theta X_\theta^\top
                   -\lambda Y_\theta Y_\theta^\top)_+
                       -\sum_j\theta_j c_j\right\}.
```

Here the listener must use the same map even if the seller varies the method. With the method name and permission to change coefficients, the maximum would be just over individual methods. The [two-sign example](unasked.md) shows why the mixture can be worse.

**Proof.** For fixed $`B`$, maximizing the charged expression over reports within method $`j`$ gives the convex function of $`B`$ equal to the squared norm of $`W_j`$ minus its charge, by completing the square. Convexity follows because each report gives a convex quadratic in $`B`$. Average these functions with weights $`\theta`$. Minimizing over strict contractions for fixed $`\theta`$ gives precisely the stacked spectral formula by the preceding proof. For deficient rank the same infimum over the open ball follows by interpolating any boundary solution with zero using convexity. One may interchange the minimum as an infimum and the maximum over the simplex by convex minimax, since the simplex is compact and the expression linear there and continuous convex on the open ball. Equivalently separate the convex upper image of the finite vector of functions from a strictly lower orthant to obtain the weights. Taking a limit in the inequalities for each fixed report again attains the bound on the closed ball. No other matrix improves it, by the positive-space reports for a worst mixture. Report randomness does not increase the bound.

**Why a nonlinear decoder can do better.** Suppose the only method reveals one of three equally likely cases, $`X=-1,0,1`$ and $`Y=1,-2,1`$. Perfect old performance leaves $`Y`$ exactly readable as $`3X^2-2`$. Every linear translation has nonpositive saving since $`E[XY]=0`$. Even for imperfect reports the [interval construction](unasked.md) with $`\lambda=1/9`$ allows zero cell slacks. It guarantees mean squared error on $`Y`$ at most nine times the old excess. Orthogonality need not mean freedom to forget.

## Relationship to established work

[Sadeghi, Wang and Boddeti](https://hal.cse.msu.edu/assets/pdfs/papers/2021-ecml-pkdd-adversarial-representation-learning-closed-form-solvers.pdf#page=8) analyze optimal target and adversary regressions for a given embedding and the eigenvalue criterion for its dimension. [Wang et al.](https://arxiv.org/abs/1710.00447) relate disclosure to what functions remain estimable under privacy constraints. The unrestricted projection value is a close relative of the former, and we do not claim a new spectral principle. The useful step is making a translator available **before** seeing the representation, acting on the seller's imperfect deployed outputs under an explicit choice of priced channels. In the [worked application](fleet.md) ignoring the actual prefix charge greatly weakens the answer.
