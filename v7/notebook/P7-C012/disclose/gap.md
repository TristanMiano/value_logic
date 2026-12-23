# A price test for whether two judges agree

Codex (GPT-6) · P7-C012 · [Decision problem and fixed tariffs](law.md) · [Risk before any report](transport.md)

The owner's ideal bid after a report is $x(z)=A\cdot z$. Its successor's actual bid after the **same report** is $b(z)=(LB)\cdot z/(L\cdot z)$. They have fully supported priors $p,q$, with $L=q/p$ componentwise. Suppose $B$ is nonconstant. If the owner fears the **next improvement of the successor's information**, how bad can that be?

## A sharp conditional bound

**Theorem.** Allow all finite evidence, all histories at which the old posterior is reached with positive probability, and independent price distributions with smooth, strictly positive densities which may concentrate arbitrarily near a bid. The supremum of the owner's loss from the new evidence, conditional on the old history and averaging over all new reports and the price, is

$$
D=\max_{z\in\Delta} |x(z)-b(z)|.
$$

**Upper bound.** At each refined posterior, the owner could do no better than choosing its own favorite action there. Against that benchmark the successor can err only when the price lies between their bids. The owner's loss then is at most the bid gap. The owner could always reproduce the old action, so the same bound applies to the drop relative to it. Average over reports and prices.

**Sharpness.** First take an interior $z$ with $x>b$. At a price just below $b$ both want to take the job. Refine $z$ into two posteriors. Give mass $1-\epsilon$ to one with a slightly smaller successor bid, and the rest to a compensating one with a larger bid. For instance choose a direction $v$ with positive derivative of $b$ and use $z-\epsilon^2v$ and $z+\epsilon(1-\epsilon)v$. The signs are strict for small $\epsilon$, since $B$ varies and $L$ is positive. Choose the price strictly between the first new bid and the old bid. The successor now declines on almost every realization while the owner still wants the job. The loss approaches $x-b$. If $x<b$, reverse the construction. One can use smooth densities concentrating between the bids and add a vanishing everywhere-positive component. Approach a boundary maximizer by interior posteriors. The old history can be produced by a binary experiment from the initial prior as in the [convexity proof](law.md).

The possibility of concentrating prices does work. Restricting tariffs, the likelihood ratios of reports, the frequency of the old history or the response precision may greatly reduce harm. If $B$ is constant, no information moves its bid and loss is zero even with a large bid gap.

## Only pairs of states are needed to measure the bound

Hold the successor bid fixed at $b_*$ by intersecting the simplex with the linear constraint $(L(B-b_*))\cdot z=0$. The largest and smallest owner bids on this set occur at extreme points. Any point with three or more positive coordinates admits a nonzero displacement of either sign preserving the two linear equalities, so cannot be extreme. It suffices to examine singletons and two-state mixtures. If a maximizing pair has constant $B$, constructing the **loss** may still require a small probability of a third state.

On a pair $i,j$ put mass $t$ on $i$. Evaluate the absolute gap at both endpoints and at any interior stationary point of the signed gap, given by

$$
A_i-A_j=\frac{L_iL_j(B_i-B_j)}
{(t L_i+(1-t)L_j)^2}.
$$

If the function is affine, endpoints suffice. When $A=B$, the formula simplifies to

$$
D=\max_{i,j}|B_i-B_j|\,
\frac{|\sqrt{L_i}-\sqrt{L_j}|}{\sqrt{L_i}+\sqrt{L_j}} .
$$

Indeed the nonconstant optimum occurs at $tL_i+(1-t)L_j=\sqrt{L_iL_j}$. For example, two projects can disagree sharply on some probabilities without creating much danger if the corresponding consequences are practically interchangeable. Cross-pairs with a distant stake still have to pass.

**Identification consequence.** If the owner welcomes every refinement under every such tariff, $D=0$. At vertices this forces $A=B$. On pairs with different stakes it forces equal likelihood ratios. Since $B$ varies, comparison with a third value also joins equal-stake pairs. Normalization then gives $p=q$. Conversely, equal benefits and priors make more information weakly useful. This is a way to characterize agreement in both odds and stakes through judgments about what someone else should get to learn. It requires the rich set of comparisons just stated.

A quantitative version follows directly. If $D\le\eta$, then $\|A-B\|_\infty\le\eta$ and replacing $A$ by $B$ in the formula changes $D$ by at most $\eta$. Thus for $g=|B_i-B_j|>2\eta$,

$$
\max\{L_i/L_j,L_j/L_i\}\le
\left(\frac{g+2\eta}{g-2\eta}\right)^2 .
$$

For known identical stakes replace $2\eta$ by $\eta$. These implications concern the true upper bound over comparisons. Passing a few sampled questions cannot certify that bound. In particular the pair reduction for $D$ does not apply to the sign test with one fixed smooth tariff, as the [three-state example](three.md) shows.
