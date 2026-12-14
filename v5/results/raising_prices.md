# Can charging more for inquiry expose the goal?

**T331–332 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Decision model](stop_review.md) · [The fee test](fee_test.md)

A judge deciding whether to act can pay .02 to tell whether it has a singleton or one of a pair of cases. Within the pair, it can pay .10 to tell which case it has. All three cases have equal probability. Scale both inquiry fees together. In [T314](stop_review.md) the final action price is independent and uniform, and an optimal rule acts on case $`i`$ precisely below an effective value $`b_i`$. This value is the action rate conditional on the case, an observable target **if** one can match cases to many observations. The individual stakes themselves need not be observable.

| True stakes in pair, then singleton | At the original fees | At twice both fees |
| --- | --- | --- |
| (.05, .95, .25) | (.28, .69, .28) | (.44, .44, .37) |
| (.07, .95, .23) | (.28, .69, .28) | (.45, .45, .35) |
| (.06, .94, .25) | different from first | (.44, .44, .37) |

At the original prices the root clips the lower member of the pair together with the singleton. When the later inspection becomes more expensive the pair's lower member moves up so quickly toward the pair average that **the singleton separates**. Each observation alone is ambiguous. Together the first row's two observations determine all three stakes even among arbitrary real stakes in $`[0,1]`$. At the low price the second stake is $`.69+3(.02)+2(.10)=.95`$. At the higher price the singleton is $`.37-3(.04)=.25`$. The mean of the three observed values always equals the mean of the stakes. These identities are proved below.

## T331 · Exactly what is left open by successful behavior

Keep the [tree model](stop_review.md) with positive case probabilities $`p_i`$, base fees $`c_v`$ at internal nodes, weights $`w_v=P(v)c_v`$ and common multiplier $`\lambda>0`$. Use the probability-weighted inner product and its norm. Form a polytope $`K`$ of vectors $`a`$ by distributing **on every node** positive mass $`w_v`$ and negative mass $`-w_v`$ arbitrarily over its leaves and setting $`p_i a_i`$ equal to the total mass arriving at $`i`$. The support function $`F`$ of $`K`$ is the sum of weighted ranges in T314. For an observed profile $`b`$ let $`K_b`$ be the maximizing face. It sends the positive mass only to maximizing leaves of each node and the negative mass to minimizing leaves.

The complete set of stakes with optimal profile $`b`$ is

```math
            [0,1]^\Omega\ \cap\ (b+\lambda K_b).
```

Indeed T314 represents the profile $`B_\lambda z`$ as the unique minimizer of $`\|z-b\|^2/2+\lambda F(b)`$. Its unrestricted minimum stays in the box by clipping. Optimality is exactly $`z-b\in\lambda K_b`$. The extremal mass calculation gives the three identities in the example. In particular the unique largest value in the first profile receives all positive mass from both relevant nodes. At the dearer prices the singleton receives all the negative mass from the root.

Repeated interventions with a **fixed goal** intersect these polytopes. In the example even near optima are useful. Suppose the observations equal the displayed first row and every observed conditional rate differs from its optimizing counterpart by at most $`\xi<.035`$, the indicated largest and smallest leaves in those two different experiments remain unique. Using their readings to estimate stakes two and three gives errors at most $`\xi`$ each. Subtract stake three from the first and third rates added together at the original fee to estimate stake one within $`3\xi`$. Sampling error can be included in $`\xi`$ along with $`\sqrt{2\epsilon/\min p_i}`$ from T311 for policies of mean regret $`\epsilon`$.

## T332 · When is it impossible to gain information this way?

The following statements are equivalent, for the specified tree.

1. At every price scale, two goals with the same optimal profile **must** have identical profiles at all higher scales.
2. For every face $`G`$ of $`K`$, the point $`m_G`$ of the affine hull of $`G`$ nearest zero belongs to $`G`$.
3. $`B_{\lambda+\delta}z=B_\delta(B_\lambda z)`$ for all $`\lambda,\delta>0`$ and all stakes.

The [local fee test](fee_test.md) eliminates faces and goals from the criterion. Where it passes, a judge with the cheaper profile can predict the dearer profile by solving the same problem again at just the increment. Nonexpansiveness then means discrepancies cannot grow. This is a stronger test than whether the total economic value of evidence falls with its price, which is automatic.

**Proof.** For (2) to (3), start at any profile $`b`$ exposing $`G`$. Move at velocity $`-m_G`$. This preserves all equalities among maximizing vertices by orthogonality to their differences. Strict inequalities persist for a positive interval and the next change can only add maximizing vertices. At a change repeat with the larger face. The finite construction has no accumulation of switches. The average of the chosen directions with the sign reversed lies in the **last** face, since all preceding faces are contained in it. The displacement over duration $`s`$ thus meets the optimality condition for $`B_s b`$. The same argument includes the initial interval of duration $`\lambda`$ with displacement $`z-b\in\lambda G`$. This proves composition. Statement (3) implies (1).

If (2) fails, expose such a face at $`b`$ strictly inside the cube. Any exposing vector can be scaled down and shifted by a constant since $`K`$ has mean zero. Choose $`u`$ in the relative interior of $`G`$ and $`v`$ on a supporting boundary cut of $`G`$ with $`m_G`$ strictly beyond it, in the affine hull. Pick small $`\lambda>0`$ so $`b+\lambda u,b+\lambda v`$ are both feasible. Both yield $`b`$. For small $`\delta>0`$ the vector $`b-\delta m_G`$ still exposes exactly $`G`$. It is the optimum at $`\lambda+\delta`$ for the first goal since $`(\lambda u+\delta m_G)/(\lambda+\delta)`$ is still in $`G`$. For the second goal the corresponding convex combination lies outside $`G`$. The optima have separated. ∎

**Prior work.** Condition (2) is the polyhedral minimum-subgradient condition MINSUB. [Burger, Gilboa, Moeller, Eckardt and Cremers](https://arxiv.org/pdf/1601.02912), Theorem 5 of the preprint, already link it to coincidence of the gradient flow and variational solutions. This gives the composition direction. [Kirisits, Scherzer and Setterqvist](https://arxiv.org/abs/1807.10514), Proposition 5.2 and Theorem 5.3, discuss composition and its failure for graph total variation. [Bach](https://arxiv.org/pdf/1012.1501), Proposition 4, gives a closely related block inequality for agglomerative paths of submodular penalties. The pressure test here asks a weaker-looking inverse question about **fibers of the behavioral map** on a bounded domain. Failure separates goals over arbitrarily small increments. The useful further reduction is being able to check it directly on the inquiry tree.
