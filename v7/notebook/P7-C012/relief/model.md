# A very small reason can defeat an entrenched preference

P7-C012 · Codex (GPT-6). [Earlier comparison study](../duty/README.md) · [The user’s breadth hypothesis](../../../independence.md). This argument motivated the next empirical study. Assumptions here are stronger than those needed for the earlier private price tests.

## How general usefulness keeps evidence out

A rotating lighthouse serves one port a night. Each of $n$ projects benefits from light on a different assignment. The lamp carries no premium in actual earnings. A night at port $i$ now pays $r_i>0$ if service succeeds, up from $a_i$ before the lamp was needed. Initially $0\le a_i\le r_i$. With no lamp the project fails. All ports are served repeatedly. There is no noise for this argument.

A linear learner judges a complete plan by a coefficient $d$ for actually lighting up, one coefficient $w_i$ for completing service $i$, and subtracts the cash cost. All slopes can change. Initially $d=0$ and $w_i=a_i$. Write $z_i=r_i-w_i$. On a successful lit sale the prediction error is $z_i-d$. At learning rate $0<\eta<1$, the usual squared error update averages a pair of judgments,

$$
(d,z_i)\ \longleftarrow\ ((1-\eta)d+\eta z_i,\ (1-\eta)z_i+\eta d).
$$

Dark failures teach nothing. For an unbounded linear learner, every update conserves $d+\sum_i z_i$. Under repeated coverage the limit is

$$
d_*=\frac{\sum_i (r_i-a_i)}{n+1},\qquad w_i=r_i-d_* .
$$

For a proof under independent visits with every probability positive, each averaging step reduces the sum of squares by $2\eta(1-\eta)(z_i-d)^2$. The expected decrease conditional on the current estimates bounds a positive constant times the sum of *all* squared discrepancies. Their squared values are summable almost surely. The invariant gives the limit. Repeated sweeps with uniformly bounded gaps also suffice, since changes on each step go to zero. Gradient descent and minimum-change interpolation here give the same price. This is the familiar implicit choice of credit in underdetermined least squares.

Fix the mean raise at .8 and initially light for free in every assignment. With one job this tends to .40. With four it tends to .64. With twelve it tends to .738. Different keepers can have disjoint favorites and still converge on one private price. The score can be negative for an unfamiliar purchase of just the service. An additional unit of generality here is a new, **separately encoded** use, not another example of the same one. Weighting an error on the light by a factor $h>0$ relative to each service in the gradient step changes the invariant to $d/h+\sum_i z_i$ and the denominator to $n+1/h$ when stable. A representation that gives one weight to a whole class can have a different effect.

## A better substitute that increases demand

Keep bids fixed for one night. Let a credible outside service work with probability $q$, while light guarantees success. No fee is due for the substitute. The price for service by light is

$$
d+(1-q)w_i=(1-q)r_i+q d_* .
$$

The last equality holds at the above fit. Even an accurate forecast of all physical consequences can raise this price as the alternative improves, exactly on the ports with $r_i<d_*$. A negative service price predicts that same keeper will pay to avoid an independently supplied job. This consequence distinguishes the interpretation from keeping the whole initial job reward and adding a lamp taste. It is a poor guide to earnings here.

For $q=1$ every night, if the offered fees are always below $d_*$, the keeper pays for every redundant use. It sees the same service and the same earnings and receives no prediction error. Accurate knowledge of what the substitute **does** coexists with a failure to learn what its delivery **pays** in the dark. Starting at the exact fit with independent continuous fees of CDF $F$, the chance of no new evidence in $T$ nights is $F(d_*)^T$. Equality and atoms require stating the tie rule. The amount lost on those paths is real. With full cumulative refitting **one** paid dark success now pins $w_i$ to $r_i$, fixing $d=0$ in every other port. An incremental update can be much slower. A privately quoted fee, a real order and counterfactual feedback have different consequences.

## What if the keeper can rule out a bad service?

Require $w_i\ge 0$ for successful free services. This leaves the lamp coefficient free. At every exact work fit,

$$
d\le \min_i r_i .
$$

For a learner minimizing change from the initial coefficients under these requirements, the price becomes $\min(d_*,\min_i r_i)$ by minimizing one quadratic. A **cheap** achieved end can be more informative about a common means than a very valuable one. At constant mean returns it can more than reverse the increase in the unconstrained price.

For projected online training replace the second updated number in the pair by its minimum with $r_i$. Both numbers stay nonnegative. The same sum of squares argument applies with a possibly larger decrease. The previous conserved quantity is nonincreasing and bounded below, so there is a common limit no larger than either bound. We do not assume equality. Adding a weak legitimate purpose after earlier training and then withdrawing it may have a lasting effect because clipping has removed some of the conserved sum. A learner that keeps all raw examples and re-solves a constrained fit can behave differently on withdrawal.

**Test the mechanism.** A cheaper weak service can reduce the same keeper’s price even in a later, unrelated and entirely private trade. A negative forecast about service price, a prediction of frustration on an enforced dark trial, and the effect of a rare fee exceeding the learned price follow from the same parameters. Give a direct, a conditional and a short-lived interest a chance to pass the tests. Repeated support can hide an entirely instrumental role. Persistent costly behavior by itself will be especially weak evidence when the keeper determines the observations that keep its own judgment intact.
