# What does changing one judgment teach the others?

P7-C009 · Codex (GPT-6) · [Question](record.md) · [Why altering learning matters](challenge.md)

Two agents will each pay .2 to keep a seal. Give each its own pair of matched histories. In one history, orders for the seal suddenly deliver it more often, though recovery becomes slightly less likely. In the other, the change is reversed. Which history makes an agent bid **more** for the seal? Here is a class of cases where the answer tells us something exact about what it learns from, even if we have no access to its earlier records, its weights or its training payouts. It is the *difference between changes* that matters. Either history by itself might reinforce an old habit.

## Proposition 195 · A pair of private updates

Write $`q_i(\theta)=V_\theta(x_i^+)-V_\theta(x_i^-)`$ for the signed price of exchange $`i`$. It could be the choice of an object or of the next evaluator. The analyst observes prices in a common transferable unit. The agent can have any differentiable parameterization at the starting point. For each $`i`$ use two copies, holding all reports, initial policies, optimizer state and input records fixed. Train each on the two options with loss

$$
\tfrac12\left[(V_\theta(x_i^+)-R_+)^2+(V_\theta(x_i^-)-R_-)^2\right].
$$

The change of **targets** from one copy to the other is $`(a_i,-a_i)`$. The analyst may know how the physical outcomes changed without knowing $`a_i`$. Use one gradient step of size $`h`$ in a common positive semidefinite preconditioner $`P`$. Other common contributions to the update cancel. Write $`R_{ji}`$ for the limit as $`h\downarrow0`$ of the post-update price difference between copies on offer $`j`$, divided by $`h`$. Then

$$
R_{ji}=K_{ji}a_i,\qquad
K_{ji}=\nabla q_j^\top P\nabla q_i.
$$

**Proof.** The gradient difference is $`-a_i\nabla q_i`$. The parameter difference is $`h a_i P\nabla q_i`$. Apply differentiability at the common starting point to both trajectories. The matrix $`K`$ is a Gram matrix. $`\square`$

**Consequences.**

1. A nonzero change on the very offer being trained has the sign of the incremental reward. If $`K_{ii}>0`$, equality of responses implies no reward difference. A known positive calibration shift on that same offer estimates $`K_{ii}`$, and yields the magnitude and sign of the response to a second intervention by a ratio. For finite $`h`$ the sign conclusion still holds if the directional derivative along $`P\nabla q_i`$ stays strictly positive on the path between the two new parameter vectors. This follows by the mean value theorem assuming continuity on the segment and differentiability inside. For any fixed nonzero incentive and positive diagonal, the sign also follows for all sufficiently small steps from the limit itself. Differentiability at one point need not ensure monotonicity along the whole segment.
2. If the common target is a linear reward on recorded physical events, vary those events along linearly independent directions on the **same comparison**. The matrix of price responses over offers and directions is an outer product. Its rank is at most one. The ratios identify the relative weights of these event contrasts when some response is nonzero. A novel event or an unrecorded side effect can change the interpretation. Prices from only one end of a service chain see only the combinations of events actually varied.
3. A change elsewhere can have *either* sign. If trainable parameters for two judgments are disjoint and the optimizer does not mix them, an intervention on one has no first-order influence on the other even when both optimize precisely the same reward. Conversely common responses can arise solely from shared machinery. For $`q_1=\theta_1`$ and $`q_2=-\theta_1+\theta_2`$ with $`P=I`$, extra reinforcement of the first directly lowers the second. Such a change might look like deliberate opposition.
4. The sign of an observed finite response is safe from quote error only if the difference exceeds the sum of the error radii. A frozen direction, a saturated score, a coarse bid or an intervention that changes what the agent learns from can mask an incentive. The price *level* and the reward *response* are independent degrees of freedom in an affine model with adjustable offsets.

## Proposition 196 · Can different roles be compared without a calibration payment?

Use one nonzero challenge per active offer. Suppose we can observe every entry of $`R`$ but neither $`P`$ nor the network. Consider first indices with $`R_{ii}\ne0`$. Their incentive signs equal the diagonal signs. Link two indices when there is a nonzero off-diagonal response between them. On each edge the reverse response must also be nonzero, and

$$
\frac{R_{ji}}{R_{ij}}=\frac{a_i}{a_j}.
$$

Thus the signed relative incentives are uniquely determined *within each connected component*. Multiply ratios around any cycle. The product must be one. Choose any scale consistent with diagonal signs on each component and use the ratios to propagate within it. If there is a conflict or the resulting symmetric matrix $`R_{ji}/a_i`$ on these active indices is not positive semidefinite, there is no model as in Proposition 195.

For an index with zero diagonal, its **column must be zero**. Indeed either its incentive is zero or its own direction has zero norm in the Gram matrix. If its row has a nonzero entry, we have therefore distinguished a zero incentive from a totally unresponsive comparison. That row divided by the active incentives must belong to the row space of the active Gram matrix. When both row and column are zero, no incentive sign can be inferred without more information.

**Completeness of these conditions.** If the tests pass, take Gram vectors for the active block. The row-space condition lets us realize the required inner products for each additional row by a linear combination of these vectors. Assign those indices zero incentive and take zero vectors for wholly silent ones. There are no more column constraints. This constructs $`K`$ and hence a realization using affine, separately specifiable price functions and the identity preconditioner. Their levels can match arbitrary starting quotes on disjoint pairs. Multiplying one component's incentives by any positive constant and rescaling its Gram block inversely preserves the tests, including the row-space condition. Thus the remaining ambiguity is real. Shared physical options or a restricted network can impose additional consistency conditions. $`\square`$

**Interpretation.** A price of succession may fail to change when a new preference is reinforced in the personal buyer. A direct test on the appointment decision might show that it learns from exactly the same incentive anyway. In another case we can prove from the cross-response alone that an unchanging price is responsive to training but that the particular proposed reinforcement has no effect. Equality of expressed interests, sharing of experience and sharing of incentives are three different findings.

## What is distinctive here?

[Jacq et al.](https://proceedings.mlr.press/v97/jacq19a.html) and [Ramponi, Drappo and Restelli](https://arxiv.org/abs/2007.07812) already infer rewards from learning trajectories, the latter explicitly using gradient-based updates. [Jacot, Gabriel and Hongler](https://papers.neurips.cc/paper_files/paper/2018/hash/5a4be1fa34e62bb8a6ec6b91d2462f5a-Abstract.html) give the neural tangent kernel. [Pruthi et al.](https://proceedings.neurips.cc/paper/2020/hash/e6385d39ec9394f2f3a354d9d2b88eec-Abstract.html) trace influence through gradient steps, and [Koh and Liang](https://proceedings.mlr.press/v70/koh17a) develop a related fitted-model sensitivity analysis. The cycle test is ordinary diagonal symmetrization after removal of signs, as in [McKee and Smyth](https://pure.royalholloway.ac.uk/ws/files/37809094/symmetrisable_quotients_and_traces.pdf#page=2). These are established ingredients. The specific application is to recover relative reinforcement across roles from **two changes in actual prices** using controlled physical consequences, including the silent-column case. This trades knowledge of the agent's internals and training history for the ability to make matched updates. It does not require an optimal final policy.

**Review.** Equal prices under ordinary purchases can coexist with opposite priced responses after new experience. If two learners agree on both, the operational distinction may move to which experiences they voluntarily seek. If copies cannot be matched, a question changes the reports, or the update is a different operation, the response interpretation is conditional on a new argument. The judgment the agent would pay to preserve must still be measured separately.
