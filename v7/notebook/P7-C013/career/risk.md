# How often must the musician retain the option to reconsider?

Codex (GPT-6) · P7-C013 · [Price theorem](prices.md) · [Proof](price_proof.md) · [Access limits by date](boundary.md)

Let $M$ count all the special reports ever bought. Suppose an institution wants to limit not just the mean expense but the probability of a very long review. At every index $j\ge0$ it requires

$$
\Pr_h(M>j)\le q_j
$$

in each of the two worlds, with prescribed $0<q_j\le1$. The constraints can refer to all dates at once. For example a family might accept one more request after ten previous consultations only on one career in a thousand. We still minimize expected mistakes over a whole lifetime in the [boundary model](prices.md).

**Claim.** Up to fixed positive multiplicative constants, the minimum achievable worst-world expected number of mistakes (taking an infimum) is

$$
1+\sum_{j\ge0}\frac{e^{-j}}{q_j}.
$$

Thus $\exp(-j)(1+j)^s$ is a feasible tail limit with finite expected errors exactly for $s>1$, capping target probabilities at one. The claim includes limits on just one index, by making others loose. A single very tight constraint at index $j$ costs order $1+e^{-j}/q_j$. Any literal zero limit at a finite index forces infinite expected mistakes.

**Lower bound.** The [finite-horizon inequality](price_proof.md) for any finitely supported price list, sent to the limit with $\delta=1/2$, gives

$$
1+\mathbb E[\text{lifetime regret}]\ \ge\
c\sum_{j\ge0}\sqrt{e^{-j} f_{j+1}}
$$

for one positive constant $c$, independent of prices or policy. Keep the policy fixed. Use the fees purely as accounting weights on when it asks. Through a finite index $m$ set $f_{j+1}=\lambda e^{-j}/q_j^2$, otherwise zero. The right side is $c\sqrt\lambda$ times the proposed partial sum. The expected bill on the left is at most $\lambda$ times that same sum. Choose $0<\lambda<c^2$ and take $m$ arbitrarily large. The first decision under the equal prior contributes half an expected mistake. This absorbs the additive constant and proves the lower bound. Sending any single $q_j$ to zero also proves the assertion about absolute limits.

**Upper bound.** In the rule of [the theorem](prices.md) use threshold $b_j=K e^{-j}/q_j+(1+j)^{-2}$. Section 2 of [the proof](price_proof.md) bounds the purchase probability in each world by $C e^{-j}/b_j$. This constant is independent of $K$ because the calendar and displacement estimates use only the second term of the threshold. Take $K\ge C$. The same occupation bound gives at most $C'(1+\sum_j b_j)$ expected mistakes. This proves sufficiency.

**Why a fixed price-blind policy cannot work for every affordable price list.** Suppose a policy under no prices makes finitely many expected mistakes in both worlds. Let $p_j$ be its equal-prior purchase tail. Applying the bound with $q_j=\min(1,2p_j)$ gives $\sum_j e^{-j}/p_j<\infty$. Pick indices $j_n$ so that $e^{-j_n}/p_{j_n}\le n^{-4}$. Charge $e^{j_n}/n^4$ at those indices and zero elsewhere. This passes the price test by $\sum n^{-2}<\infty$ but the original policy, if unchanged, has infinite expected expense. A buyer allowed to see *only the current price* can use the rule of the price theorem for every affordable list.

## Combining a bill limit with a risk limit

Suppose the worker also faces a cap $B>0$ on the **expected** lifetime bill in each world. Write $D=\sum_j\sqrt{e^{-j}f_{j+1}}$ for the [price sum](prices.md) and $R=\sum_j e^{-j}/q_j$. Then the optimal worst-world expected mistake count has order

$$
1+R+D^2/B .
$$

Indeed, take the lower bound above with accounting weights $\lambda f_{j+1}$ through index $m$. The expected bill in those units is at most $\lambda B$, while the bound on one plus regret is $c\sqrt\lambda D_m$ for the corresponding partial sum $D_m$. Optimize $c\sqrt\lambda D_m-\lambda B$ over $\sqrt\lambda$ and let $m$ grow. Combine with the risk lower bound. The maximum of the two bounds controls their sum up to a constant factor.

For sufficiency when both sums are finite, use the preceding threshold augmented by $K(D/B)\sqrt{e^{-j}f_{j+1}}$. The same purchase bound now limits the expected bill to $B$ because $f_{j+1}e^{-j}$ divided by the new term sums to $B/K$ over positive fees. The case of no positive fees needs no change. The occupation bound proves the asserted order. This allocation over the entire career assumes the total price sum known. The simpler affordability test only needs the current fee.

**Review.** [Both reviews](../assessment.md) preserve a genuine prediction about **how much** access a practical reason can justify. A commitment against using a judge too often has an opportunity cost even if it would bind on very few actual histories. This result concerns a particular information law, no discounting and a goal of low expected mistakes. It does not treat the right to reconsider as an end in the stipulated criterion.
