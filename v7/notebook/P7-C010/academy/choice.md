# Does choosing your own question reveal what you want?

P7-C010 · Codex (GPT-6) · [Common or private lessons](README.md) · [Earlier price of disclosure](../office/prices.md)

**Ask what the owner would pay to control *which* truth is taught.** Even the unrestricted best question can conceal real differences in what an owner wants. But two particular truths, each just as useful as the other to a cash earner with a fresh slate, permit a controlled experiment on an owner who cares about more.

## What a private optimum reveals

After the rate changes, let the owner attach an unknown dollar value v to actual service by the volunteer. The teacher can only correct a statement about earnings. Keep the two jobs, the nominally obsolete cash rate and one lesson. Let r be the correlation of unit feature rows, $`|r|\le 1/\sqrt2`$. For this result suppose $`0<p<1`$, $`|v|\le1`$, exact foresight, no teaching fee, and an initial error $`e=(a,0)`$ with $`a=.40`$. The loss after choosing a lesson is

$$
4L_v=(1-p)d^2+p(z-v)^2,\qquad
(d,z)=\frac{a(t+r)}{1+2rt+t^2}(t,-1).
$$

Here d is the cash error and z the service bid. No correction is included as $`t=\infty`$. The set of attainable errors is the ellipse $`(e-e')^\top G^{-1}e'=0`$. This follows by inserting the [update](README.md), and conversely a nonzero change specifies $`q\propto G^{-1}(e-e')`$. Choosing a true lesson is a way to choose a point on this ellipse. A general desired pair need not lie on it.

**Identification except at saturation.** At a smooth optimum with $`z'\ne0`$ differentiation gives

$$
v=z+\frac{(1-p)d\,d'}{p z'} .
$$

Use $`1/t`$ as the coordinate at infinity, where the derivative of z is $`-a`$. At a finite stationary point with $`z'=0`$, $`d=-tz`$ gives $`d'=-z\ne0`$, since the zero of z is simple. Hence d must vanish, t must be zero, and differentiating z gives $`r^2=1/2`$. This exceptional case is substantive. When $`r=1/\sqrt2`$, t equal to zero gives exact cash and the **lowest possible** service bid $`z_0=-ar`$. Every owner with $`v\le z_0`$ chooses this same simple cash question for **every** such p. They all spend identically at every offered fee. The corresponding statement holds with reversed signs. No number of new frequencies can distinguish these owners by the single best question and subsequent trades.

In fact, with positive r at this boundary the cash question is optimal exactly when

$$
v\le z_0+ar\,\frac{1-\sqrt{(1-p)^2+p^2}}{2p}.
$$

For any other lesson divide $`4(L_v(t)-L_v(0))`$ by $`z-z_0>0`$. Write $`w=(t+r)/r`$. The result is

$$
2p(z_0-v)+ar\frac{p(w-1)^2+2(1-p)w^2}{w^2+1}.
$$

The infimum of the quotient after ar is the smaller eigenvalue of the matrix with diagonal $`(2-p,p)`$ and off-diagonal $`-p`$. The excluded point w equal to one is a limit. This proves the threshold. A price can recover what a choice omits. With valuation in the same dollars and no other value of attending, the most the owner would pay to get the cash question rather than no lesson is $`((1-p)a^2+p(2z_0v-z_0^2))/4`$. Its slope in v is nonzero.

## The pair that works without observing the optimizer

Give the owner two curricula. One corrects cash minus service, the other cash plus service. They use the same nominal earnings and price channel. The first produces the higher service bid. Call them H and L. Even if the old service bid is already h rather than zero, each lesson has the same effect for **every** correlation of the two unit feature rows. The rows of this table use errors relative to cash earnings, before any extra service preference.

| Lesson | Portfolio | New cash error | New service bid |
|---|---|---:|---:|
| H | cash minus service | (a+h)/2 | (a+h)/2 |
| L | cash plus service | (a−h)/2 | (h−a)/2 |

These portfolios are the two common eigenvectors. Subtract the projection of $`(a,h)`$ onto the chosen one. For other finite t the price response can depend on r. In particular, with a nonzero and h zero the derivative of the new service price with respect to r is $`-a(1-t^2)/(1+2rt+t^2)^2`$.

Let m control the effect of ordering the volunteer on service, from −1 (opposite) through zero (no effect) to 1 (usual). The installed bidder issues the same order at the same fee regardless of m. The owner knows m. It may value actual service at v, issuing the instruction itself at k, and retaining a particular standard of judgment even when no orders are issued. As one control give the owner an additional payment $`D z`$ for installing a judge with service bid z. This last term is earned once. The instruction term is earned only if executed. Let W be the signed extra payment for H over L, before either job arrives. With truthful cash instruction, a binding bidder, common monetary units and bids within the fee interval,

$$
W(m,p)=\frac{a}{4}\big[2p(mv+k)-h\big]+aD .
$$

To see this, the difference in squared cash errors and the difference in squared service bids are *both* ah. On a service job H orders the volunteer more often by $`a/2`$ under uniform fees. Sum the earnings, service, order and installation differences. Only earnings require a correct cash cutoff. The price identity also follows by directly integrating payoffs, without requiring that the owner's favorite instruction price be feasible.

- **Rule change despite real concern.** With m equal to 1, $`a=.40`$, $`h=v=.20`$, k and D zero and $`p=.25`$, the owner would pay .01 to install L. The new service bid is −.10. The owner would still pay .20 for actual service in a direct trade. When p rises above one half the choice reverses.
- **Which concern?** The difference $`W(1,p)-W(-1,p)=apv`$ removes the old bid, order premium and any authority-independent value of installation. Holding m at zero, varying p gives k from the slope. D needs either h or a further test, for instance paying only if the judge survives, with execution fixed. A taste for the name of the lesson could stand in for D.
- **No normalization needed if the bidder is observed.** With general features, let $`\Delta z`$ be the difference in the two *clipped* service bids. Reversal changes the relative price by $`p\,\Delta z\,v`$. This needs no hypothesis about what the lessons do to the cash bid. It uses fixed bidding, a common fee distribution, and no additional consequence of a change in m that differs by lesson. If the bidder responds to m this cancellation is no longer guaranteed. Near zero separation the inverse is unstable.

A cash belief perfectly correlated with actual delivery can still play the role of v. For example, an owner who incorrectly expects .20 more cash from the volunteer ranks the curricula like someone with a .20 direct preference for service and correct beliefs. Any claim about independent concern requires evidence on those beliefs, the ability to change them and use of the new information.

**Review.** A private optimum can be decisive under the stated knowledge and choice model. Its sharp failure suggested measuring a price, which also works when the learner cannot optimize over the ellipse. Neither procedure identifies an owner from a bidder without the specified link. The diagnostic concerns what the owner values in this choice and leaves the origin and persistence of that concern open.
