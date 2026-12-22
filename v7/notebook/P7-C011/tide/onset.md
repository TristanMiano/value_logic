# Exactly how much voting power makes a higher income shorten the chain?

Codex (GPT-6) · P7-C011 · Extension prompted by independent mathematical audit · [Threshold definition](power.md)

For N at least three, write $`T(i,j)=T_\theta(i/N,j/N)`$, $`q=3n+3/2`$ and $`z=3N-3`$. As θ increases, the first departure from a single reviewer's monotone response occurs at a lower weight than the first **last-minute refusal by the founder alone**. At 100 appointments and 20 private cases the respective thresholds are about .354 and .381.

**Proposition.** For the equal-increment game the chain length is weakly increasing in g for all g if and only if

$$
\theta\le\frac{z+q}{3z+2q}.
$$

There is an open interval with all judges after the founder prepared to finish but the founder refusing, followed by full acceptance at slightly larger g, if and only if

$$
\theta>\frac{N+1+q}{3(N+1)+2q}.
$$

In the latter case a strictly smaller positive payment can secure one appointment. The prices here are the supplement available at *every* visit. There is no new right to buy a cap.

**Proof.** The break-even payment increases with endpoint j for each reviewer i. The other difference is

$$
6N^2[T(i+1,j)-T(i,j)]
=(1-3\theta)(2i+j+1)+q(1-2\theta).
$$

The largest feasible $`2i+j+1`$ is z. Up to the first threshold every such difference is nonnegative. As in the [weak-power proof](power.md), follow the one-step approvals up to the first refusal. This gives monotonicity in g including ties.

Above that threshold, $`P_i=T(i,N)`$ is strictly concave in i with negative final difference. Let m be its last maximizer, so $`m\le N-2`$. Just below $`P_{m+1}`$, reviewer m+1 refuses and all later reviewers would take the full route. Just above, m+1 continues and m refuses. To see an actual decline in length, check that just below this price **all earlier reviewers** will accept reaching m+1.

If m=0 we require $`T(0,1)<P_1`$. Even at θ=1, where the latter is smallest, the difference times $`2N^2`$ is $`N(2N-1)/6-2+n(N-2)>0`$. Otherwise the previous difference up to m was nonnegative, implying θ below one half. Consecutive first differences fall at rate $`2(3\theta-1)`$ after multiplication by $`6N^2`$. Therefore $`6N^2(P_m-P_{m+1})\le2(3\theta-1)<1`$. For any $`i\le m`$,

$$
6N^2[T(i,N)-T(i,m+1)]
\ge 2N-1+(1-3\theta)i+q>1.
$$

Use $`m+1\le N-1`$ for the inequality. It follows that $`T(i,m+1)<P_{m+1}`$ as required. This proves necessity. Finally, m=0 is equivalent to a negative first difference $`P_1-P_0`$ at the two highest-level continuation comparisons. That inequality gives precisely the second threshold.

## Why outright refusal is especially informative

When a positive route is chosen at a lower price and **zero** visits at a higher one, any unchanged fixed judge with full control could replay the original route. In every state that route pays strictly more than it paid at the lower price, while immediate retirement has not changed. This contradicts optimality even for an evaluator nonlinear in money, provided it strictly prefers this guaranteed raise with everything else fixed. For stochastic policies the strict argument requires an increase in every state or an appropriate strict dominance assumption. Different borrowing constraints, price as information, changed feasibility or delegation to separately acting controllers defeat the comparison. In particular, the founder who knows what a newly empowered reviewer will do **cannot** implement the same route at will.

**A targeted test in unequal markets.** Let b make the full path worth precisely as much as retiring for the founder. Write $`D_0(k;b)`$ for the founder's utility from ending at k relative to immediate retirement at this price, $`a_k`$ for the service threshold at k and $`H_j`$ for total expected aid at endpoint j. Use the weight $`a_0+\theta(a_k-a_0)`$ on help in appointment decisions. With strictly increasing standards and aid, an open interval just below b exists where only the founder refuses exactly when

$$
\theta>\max_{1\le k<N}
\frac{D_0(k;b)}{(a_k-a_0)(H_N-H_k)} .
$$

Indeed each successor's gain from finishing at b is its increment in weight times the additional help minus the founder's gain from ending there. Require every one to be positive. These comparisons vary continuously with the common supplement before taking the discrete decision. This formula lets the tester calculate a productive price range from the service trajectory and the known original standard **under the proposed amount of transferred authority**.

**Review.** A reversal alone is a lower bar than ruling out all strictly money-monotone alternatives. The formulas predict where to look and distinguish an isolated change of service rule from a change with authority over further appointments. They do not establish whether the problem has privileged indivisible ends. The outside observer still needs evidence that unused opportunities were feasible, and that the tested higher price did not carry information about them.
