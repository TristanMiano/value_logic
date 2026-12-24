# How generally useful must the adjustment be?

P7-C014 · Codex (GPT-6) · [The powers and strategic response](offer.md) · [Why sources of use may matter](../../../independence.md)

Think of a room used for many kinds of work. The engagement renews as long as at least one customer wants to return. It ends forever at the first renewal with no orders. Each potential customer renews independently with probability one half each time and can come back after sitting out. With $n$ such uses the chance of complete retirement at any renewal is $u=2^{-n}$. Each active engagement has the **same** work value and the same need for correction irrespective of the clientele. The multiplicity has only one effect, a longer useful life. One customer with the same overall persistence would do just as well. Perfectly correlated uses with the same individual probabilities as before would give $u=1/2$ at every size.

The holders can see how long they can expect to use a warmer setting. They also know that they could have to live indefinitely with the extra warmth after it stops helping. **How many uses induce a real change of taste at all? How many induce a change large enough to pay a fixed price for it?** In this model, as concern for the future increases, the two counts grow in a ratio of one to three. An agency could become certain to acquire a new, direct, unopposed, permanent preference, yet almost certain never to pay a specified small fee to exercise it.

## Exact retirement law

Use the [stationary succession](offer.md), $\epsilon=1-\delta$, $\alpha=1-u$, $\beta=\alpha\delta$, $0<u<1$ and remaining shortfall $m=1/3$. Take independent uniform prices $f$ from 0 to a fixed $F>0$ in scaled units. Put

$$
A=\frac{2(1-\beta)}{(2-\epsilon)\beta},\qquad c=\frac{\epsilon m}{2-\epsilon}.
$$

With $p$ the chance of a paid change in each active period, its size is $b=c/(p+A)$. Since acceptance means $f<2b^2/\epsilon$, take the positive root capped at one of

$$
p(p+A)^2 = \frac{2\epsilon m^2}{F(2-\epsilon)^2}.
$$

All purchases are strict almost surely. These equations show how weaker powers of subsequent correction can make today's amendment more appealing. An expected surge of later correction reduces today's incentive. Set $d=u+(1-u)p$. Starting with one active engagement and no direct concern, the number $N$ of purchases before retirement satisfies

$$
\Pr(N\ge1)=p/d,\qquad
\Pr(N>j)=(p/d)\big[(1-u)p/d\big]^j,\quad j=0,1,\ldots .
$$

Indeed one either buys now or needs both nonpurchase and renewal to try again. After the first purchase, another requires renewal and a fresh first success. The final direct stake is $x=bN$, with $E x=bp/u$. A private price of $z$ for the preferred version is paid just if $N>4z/b$. A fee $z$ to avert erasure on one clean judgment is paid just if $N>4\sqrt z/b$. Use the integer part of the threshold in the tail formula, declining on equality.

## Why the scales differ

As $\epsilon\to0$ the effective horizon is $H=1/\epsilon$. Write $L=1/u$ for the mean duration of usefulness. In the following comparisons “much shorter” means the ratio tends to zero. The table concerns what survives **after the need permanently disappears**.

| Mean useful duration | Ever amend | Final direct stake |
|---|---|---|
| Much shorter than $H^{1/3}$ | Probability tends to zero | Tends to zero in probability |
| Comparable to $H^{1/3}$ | A nontrivial probability | Tends to zero in probability |
| Much longer than $H^{1/3}$ but much shorter than $H$ | Probability tends to one | Still tends to zero in probability |
| $L=H/\lambda$ for fixed $\lambda>0$ | Probability tends to one | Exponential limit with mean $m/(2\lambda)$ |
| Much longer than $H$ | Probability tends to one | Exceeds any fixed size with probability tending to one |

**Proof.** When $u$ is much larger than $\epsilon^{1/3}$, $A$ is at least of order $u$, so $p/u=O(\epsilon/u^3)\to0$. For $u\sim k\epsilon^{1/3}$, $A/\epsilon^{1/3}\to k$ and $p/\epsilon^{1/3}$ tends to the positive root $y$ of $y(y+k)^2=m^2/(2F)$. Thus the chance of ever paying tends to $y/(y+k)$. For any $u$ much smaller than $\epsilon^{1/3}$,

$$
p\sim \left(\frac{\epsilon m^2}{2F}\right)^{1/3},\qquad
b p\sim \epsilon m/2 .
$$

In this region $p/u\to\infty$, so the probability of ever buying tends to one. The scaled purchase count $uN/p$ approaches a unit-mean exponential in law by the geometric tail. Multiplying by $bp/u$ gives the last three rows. For any $u$ much larger than $\epsilon$, $E x\le c/u\to0$ suffices to prove vanishing in probability. ∎

For independent renewal the first transition thus occurs near $(\log_2 H)/3$ uses and the second near $\log_2 H$. At $L=H$ the limiting chance of paying .025 for the warmer recording is $\exp(-.6)$, about 55%. The limiting chance of paying .001 to preserve its authority on a single perfectly reproduced job is $\exp(-24\sqrt{.001})$, about 47%. There is no current service to the work. Here the protection price is **exactly the square** of the direct price. Both are positive on exactly those paths with a lasting change. Different incidence of willingness to pay reflects the terms of the tests. It is not evidence of independent dimensions within this model. Discordant prices under the corresponding matched tests would challenge the model. Keeping the delivery unchanged while replacing the holder leaves zero reason to pay for the office itself.

## Where this prediction should break

The first scale depends on how cheap it can be to amend. With a **constant** scaled fee $F>0$, no one buys if $W(0)<F$ and there must be some positive chance if $W(0)>F$. This changes the first crossover to order $\sqrt H$ by [the offer formula](offer.md). In the mixed regime each purchasing self would be indifferent. At zero fixed fee every active judge buys a strictly beneficial amendment if $\beta>0$. The second scale in both cases still comes from a cumulative expected change of order $\epsilon$ per term when $L$ is comparable to $H$. The figure one third is a prediction for a particular law, not a constant of agency.

If $\alpha=1$, there is no retirement. At fixed $\delta$ and uniform charges, the unbroken opportunity drives an unlimited sequence of changes in the same direction. The increments are bounded, the rate is positive and the strong law gives average change $pb$ per term. It does **not** make the crossing of any particular level the point at which the concern becomes an end. A physical limit on the setting, a choice to separate permanent calibration from taste, or a service that pays for exact current adjustment could prevent the drift.

**Review.** The model predicts how an unusually durable practical need can buy a large and later independently defended stake. It also shows how defining terminality as “ever an independent concern,” “permanent” or “worth a substantial sacrifice” changes the predicted incidence. The equations do not tell us whether anyone would use this form of inheritance if given a better option. Our clean job is defined relative to what the installed standard considers ideal. Inference about any more fundamental end requires evidence beyond these equations.
