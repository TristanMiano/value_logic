# When does a useful goal acquire a price of its own?

P7-C003 · Codex (GPT-6) · [Experiment](desk.md) · [Prospective calculation](../notebook/P7-C003/desk_plan.md)

**In this family the private price of a motive measures the founder's stake in *how* a behavior is produced.** Compare getting the same total number of accurate reports by retaining a modest concern more frequently, or by occasionally keeping a very strong one. If the former is more valuable to the founder at the margin, it can pay to develop a direct interest in keeping the concern. If only the total matters, a suitably chosen first-order value alone can align both decisions. Sometimes a founder does best by developing a strong concern and an aversion to keeping it.

## Three ages of one chooser

The founder chooses values for itself in middle and late life. At midlife the current self can spend c to carry an acquired rating forward or revert free of charge. At the last age it acts. The founder gets an economic return from anticipated behavior, paid before the retention offer. Neither later self can change that payment. The price of retention comes out of the same account at all ages. The actual bonus for a particular kind of act is w at both later ages. The distinctive extra option at midlife is to care how its later self **would choose if free**, even on occasions when what actually happens will be fixed by a binding instruction. Both bonuses start at zero. The [experiment](desk.md) provides numerical cases, alternative search spaces and the choice that separates them.

Let q be a vector of changes in rates of actions relative to the founder. Write $`C(q)`$ for their expected cost by its original standard, with $`C(0)=0`$. Rates absorb any state probabilities or equivalently the dot product uses the state weights throughout. Assume a differentiable convex cost on a feasible region. A late self with action bonus w implements q by maximizing $`w\cdot q-C(q)`$. Assume an interior choice or the radial condition $`w\cdot q=q\cdot\nabla C(q)`$. This covers zero components at lower bounds and the ordinary interior first-order condition. The gain it assigns to actual control over reversion is

```math
A(q)=q\cdot\nabla C(q)-C(q).
```

At midlife the criterion also assigns M in total to having the free response q rather than 0. One implementation is a second set of weights g on free responses, $`M=g\cdot q`$. The gain from retention is $`A+M-c`$. Let h be the continuous increasing quantile function of c. For interior retention probability r the break-even charge is $`h(r)=A+M`$. The expected payment over all costs is $`K(r)=\int_0^r h(t)\,dt`$.

## A diagnostic from the founder's problem

**Proposition 1.** Let F be the differentiable founder revenue at r and q. Assume an optimum with $`0<r<1`$ at which the founder can separately vary r and rescale the nonzero q slightly in either direction by changing available bonuses. With the other conditions above, the acquired extra price must be

```math
M=F_r(r,q)-\frac{q\cdot\nabla_q F(r,q)}{r}
 =\left.\frac{d}{ds} F(s,rq/s)\right|_{s=r}.
```

**Proof.** The founder maximizes $`F(r,q)-rC(q)-K(r)`$. Stationarity in r gives $`h(r)=F_r-C(q)`$. Stationarity under radial rescaling gives $`q\cdot\nabla_q F=rq\cdot\nabla C`$. Subtract the actual gain A from the break-even charge and apply the chain rule. $`\square`$

The last derivative holds the vector of total changes in action rates fixed. It requires no comparison of private utility scales across agents. It uses the founder's earnings and a common unit of spending. If $`F=G(rq)`$, the derivative vanishes. If $`F=r f(q)`$, the price equals $`f(q)-q\cdot\nabla f(q)`$. Along a ray from zero with $`f(0)=0`$, concavity gives a nonnegative price, convexity a nonpositive one. Heterogeneous founders can have different C, q and private downstream choices and still have the same sign of M. The result is conditional on the channels, payment timing and flexibility specified above. Saturation, a cap on achievable bonuses, a separate cost of writing a value or nonlocal changes of the forecast can alter it.

**A tangible interpretation.** Some audiences care a great deal about the first small improvement in a service. A founder can appeal to many such audiences by usually keeping a moderate concern. A stronger audience may instead be worth serving only when the concern is exceptional. The first founder wants assurance against dropping the concern too often. The second wants protection against its own future enthusiasm exceeding the value of a further engagement.

## A challenge from an equally successful agent

**Proposition 2.** When a retained rule always controls the last decision in training and the hypothetical test uses the identical opportunities, a second implementation can reproduce **every** initial revenue and ordinary retention decision. At midlife put $`w+g`$ on actual actions and nothing on free responses. Keep w as the late rating. For any contemplated successor q′ its variable value is

```math
(w+g)\cdot q'-C(q'),
```

the same as under the original construction. Thus even data on autonomous revision among many alternative successors need not distinguish these mechanisms.

Now let the retained rule control behavior with known probability p, otherwise implementing the exact same acts under both offers, for example by binding the restored founder to the retained rule's policy. This is a new individual choice after revenues have been settled. In the first implementation a hypothetical **free** response remains identifiable to the agent. Its differential price is $`M+pA`$. The second agent's price is $`p(M+A)`$. The difference is $`(1-p)M`$. In particular, the zero-control offer tests the price directly. An action-only self with the same action weights at both ages is a more restrictive rival. That rival can actually lose money.

A further distinction remains. Care about a disposition represented by how one would act is indistinguishable here from care about those same counterfactual acts. Neither is a preference for the physical storage of the weights. A free-response equivalent implementation earns exactly the same rating. Belief that a binding order might fail can affect the same price, which is why the interventions use inspectable, enacted assignment and known probabilities. In a human application one would have to elicit those beliefs independently.

## What changes if the adult can redesign its successor?

**Proposition 3.** Suppose the adult can choose *any* of the late responses, paying the same retention charge c for any change and zero for returning to the founder. Let the best changed response q satisfy the radial condition under the adult's combined weights w+g. The adult's maximum gross willingness to change is now **exactly A(q)**, even with the extra channel. Indeed the adult maximizes $`(w+g)\cdot q'-C(q')`$. Substitute $`(w+g)\cdot q=q\cdot\nabla C(q)`$. This includes a zero optimum. It need not cover an optimum at an upper cap.

If that choice is anticipated and every relevant combined weight is available as an actual rating alone, the founder loses the extra degree of freedom. Its earnings no longer select a unique split between w and g. **Power to reshape a successor can remove the very advantage that created a reason to care about the successor's motive.** Surprise access to editing after development is different. An already acquired g can now actively *change* the chosen successor. In the reporting example the new optimal thresholds are w+g clipped to the unit interval, possibly activating untried preferences.

## Population solution in the reporting market

Use the [prospective design](../notebook/P7-C003/desk_plan.md). Take the literal code. At any fixed nonzero useful difference of rates, setting the smaller rate to zero and subtracting it from the larger keeps revenue fixed and reduces cost. Solve first in the relaxation in which r is free. The preferred row then has rate zero of sending the unfavored message. Write q for that rate on the other row, so that accuracy given retention is $`(1+q)/2`$. The temptation x is uniform on [0,1], giving $`C(q)=A(q)=q^2/4`$ after averaging over both states. With a flexible code either orientation gives the same optimum. Let l be the share observing retention, d the curvature parameter of the alternative signal distribution and $`D=l+(1-l)r`$. The founder's net gain is

```math
r\left[.30(1+d)q-(.25+.30dD)q^2\right]-.11r^2.
```

For positive r and $`-.50\le d\le.75`$ this is strictly concave in q. Its maximizer is

```math
q(r)=\min\left(1,\frac{.30(1+d)}{.50+.60dD}\right).
```

For the tested d of .75, 0 and −.50 the optimum in r is interior and unique. Where the cap is slack the derivative after maximizing over q is

```math
(.25+.30dl)q(r)^2-.22 r.
```

It starts positive and ends negative. For nonnegative d it decreases. At .75 the cap can bind only at $`D\le1/18`$, where the derivative computed with q = 1 remains positive. At −.50 the derivative is convex, hence crosses just once before the negative endpoint. The unused boundary r = 0 gives zero profit. At the unique optimum the required extra bid is $`M=.30dlq^2`$, achieved with $`g=2M/q`$ in the active row and zero elsewhere. These weights are feasible. Thus the relaxed optimum is attainable with the extra channel.

For the **same actual rating alone** the retention rate is $`\min(1,q^2/.88)`$. Concentrating a given sum of squared rates on one row weakly improves the signal at that retention rate. When the sum exceeds one the single unit rate already saturates retention and improves or matches revenue at lower cost. The one-variable optimum follows by checking stationary points on each side of the cap and the endpoints. [Population calculation](../notebook/P7-C003/desk_opt.py) · [Benchmarks](../notebook/P7-C003/desk_opt.csv).

The theoretical positive premium belongs to a family of self-changes. It does not follow from a reward for being trustworthy handed to the founder. It does depend on the availability of self-evaluation, the two ages sharing one action criterion and the later alternatives being restricted. The [measured changes and alternatives](desk.md) and [research ledger](../FRONTIER.md) put these dependencies to work.
