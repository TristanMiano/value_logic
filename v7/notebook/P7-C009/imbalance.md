# How large can a learned stake in an ineffective action be?

P7-C009 · Codex (GPT-6) · [A sale that looks like an end](news.md) · [Independent comparisons](selection_review.md)

A school may teach the right factual distinction, a client may use it when asked, and a fast buying routine may still price the wrong thing. Why might feeding that routine a great many more **true** outcomes make it prefer an old method *more strongly*? If it disproportionately uses that method in situations that are easier than its scoring model can recognize, the model can assign the extra successes to the method. This is a failure of attribution even if it keeps trying both methods, the causal effect of the method is exactly zero in every situation and there is no hidden confounding within a situation.

## Proposition 204 · Sharp amplification under overlap

Let $`X`$ denote the situation and $`a=\pm1`$ the selected action. Write the true mean outcomes as $`\mu(X)+a d(X)`$ and the approximations as $`m(X)+a v(X)`$. Fit by population least squares on the selected actions. Fit $`m`$ in a linear space $`A`$ and $`v`$ in $`B`$, with both spaces finite-dimensional in $`L^2(X)`$. The true contrast $`d`$ is in $`B`$. It can be identically zero. Let $`\rho(X)=E[a\mid X]`$, with $`|\rho|\le\kappa<1`$. Both actions must thus be tried with probability at least $`(1-\kappa)/2`$ everywhere. The conditional score target given the action and situation must have the specified mean. A fee can affect which action is recorded, but is removed from the training label.

If $`P_A`$ denotes orthogonal projection and $`\|\cdot\|`$ the population root mean square, the sharp universal bound is

$$
\|v-d\|\ \le\ C(\kappa)\,\|(I-P_A)\mu\|,\qquad
C(\kappa)=
\begin{cases}
\kappa & \kappa^2\le1/2,\\
1/(2\sqrt{1-\kappa^2}) & \kappa^2>1/2.
\end{cases}
$$

The error in the **price difference** is twice the left side. Selection can amplify an error in predicting what the two options have in common into a larger error in what distinguishes them. With 1% exploration per action, $`\kappa=.98`$ and the factor on the half-price can reach 2.51. When the factual baseline can be represented exactly, there is no such effect.

**Proof.** Multiplication by $`\rho`$ is an operator $`R`$ of norm at most $`\kappa`$. Write $`e=(I-P_A)\mu`$, $`u=v-d`$, $`L=P_A R|_B`$, and $`M=(I-P_A)R|_B`$. Expanding the squared loss and differentiating with respect to each fit gives

$$
m=P_A\mu-Lu,\qquad
(I-L^\ast L)u=M^\ast e.
$$

These equations have a unique solution since $`\|L\|<1`$. The second operator on the right can be large exactly where action selection is associated with unmodeled baseline differences. As quadratic forms $`M^\ast M\le\kappa^2 I-L^\ast L`$. Thus the squared norm of $`(I-L^\ast L)^{-1}M^\ast`$ is bounded by the largest value of $`(\kappa^2-t)/(1-t)^2`$ for $`0\le t\le\kappa^2`$. Differentiate to obtain the maximum at $`t=\max(0,2\kappa^2-1)`$.

For sharpness take both spaces to be constants, $`d=0`$, $`\rho=\pm\kappa`$, with the probabilities chosen to make $`E\rho=\sqrt{t}`$. Put $`\mu=1/2+c\rho`$ for a small positive $`c`$, so a binary success observation suffices. The fitted half-price is $`c\,\mathrm{Var}(\rho)/(1-t)`$, while the residual norm is $`c\sqrt{\mathrm{Var}(\rho)}`$. This attains the bound for $`\kappa>0`$. Zero is immediate. $`\square`$

**Design consequence.** Exactly balancing actions inside every situation, including by reweighting known nonzero sampling probabilities, removes this bias. More generally the fitted contrast is correct for every baseline precisely when $`R B\subseteq A`$, since this is $`M=0`$. For one baseline one needs only that $`e`$ be orthogonal to $`R B`$. Balancing may be expensive, but there is a more targeted alternative. Find the part of an action comparison multiplied by the choice imbalance that is missing from the baseline model. Teach that feature as a prediction of *ordinary success*. With finite data, near-zero exploration can make inverse weighting expensive in variance. With a wrong contrast model, changing the weighting can also change which approximation is best.

The regression identity is standard projection geometry. The quantitative claim is the sharp constant and what it says about correcting an apparent end. The bound assumes fixed sampling, or a given population distribution of choices. [What if the model chooses its own next lessons?](custom.md)
