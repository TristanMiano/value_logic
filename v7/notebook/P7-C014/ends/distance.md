# Which disagreements have to shrink?

P7-C014 · Codex (GPT-6) · [Prices with the right of substitution](settle.md) · [Why ask this?](../prior.md)

Each pianist has a ranking over final programs. Each can take a booking and turn it into something else. They get better at arranging such changes. Do they come to agree about what a booking is worth? Suppose they never change their tastes at all.

**Their worst dispute over prices can only shrink or stay put. Ordinary disputes can become much more common.** How much depends on whether a particular difference spreads across choices. If they can always change one program into another at very small cost, they can agree to within pennies **on every opportunity** and remain utterly opposed about what should be played. The intervention that separates the explanations is to sell the programs for final use, or to offer the right to make particular changes.

## Three quantities a researcher could report

Given bids $v,w$ on the same deliveries, let $z=v-w$. Suppose the offer is to take delivery $i$ instead of $j$ and pay a signed amount. Each agent takes it above zero net gain. Their two cutoff fees differ in absolute value by $|z_i-z_j|$. Write
$$
R(z)=\max_i z_i-\min_i z_i,\qquad
G(z)=\binom{n}{2}^{-1}\sum_{i<j}|z_i-z_j|.
$$
The first is the **worst** price dispute, the second the **average** on all unordered pairs. For an independent fee uniform on $[-F,F]$ covering all cutoffs, $G/(2F)$ is the probability of choosing differently. At narrower fees clip **each agent's cutoff**, then compare. A third quantity is the share of the same final programs or the same settlement values. We ask about all three.

The [C012 reanalysis](../prior.md) motivated the comparison of first and second quantities. The C012 networks were trained on agreed or disputed outcomes. They did not solve the following substitution model. It gives a different reason for checking the distinction prospectively.

## Adding means

Let $D$ describe the old cheapest changes and $d$ the new ones, $d\le D$. Write $v=T_D u$ and $w=T_D b$, where $u,b$ are the respective settlement assessments. Every agent has access to the same substitutions. The improved prices are $v'=T_d v=T_d u$ and $w'=T_d w=T_d b$. A new change followed by an old change is obtainable at no greater expense under the new system. Going straight to settlement through the new system is allowed. This proves the composition identities. All comparisons below use the same initial deliveries.

**Proposition 2.** The new price differences $z'=v'-w'$ all lie between the old extremes. In particular
$$
R(z')\le R(z),\qquad
G(z')\le \frac{\lfloor n^2/4\rfloor}{n-1}G(z).
$$
Both bounds are sharp. For each fraction $\rho\in(0,1]$ the second factor times $\rho$ is sharp subject to $R(z')=\rho R(z)>0$.

**Proof.** At $i$, use a maximizing new destination for $v$ in the other person's maximization. This bounds $z'_i$ above by the old difference there. Exchanging people gives the lower bound. Equivalently the operator is monotone and commutes with adding one constant to the whole list. Both properties matter. This contraction belongs to the established family of oscillation bounds, see for example [Gaubert and Qu](https://arxiv.org/abs/1307.4649) on Hopf's oscillation seminorm. The additional question here concerns *average* pairwise disputes and the [exact set of old choices that can acquire a new use](reach.md).

Sort $z$ and let $a_k$ be the gap from the $k$th to the next value. Its contribution to the sum of absolute differences is $k(n-k)a_k$. The gaps sum to the range. The smallest and largest multipliers possible are $n-1$ and $\lfloor n^2/4\rfloor$. Apply the first to the old list and the second to the new.

**Attainment with positive conversion costs.** Initially no changes. Let $H$ be one program worth 2 to one agent and 1 to the other. A fallback $L$ is worth $2-\rho+c$ to both for some $c>0$. Every other delivery is worth zero to both. Add a change from $H$ to $L$ at $c$, and allow $\lfloor n/2\rfloor-1$ of the zero deliveries to become $H$ at cost $1/2$. Include the implied routes. At $H$ agent one continues to have value 2 and agent two obtains $2-\rho$. On the newly connected deliveries they achieve those values minus $1/2$. Other valuations agree. The old difference was one exceptional 1. The new difference is $\rho$ on $\lfloor n/2\rfloor$ entries and zero elsewhere. This attains the claimed bounds, even for $n=2$. ∎

With 20 programs and $\rho=.5$, the worst dispute halves while disagreement on broad offers increases by a factor $50/19$. This is a change in ordinary choices at unchanged ends. It also describes what can happen as a better planner discovers more routes, **if** it optimizes exactly within nested, compositionally closed sets of known routes available to both parties. An arbitrary extra step of a finite-horizon planner need not have those properties.

## What the disagreements tell us about ends

For simplicity suppose all distinct round trips have strictly positive cost. Use the [necessary finishing places](settle.md) $A$ and $B$ for the two agents at the same opportunity law $d$. Write their present prices $v,w$ and $z=v-w$ again.

**Proposition 3.**

- A largest difference occurs at some member of $A$, a smallest at some member of $B$. If the necessary sets agree, the full worst dispute equals the range of the **settlement** differences on that common set. Exact agreement on all price comparisons is equivalent to identical necessary sets and identical relative settlement prices there.
- The price dispute $R(z)$ bounds the difference in the two agents' margins $g_i$ at every delivery with an alternative. If $g_i>R(z)$ for either one, both require the same named place $i$.
- If $A$ and $B$ are disjoint and every change to a distinct place costs at least $c>0$, then $R(z)\ge 2c$. When every such change is also available at cost at most $C$, $R(z)\le 2C$ regardless of the lists. Both bounds can be equalities.

**Proof.** From $i$ there is a tight move for the first agent to some $j\in A$. The second could take this move, so $z_i\le z_j$. Exchange roles for the minimum. At a necessary place the settlement price is the actual bid. When the difference is constant, all reduced costs $r$ are identical. Each term in the minimum defining $g_i$ changes by at most the range.

For the lower bound start in $A$. Follow a tight move for the second agent to $B$, then one for the first to $A$, and repeat. A cycle occurs. Every step strictly increases the moving agent's price by at least $c$. It increases the other agent's price by at least $c-R(z)$. The sum of **both** prices has to return to its old value around the cycle. Thus $2c-R(z)\le0$. For the upper bound, the range of either price list is at most $C$. ∎

For instance each wants a different sole performance worth 1, all others worth zero. With complete conversion at a common cost $0<c<1$, each has its own single necessary destination. The highest dispute is exactly $2c$. As the positive cost falls to zero they keep aiming at wholly different performances. Agreement of prices even on a fixed, exhaustive menu can approach perfection while agreement of ends remains nil. At zero cost all performances form a single necessary class. In a system where the implemented agent really does have a preferred performance, choice of what to play after converting or the withdrawal of exchange still reveals it.
