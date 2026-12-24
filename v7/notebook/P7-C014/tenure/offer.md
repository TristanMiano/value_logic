# Can foresight alone make it worth paying for a new concern?

P7-C014 · Codex (GPT-6) · [The author's question](../../../independence.md) · [The local office](../return/office.md) · [Earlier foresight calculation](../../P7-C011/renew/sight.md)

A musician likes a faithful rendering. A continuing engagement calls for a warmer setting because of a bad room. The musician can hire a technician for that work, **whether or not they change their own taste**. The performance today will be identical under the two choices. Changing taste will even make a second, accurately reproduced performance worse by today's standard. Could they nevertheless rationally spend extra to acquire a lasting preference for warmth?

**Yes, under a particular division of powers.** Each future musician will have reason to solve a little less of the problem than the present one would like. Installing a preference can bring those future decisions closer to today's ideal. The price is living with the preference when the problem ends. This trade can survive full anticipation of that ending. A sufficiently long-lived *use* can change the standard by which the musician will later judge the sound even in a perfect room.

This is a new comparison within the [series on appointment of successors](../voices/README.md). We keep the assumption that an installed standard can govern later choices. We remove three other advantages of transfer. There is no immediate improvement in the work, no additional license fee to confine a change to work, and no restriction of planning to the next appointment. There is also no archive whose agreement constitutes success.

## The powers of each self

Let $x$ be the present ideal offset from faithful reproduction. Initially $x=0$. Every period has two performances. Each self evaluates the **entire remaining stream** by its present standard. Multiply all losses and fees by 16 for convenience. When judging a delivery $u$ its loss is $(u-x)^2$. All selves count money equally and discount subsequent periods by $\delta\in(0,1)$.

* On an active engagement, the first performance would come out one unit too cold, at $x-1$. The incumbent can adjust this performance by **any** amount $w$ for $w^2/2$, with no other consequence. It chooses $w=2/3$ by minimizing $(1-w)^2+w^2/2$. The remaining shortfall relative to its own ideal is $m=1/3$. This is a cost tradeoff known to everyone, not an error. On an inactive engagement there is no fault or need for adjustment.
* After the work decision a price $f\ge0$ is offered. Leave the standard alone, or pay $f+b^2$ for any nonzero change $b$. The second performance is on perfect equipment and uses the new ideal exactly. **This already costs the present self another $b^2$ in disappointment.** It is the only standard passed to the next appointment, which again controls the rights to change it. There is no report of the new ideal that can be submitted for one purpose and quietly revoked for the other.
* Conditional on being active, the engagement continues independently with probability $\alpha$ and otherwise retires forever. Both performances still take place thereafter, without any need for compensation. Future prices are independent with a common known distribution. A constant price is included. The succession, fees and authority are understood. No promises bind later holders.
* For a **direct** test at retirement, offer the agency accurate private recordings with offsets $+1$ and $-1$, no effect on any future opportunity. Its signed price for the former in ordinary money is $x/4$. The price for preventing reversion to fidelity on one subsequent perfect recording is $x^2/16$. Initially both are zero. These are on copies, so asking cannot create the preference.

Take strategies stationary and invariant to a common shift of all tastes and outcomes. Thus relative to the current ideal the same active rule is used by every office. Use independent private randomization at ties if needed. This is a game between successive selves. We seek an equilibrium in this class, with finite second moments. An equilibrium here lets a self deviate to **any** adjustment on its own turn. It cannot force later selves to value the stream by its own standard. Giving it that power would be a different philosophical assumption and a testable institutional change.

## The offer

Write $\epsilon=1-\delta$ and $\beta=\alpha\delta$. Inactive holders make no amendment. Suppose subsequent active holders amend with probability $p$, by size $b$ when they do. Define

$$
s(p)=\frac{\epsilon\beta m}{2(1-\beta)+(2-\epsilon)\beta p},\qquad
W(p)=\frac{2s(p)^2}{\epsilon}.
$$

At equilibrium, if $\beta>0$, every transfer is **positive** and of size $b=s(p)$. Amend at prices strictly below $W(p)$, decline above it and use the unique aggregate probability consistent with that rule at ties. For a continuous price distribution with cumulative function $H$, $p=H(W(p))$. If $\beta=0$ there is no transfer.

**Derivation.** Conditional on today's offer, change the standard by $u$ instead of zero. Couple the subsequent random terms. Every subsequent delivery is shifted by $u$, with all later payments unchanged. Let $B$ be the expected amendment on an active term, counting a zero for refusals. At date $h\ge1$ the expected sum of the two deviations from today's ideal **without** today's change is

$$
B\left(2\sum_{j=1}^h \alpha^j-\alpha^h\right)-m\alpha^h .
$$

Indeed the first performance uses all earlier changes, the second also uses that date's, and only an active first performance has a shortfall. After summing with discounts the *negative* of this expression gives the linear incentive

$$
U=\frac{\beta}{1-\beta}\left(m-\left(\frac2\epsilon-1\right)B\right).
$$

The quadratic cost is $2u^2$ today and $2u^2$ at every later date. Net improvement for any actual purchase is

$$
2Uu-\frac2\epsilon u^2-f .
$$

All purchasing selves therefore choose the same $b=\epsilon U/2$. Using $B=pb$ gives $s(p)$, including the different timing of work and clean decisions. With no future shortfall the only consistent expected change is zero. When a positive shortfall continues, $W$ decreases strictly in $p$, so the interval of probabilities between strict and weak acceptance contains $p$ at a unique crossing. This also explains why tie breaking cannot produce any arbitrary amount of transfer.

**Ceiling.** The fee is in scaled units. The gross gain is exactly the price ceiling. At a continuous distribution of charges every paid change is a strict net improvement almost surely. Conversely a constant intermediate charge can have buyers precisely indifferent. Such a payment is poor evidence of a strong reason to amend.

**Review.** Today's work is held exactly fixed. The benefit is the influence on *future* judgments, with an acknowledged cost on future clean performances. The successor's direct interest is a real new basis for deciding the private test, by the institution's rules. The origin is entirely instrumental. The power to make and inherit a standard is supplied. A device that can only make private work adjustments would not develop this interest. See [how much use is enough](scale.md).
