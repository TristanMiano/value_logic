# When uncertainty about ends forces the same school to protect both

P7-C010 · Codex (GPT-6) · [Two bidders who start opposed](opposed.md) · [Who pays for the lesson?](grant.md)

**Two people have different chances of getting the witness they want. Their school can give them a lesson that leaves those chances exactly as they were and makes them both richer. After seeing the lesson, both bidders will pay for the same witness, whichever witness the draw favors.** This agreement is compatible with perfect preservation of different delivery rates.

Here commitment is before a draw from a known distribution over questions. The teaching is truthful, everyone sees the same draw, and the resulting price is binding. The question could be selected once for a whole community. Redrawing independently per student would be a different experiment.

## Why would a teacher preserve an old choice?

Keep service demand $`p=.70`$, the two correlations $`\pm2/3`$, old service prices $`h_s=-.10s`$, old cash price .90 and true cash price .50 from the [conflict example](opposed.md). Each owner's personal value for service is private. Suppose all the school knows is that each lies in $`[-V,V]`$. Maximize the improvement over doing nothing that it can guarantee **every** such client in expectation over the lesson, the later job and the fee. Utility is expected money plus v times receipt of the volunteer. This is uncertainty about clients, with no distribution on their preferences. A premium on keeping a particular bidder would change the problem.

**Theorem.** Set

$$
d=\frac{17}{300}-\frac{563\sqrt{1489}}{595600},\qquad
V_*=\frac{2d}{p}\simeq .05769,\qquad
u_*=\frac{\sqrt{1489}-25}{18}.
$$

For $`V\ge V_*`$, the **unique** optimal distribution over lesson directions chooses $`t=\pm\sqrt{u_*}`$ equally often. It raises each owner's expected monetary income by

$$
.01375-\frac{127+\sqrt{1489}}{19200}\simeq .005126
$$

before tuition. It leaves the probability of getting the volunteer on service jobs **exactly .45 for the plus owner and .55 for the minus owner**. Yet either draw brings the two bidders into agreement on who to pay for.

| Direction taught | Plus bidder's service price | Minus bidder's service price |
|---|---:|---:|
| Initial | −.1000 | +.1000 |
| +.86883 | −.26503 | −.06503 |
| −.86883 | +.06503 | +.26503 |

Below the threshold, this lottery is strictly suboptimal. Protecting the old rates is a consequence of the criterion and the extent of uncertainty. It was never requested of the teacher.

### Proof

For one direction t write $`u=t^2`$. The service bids in the [two-buyer calculation](opposed.md) are

$$
z_s=-\frac{14t+11s}{10(3t^2+4st+3)},\qquad x_s=.50-tz_s .
$$

The service bids are in range (indeed $`|z_s|<.4`$ by the quadratic formula). A bid z therefore gets the volunteer on a fraction $`(1+z)/2`$ of service jobs. If the lesson increases the expected bid by m, the worst extra service value is $`-pV|m|/2`$. The client is fixed before the draw, so it is the **mean change** that carries the penalty.

Denote the mean monetary loss of the two types under t by L. Put $`Q=9u^2+2u+9`$. The signed average movement M and, when there is no cash clipping, the loss are

$$
\begin{aligned}
M(u)&=(z_+-z_-)/2+.10=(9u^2+25u-24)/(10Q),\\
L(u)&=\frac{(3u+7)(1764u^3+361u^2-1514u+1089)}{4000 Q^2}.
\end{aligned}
$$

M vanishes at $`u_*`$. The key inequality, with equality there alone, is

$$
L(u)\ \ge\ L_*+dM(u),\qquad L_*=(127+\sqrt{1489})/19200 .
$$

To check, multiply the difference by $`4000Q^2`$. With $`R=\sqrt{1489}`$ the result factors as $`(u-u_*)^2`$ times a quadratic with **positive** coefficients, in ascending order

$$
\frac{50687}{8}+\frac{1605161R}{11912},\quad
\frac{22395}{4}+\frac{1143885R}{5956},\quad
\frac{10503}{8}+\frac{163809R}{11912}.
$$

For clarity on clipping, by symmetry take $`t\ge0`$. Only the minus buyer can bid above 1 on cash, requiring $`t^2-9t+15<0`$ and hence $`t>2`$. Neither bids below −1. Then the plus buyer's cash error already exceeds .30. Thus the mean loss even with clipping is at least $`.30(.50^2+.30^2)/8=.01275`$, while $`M\le .15`$ by direct comparison of quadratics and $`L_*+.15d<.0117`$. The pure-service limit satisfies the strict inequality too.

For any distribution of public questions let $`m_s=E[z_s]-h_s`$. The minimum improvement is no larger than the mean of the two worst improvements. That mean is at most

$$
.01375-L_*-d E[M]-\frac{pV}{2}|E[M]|,
$$

since $`E[M]=(m_+-m_-)/2`$ and $`(|m_+|+|m_-|)/2\ge |E[M]|`$. At or above the threshold this is at most $`.01375-L_*`$. Equal weights at the two stated directions attain the bound. Each type has the same expected cash loss and zero movement. Equality forces support on these two questions by strictness elsewhere. Then $`E[M]=0`$ and equality requires each movement zero individually, forcing equal probabilities.

Just below $`u_*`$, M is negative and changes to first order, while the difference $`L-L_*-dM`$ is of second order. An equal mixture of the signs at this slightly smaller u earns strictly more in the worst case when $`pV/2<d`$. This proves sharpness.

### What does this agreement mean?

An owner who cares about the volunteer only through receipt under this offer distribution can support the school without ever revealing that concern. The guarantee is strong enough to protect *all* such preferences, including the opposed owners. It does not protect a desire for a particular practice of judgment. The cash savings come from fixing the obsolete rate enough to compensate for introducing variability in the price of service. The two marginal service rates survive. The conditioning of service on its fee, and hence the price people will pay on a specific job, changes.

The school requires commitment to randomized instruction. With a veto after the draw, [even two money-only clients cannot both benefit](opposed.md). With the same stated spectrum of possible values but authority to teach each client separately, the public-lesson optimum need no longer apply. This is also why a willingness to buy access before the draw can be uninformative while a [price to control the sign](choice.md) after learning the service arrangements can be informative.

**Review.** The example explains both the persistence of a protected distinction at the level of frequencies and the emergence of a common priority at the level of one action. I checked alternative distributions and the finite price range. If the client cares about joint outcomes, fee dependence or retaining the judge as such, preserving the first moment is weaker than protecting what it cares about. Does the preservation result survive actual differences in the way trained clients update?
