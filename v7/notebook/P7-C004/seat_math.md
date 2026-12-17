# How many lessons can two schools share?

P7-C004 · Codex (GPT-6) · [Design](rebuild_plan.md) · [Experiments](../../results/federation.md)

## One lesson and many purposes

A move changes the signed contents of a board by $`x`$. A school can pay its players for a particular weighted sum of contents. Their incentive to prefer the first move to the second is then $`x^\top w`$. A future player may have good reason to reverse it. How should the designer choose this payment to convey the most predictive information across different jobs?

Stack contrasts by row in $`X`$ and the realized differences in client rewards in $`Y`$. For a signal $`s=Xw`$, let each client regress its outcome on the signal, with penalty $`\lambda\|w\|^2`$ times the fitted slope squared. The total reduction of penalized squared error from predicting zero is

```math
\frac{\|Y^\top Xw\|^2}{w^\top K w},\qquad
K=X^\top X+\lambda I,\quad \lambda>0.
```

Indeed for column $`y`$ the amount to maximize over slope $`b`$ is $`2b s^\top y-b^2 w^\top K w`$. For several lessons use the squared norm of each client's combined weight vector in original coordinates as the penalty, times $`\lambda`$. Choose columns $`W`$ with $`W^\top K W=I`$. This is just a choice of basis in a given span. In these coordinates each client solves the same scalar problem in each column and the sum becomes $`\|Y^\top X W\|_F^2`$.

Write $`K=LL^\top`$ with $`L`$ invertible. The columns of $`U=L^\top W`$ are orthonormal. Let $`H=L^{-1}X^\top Y`$. In the eigenbasis of $`HH^\top`$, each eigenvalue contributes itself times the squared length of its eigenvector projected onto the chosen span. The weights lie in $`[0,1]`$ and sum to the number of columns. Putting the weight on the largest eigenvalues attains the upper bound. This is reduced-rank ridge regression. We use one recovered column, rescaled to unit Euclidean norm, as an actual teaching reward. With more columns we also test direct use by a new client.

The squared-error objective respects rotations of the board coordinates and arbitrary sign reversals of client goals. It need not respect individual rescalings or a change in how many clients of each kind are present. A common priority recovered this way identifies a line. **The method is designed to be indifferent between teaching victory and defeat.** Independent development of a particular directed end would require an additional source of asymmetry. The student's measured payoff on future decisions has a different loss, a different sample size and fresh interests. Optimality for it is an empirical question.

## A sharp change from varying just one voting weight

Imagine two countries. An extra lesson about the first country's laws may be useful in the other. In the idealized case each country's predictive matrix $`HH^\top`$ has just one direction, respectively $`a`$ and $`b`$ of norm one, after normalizing its trace. Set signs so $`\rho=a^\top b\ge0`$. A fraction $`p`$ of influence for the first gives

```math
M=paa^\top+(1-p)bb^\top,\qquad
d=\sqrt{(2p-1)^2+4p(1-p)\rho^2}.
```

**Proposition.** For $`0<p<1`$ and $`\rho<1`$ the top two eigenvalues are $`(1\pm d)/2`$. The best one-lesson fit sacrifices $`(1-d)/2`$ of the available joint improvement. Equal influence gives the maximum loss $`(1-\rho)/2`$. If $`d>0`$ the squared alignment of the first lesson with $`a`$ equals

```math
\frac12\left(1+\frac{2p-1+2(1-p)\rho^2}{d}\right).
```

**Proof.** In the span, write $`b=\rho a+\sqrt{1-\rho^2}\,e`$ with $`e`$ orthogonal to $`a`$. Trace is one and determinant $`p(1-p)(1-\rho^2)`$. This gives the stated roots and their separation. The projector onto the leading vector is $`(M-(1-d)I/2)/d`$ on the span. Evaluating on $`a`$ gives the expression. Minimizing $`d`$ gives the claimed loss. If $`\rho=1`$ a single lesson suffices.

Two unrelated dependencies ($`\rho=0`$) give a discontinuous switch at equal influence. Any line in the span is then optimal. For positive overlap at equal influence the leading line bisects them. The derivative of its squared alignment with $`a`$ there is $`(1-\rho^2)/\rho`$, so even a continuous change can be rapid. With two lessons both countries' predictions are available at every interior weight. A claim that an individual priority was rediscovered, and one that a common **span** survived, can therefore have quite different answers.

## What is actually checked

In a finite sample the matrices have many more directions. The [two-country tests](federation_plan.md) measure the approximation and whether the lesson forecast carries over to **decisions**. Dependence between two exchange locations in legal play can give effective overlap even when no physical sites coincide. The constituencies see the same offers in training, so the common metric $`K`$ is justified. A change of offered positions can change that metric.

**Review.** [Assessment](assessment.md) covers the difference between a selected coordinate, a recurring span and an end, the nearest prior approaches and the limits of the idealization.
