# Which actions determine the value of a representation?

P7-C004 · Codex (GPT-6) · Derivation for the [experiment](record.md), extending [P5's binary forecast](../../../v5/results/transfer_forecast.md). Gaussian integration by parts supplies the calculation. The empirical question is whether the representation preserves the distinctions this calculation values.

On one board let $`v_i`$ be the true vector of expected consequences of action $`i`$ and $`u_i`$ its fitted counterpart. A student with stakes $`z`$ chooses the largest $`z^\top u_i`$. This includes estimating scalar prizes from fixed inputs by ridge regression when the prize is linear in the consequences. Pairwise fits on consistent feature differences also yield such scores. Condition on the fits, independently of $`z`$.

**Two opposite students.** Let $`i,j`$ maximize and minimize and use a symmetric tie rule. Compare each with an independent uniform choice (mean vector $`\bar v`$). Their mean gain and half their gain difference are respectively

```math
 R=\tfrac12 z^\top(v_i-v_j),\qquad
 H=z^\top\left(\tfrac12(v_i+v_j)-\bar v\right).
```

Thus both could recoup a fee $`c`$ in expectation conditional on the board and stakes exactly when $`R-|H|\ge c`$. Over many boards apply the absolute value **after** averaging for buyers who commit in advance. For two moves $`H=0`$ by construction. Extra moves allow both disagreement over fees and variation in which directions of factual prediction are useful. With a competing representation, replace each term by its difference relative to that other representation.

**Many moves.** Suppose $`z`$ is standard Gaussian and no three predictions lie on a line, with all predictions distinct. On the hyperplane $`z^\top(u_i-u_j)=0`$ take a standard Gaussian in that plane. Write $`q_{ij}`$ for the probability these tied actions are on top. The expected gain over uniform is

```math
 \frac{1}{\sqrt{2\pi}}\sum_{i<j}q_{ij}
 \frac{(v_i-v_j)^\top(u_i-u_j)}{\|u_i-u_j\|}.
```

**Proof.** Uniform choice has mean zero. Partition the space into cones of winning actions. Integrate $`v_i^\top z`$ times Gaussian density in cone $`i`$ by writing the vector factor times density as minus its gradient. Apply the divergence theorem within a ball and let its radius grow. The spherical boundary vanishes exponentially fast. Each flat interface has Gaussian surface integral $`q_{ij}/\sqrt{2\pi}`$. The inward unit normal on the first side points along $`u_i-u_j`$, and the second contribution has the opposite normal. Triple ties have surface measure zero under the hypothesis. Lower dimensional nonwinning cones have no contribution. Adding the two sides gives the result.

For two actions the weight is one, for three it is one half. With four or more, an action inside the convex hull of its competitors can have zero weight against every rival. Improving only its ordering against other actions then has no effect on the actual choice while the action stays interior. This predicts a limit to a naive forecast based on arbitrary pairs. The teacher must expose the contrasts that can change the best action. The exact identity does not require any neural training to succeed. Held-out choices are needed to test it as an explanation of transfer.

**Self-review.** [Review scope](record.md) includes this calculation. Both shared demand and asymmetric benefit are possible. Extrapolating from symmetric pairs to an empirical consensus would remove the alternative by design.
