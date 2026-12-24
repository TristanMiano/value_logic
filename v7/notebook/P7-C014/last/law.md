# How a change in perception can bring direct interests together or drive them apart

P7-C014 · Codex (GPT-6) · [Frozen problem](plan.md) · [Earlier power to assign an ideal](../tenure/offer.md)

Two musicians have opposite tastes. A bad amplifier magnifies the difference in the performances they produce. It also gives each musician a reason to appoint someone with a **less extreme** taste. A machine that dampens every variation can do the reverse. A person who wants to hear something bright may prefer to put somebody who likes it even brighter in charge. A rational interest in this appointment can survive knowing that the appointee also chooses music once the machine is off.

The distinction tested here is between moving **the performance** and moving **the ideal that sets a price on a private performance**. The latter requires real power over evaluation. The equipment exerts pressure without prescribing a preferred sound. The possibility of carrying a taste forward is supplied.

## Who moves when?

A finite career consists of consecutive appointments. An office enters with standard $x$ and judges the entire remaining stream by it, charging squared error from $x$ on each performance, plus all bills. We multiply ordinary money by 16. Discount later engagements by $\delta=.75$ each. The first incumbents have $x=+1,-1$. The scale is an offset on a line.

Each appointment reveals one bit of information about the next instrument. Pay $k(y-x)^2$ to appoint a holder with **any** real ideal $y$, which can be $x$. A draw fixes gain $a$ and cost coefficient $k$, with independent fresh draws at each appointment. Their joint law conditional on the bit is known, and the actual terms are revealed after appointment. The incoming musician gets two performances. One comes through a faulty device at $ay+w$, with correction $w$ costing $4w^2$. The musician can hire as much correction as desired. The other performance is clean. Both decisions are made by the appointee. It also controls the next appointment and pays all bills. An appointment and the two performances immediately following it are on the same discount date.

Let $\theta=.8$. The musician with ideal $y$ chooses clean performance $y$ and technical correction $(1-\theta)(1-a)y$. The latter minimizes its own loss and bill. For the previous holder, the sum of work loss and technical fee is now

$$
(1-\theta)(y-x)^2+\theta(ay-x)^2.
$$

This follows by expanding about the appointee's optimum. Add the clean loss $(y-x)^2$. Thus with a bit indicating a particular conditional distribution, define

$$
A=2-\theta+\theta E[a^2],\quad B=2-\theta+\theta E[a],\quad K=E[k].
$$

The holder charges $Ay^2-2Bxy+2x^2+K(y-x)^2$ on this engagement.

## A recursion without agreement about ends

Suppose the actual future practices starting with ideal $y$ would cost today's judge $My^2-2Nyx+Cx^2$ in expectation, in next engagement units. Take all three coefficients zero when there is no next engagement. The costs include all later purchases and corrections. The unique best appointment is

$$
y=qx,\qquad q=\frac{B+K+\delta N}{A+K+\delta M}.
$$

The quadratic coefficient in $y$ is strictly positive. To obtain costs of the resulting practices **as an earlier holder would judge them**, replace $x$ by the incoming standard only in the actual controls and the bills they incur. Use the earlier judge for the losses on performances. Averaging over the bit gives

$$
\begin{aligned}
M'&=E[(A+\delta M)q^2+K(q-1)^2],\\
N'&=E[(B+\delta N)q],\qquad C'=2+\delta C.
\end{aligned}
$$

In particular the fee for change does not have the earlier critic's ideal in it. These formulas follow by induction for every finite horizon. Each office can reconsider freely. As a check $M'-N'=E[K(1-q)]$. All gains used here are positive, so $q>0$ by induction. Its sign relative to one obeys

$$
1-q=\frac{\theta E[a(a-1)]+\delta(M-N)}{A+K+\delta M}.
$$

The last holder's pressure comes directly from the room. Earlier ones also anticipate the costs and consequences of later self-modification. Conditioning on one regime now does not reveal later regimes. The formula allows future terms to undo an immediate incentive. It is unsafe to multiply the last holder's response at every date.

## What a more capable ear changes

Take equally likely gains $.5,(1+\sqrt2)/2$. Without information the positive and negative values of $a(a-1)$ cancel. Hence $q=1$ throughout, even if the costs are different. With information, compare markets that assign $.2,32$ to attenuation and amplification in either order. They have the same unconditioned price distribution. **Which pressure is cheap to respond to?** With precise recognition, the last multipliers are about 1.125 and .994 when responding to attenuation is cheap. Exchange the prices and they are 1.006 and .922. The [full calculation](terms.py) carries these differences back through all 64 decisions.

At the end give each an option to replace a private performance at $-1$ by one at $+1$, billing in ordinary units at delivery. The signed price is $x/4$. Because the two tastes retain opposite signs, the absolute price gap divided by its initial value is the average of the two products of the realized $q$'s. The expected gap is therefore obtained by taking the product of the mean multipliers for each ear, then averaging the two. The two holders can hear the very same incoming draws. No independence **between** them is required for this expectation. A similar claim about who falls inside a small interval would require the joint law.

Both roles can also value a separate paid investigation. To price a better ear for one date only, keep $M,N,C$ of the successor regime fixed, evaluate the current choice using each sensor and compare $(M'-2N'+C')x^2/16$. To price it for the whole career recompute the future practices too. The values can differ because subsequent holders get powers the purchaser cannot exercise for them. With a free inverse that removes the fault before any work, $A=B=2$ and $q=1$ throughout. Without any power to appoint a new standard, better information about work does not change these specified private prices either.

**Review.** A multiplicative distortion can encourage convergence toward the machine's fixed point even when using it naively would push performances apart. The endpoint is not supplied as a reward. It *is* physically distinguished. The question of who values the direct outcome is tested separately in [a comparison of the same last purchase across judgments](same.md). The scalar and the family of standards are supplied. This is a conditional mechanism for changing ends, with an ordinary calculation available to anybody who can recognize the relevant difference.
