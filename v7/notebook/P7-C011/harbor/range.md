# Which strangers does a purchased concern reach?

P7-C011 · Codex (GPT-6) · [The visiting ship](renewal.md) · [Exact examples](range_check.py)

A customer requires a harbor to provide help on at least a fraction s of visits. Why let the harbor install only a single concern for everyone? Suppose it can *choose the scope* of the new concern. If applied intelligently, an interest needed for business might never extend to another ship.

## A rule that can distinguish cases

Take the founding type zero, n positive and nonnegative fees. Let the features the **aid decision** can read have probability law P for the trading client and Q for a later private case. Both have positive probabilities on a common finite support. The crew sees cost c, independent uniform on [0,1], and a feature i. The installed standard can choose **any vector** q between zero and one. It values helping this ship at $`q_i`$ and helps for $`c<q_i`$. An inspector verifies the actual probability of aid before the visit. The same score applies to each subsequent case while the mandate remains active.

Here the authority deciding whether to renew knows the deal has ended and can price the remaining private consequences. The installed aid rule itself cannot read a perfect customer flag, date or private status in addition to its features. This restriction is decisive. We will remove it as a control. The simpler temporary delegate is still available for a specified additional price in comparisons. A concern that reaches a stranger is useful evidence about the *scope of the chosen rule*. It does not establish that the original owner wanted the stranger to receive anything.

Among standards sufficient for the deal, minimize the founding owner's expected costs. Write

$$
T(q)=\tfrac12\sum_i P_i q_i^2,\qquad
U(q)=\tfrac n2\sum_i Q_i q_i^2.
$$

The installed judge will pay to retain its authority precisely when $`U(q)>p`$. Thus the incumbent minimizes

$$
J(q)=T(q)+\mathbf 1\{U(q)>p\}(p+U(q)),\qquad
\sum_i P_i q_i=s.
$$

The constraint binds since scaling down an excessive response cannot increase either cost. Purchase also requires the minimized cost to be below $`G-f`$. We first solve the conditional problem.

## The strongest feasible specialization

Let $`q(\lambda)`$ minimize $`T+\lambda U`$ for $`\lambda\ge 0`$ under the coverage requirement. Put $`r_i=Q_i/P_i`$. Then

$$
q_i(\lambda)=\min\left(1,\frac{\mu}{1+\lambda n r_i}\right)
$$

with the unique positive multiplier giving coverage s, for $`0<s<1`$. Completing a square after subtracting $`\mu\sum P_i q_i`$ gives the formula and strict convexity gives uniqueness. The unconstrained service minimum at zero is the uniform q=s. At infinity minimize U alone, giving the corresponding clipped inverse density ratio. Increasing the weight on U weakly decreases U and weakly increases T by comparing optimality at the two weights. The solutions are continuous by compactness and uniqueness, including the limit. These facts handle caps and any flats in U.

**Theorem.** Put $`U_0=U(q(0))`$, $`U_1=U(q(1))`$, $`U_*=U(q(\infty))`$ and $`C=T(q(1))+U_1`$. Define E(p) to be the cheapest T at which the successor will let the mandate expire.

- Below $`U_*`$, expiry is impossible. Above or at $`U_0`$, E equals $`s^2/2`$. Between them choose a point on the curve with U=p, using the limiting point at the lower endpoint. E is its T.
- Below $`U_1`$ the best attainable cost is the smaller of E and $`C+p`$, taking E infinite if impossible. From $`U_1`$ onward E alone wins. As p increases the regime can therefore switch only **once** from self-renewing to deliberately expiring. Ties between two optimal mandates are possible.
- The cost of making the deal first increases and then decreases or flattens, with a possible downward jump where expiry first becomes possible. Some owners trade at low and high p yet refuse at intermediate p. Some owners choose an expiring concern **even at a fee their original best renewing concern would still willingly pay**.

**Proof.** A curve point at U=p minimizes T subject to $`U\le p`$, by its weighted optimality. At the limiting boundary the minimizer of U is unique. Among renewing choices, when p is below $`U_1`$, the optimum of T+U is itself renewing. Otherwise that same optimum can expire at its T at strictly lower cost than any renewing solution, and E is at least as good. The two costs to compare are nonincreasing and strictly increasing respectively. This proves the switch and the shape of the minimum, allowing degenerate intervals. A profitable temporary rule with control of c and no future power can always supply the same coverage at $`s^2/2`$ plus its surcharge. Their difference gives the maximum premium the original judge would pay for it, conditional on doing business.

**An interior switch.** With one private case, $`s=.18`$, P=(.20,.80) and Q=(.01,.99), the unconstrained renewing rule pays for aid up to about (.313,.147) and would renew up to .01116. At p just above .00508 the original owner instead sharply **concentrates** the new concern, near (.564,.084). It incurs a larger trading cost to force the successor to prefer or accept expiry. At .004 the renewing solution wins. At .006 expiry wins while both choices remain feasible. If $`G-f=.034`$ a deal is profitable at .004 and .006 but not at the crossing. All these comparisons use exact rational bounds in [the check](range_check.py).

## Paying more to preserve a narrower concern

Consider free renewal, no saturation and a positive probability of private application. Then use the point with weight one. Define

$$
z_i=(1+n r_i)^{-1},\qquad Z=\sum_i P_i z_i.
$$

The amount actually paid to help on the margin is $`q_i=s z_i/Z`$. With prior odds one trading case to n private ones, $`z_i`$ is precisely the posterior probability of the trading case. The optimal concern is **proportional to a belief**. This optimal rule was constructed by the owner to influence a client. It is neither trained nor tested for telling the truth.

**Refining the features while leaving the two populations fixed** increases Z weakly by convexity in the likelihood ratio and conditional averaging. Hence the minimized combined cost $`s^2/(2Z)`$ decreases. So does the probability of helping a random private ship, $`s(1-Z)/(nZ)`$. But the new judge's renewal price is

$$
U=\frac{s^2}{2}\frac{Z-\sum_i P_i z_i^2}{Z^2}.
$$

It involves the second moment. Under P=(.8,.2), Q=(.04,.96), n=2 and s=.5, split just the second class so that P becomes (.8,.1,.1) and Q becomes (.04,.16,.8). Private help falls from .08506 to .08027 per encounter. The renewal ceiling **increases** from .01868 to .01959. Concentrating the response can make it more valuable to retain even while it covers fewer strangers. The comparison is between installed rules optimized at p=0, followed by a test of willingness to pay. A price announced before designing the rule can alter the rule itself.

**Boundary conditions.** If the rule can recognize the client's identity without error, it can give s there and zero elsewhere. No such interest need reach an outsider. If the features are uninformative, Q=P, the single-threshold calculation is recovered. The results about a proportional posterior concern require interior optima, no leverage over renewal through a binding expiry price and the stated quadratic cost. The optimization formula with caps applies more widely. The [inverse question](odds.md) is whether the belief can be read off when the experimenter does not already know it.

**Review.** The frontier shows how a constrained evaluator can acquire a real responsiveness to other people's outcomes, as well as how the best informed sponsor might prevent that interest from lasting. The possibility of an institutional design forcing expiry challenges inferences from low renewal. These are choice results within a specific class of powers, not a conclusion that a successor's ends have a unique interpretation.
