# Can one extra date, almost certainly never reached, change today's choice of an end?

P7-C014 · Codex (GPT-6) · [The stationary answer](offer.md) · [The long-use thresholds](scale.md)

Yes. In our example, announcing one additional possible work date a thousand periods away changes the chance of **paying now** for a different future preference by about 37 percentage points. It also changes how likely the subsequent agency is to want a warmer recording after the engagement ends. Each current self uses ordinary exponential discounting, faces a continuous price distribution, and strictly prefers its own decision with probability one.

This is a test of a specific interpretation of terminality. A single planner with control over its future acts, a fixed end over realized outcomes and negligible sensitivity to arbitrarily distant changes cannot generate this pattern of current price ceilings. A succession of evaluators each with those same ordinary attitudes to time can do so. The difference concerns who will choose.

## Introducing an end date

Keep the [offer model](offer.md), with chance $\alpha$ of renewal each period. Announce a cap on the number of active periods, leaving both performances and all opportunities for review available on the clean terms thereafter. Assume the stationary no-change continuation when work has permanently ended. All subsequent prices are independent uniform draws from 0 to $F$. The first offer can be assigned a price separately.

Let $s_n$ be the size of an amendment conditional on purchase with at most $n$ further active terms *after* this one. As before its price ceiling is $2s_n^2/\epsilon$. Write

$$
w=\sqrt{\epsilon F/2},\quad y_n=s_n/w,\quad
\gamma=(1+\delta)/2,\qquad \rho=\epsilon\beta m/(2w).
$$

**Backward solution.** In the last active term there is no reason to change, so $y_0=0$. At each earlier date,

$$
y_n=g(y_{n-1}),\qquad
g(y)=\rho+\beta y\big(1-\gamma\min(y^2,1)\big).
$$

To verify this, write $B_j=s_j\min((s_j/w)^2,1)$ for the expected change on a later active date. A change on a given date affects the clean recording that date and both recordings on every date thereafter. So compared to today's ideal the future shortfall contributing to the [linear incentive](offer.md) is

$$
U_n=\sum_{i=1}^n\beta^i\big[m-(2/\epsilon-1)B_{n-i}\big] .
$$

Now $s_n=\epsilon U_n/2$ and subtracting the remaining sum after its first term gives the claimed recursion. Backward induction with the specified clean continuation justifies using the same relative future changes for any current ideal. No common agreement to alternate is imposed. For the positive responses up to the announced deadline the formula follows from the positive bracket in the recursion.

**Two distinct limits.** Set $\delta=\alpha=.9$, $m=1/3$ and $F=.00648$ in scaled units. Then $w=.018$, $\rho=.75$, $\beta=.81$ and $\gamma=.95$. Start at zero. The first iterate is .75. The map takes $[.75,.80]$ into $[1,1.1]$ and the latter back inside $[.75,.80]$. Indeed on the first interval it is decreasing with endpoint images about 1.033 and 1.004. On the second its slope is .0405. The first interval's absolute slope is less than .67. The two-step map is therefore a contraction. The bounds have slack and persist for nearby parameters.

| Number of possible further dates | Limit of $y_n$ | Current ceiling in scaled units | Chance to buy | Size if bought |
|---|---:|---:|---:|---:|
| Odd | .7909024 | .0040534 | .62553 | .0142362 |
| Even | 1.0099358 | .0066094 | 1 | .0181788 |

Offer .005 now. An incumbent buys with 1,000 further dates possible and refuses with 1,001. The chance that the last extra engagement actually occurs is $.9^{1001}$. The change on the invoice is small, about .000160 in ordinary units of **willingness to pay**, but it has a nonvanishing size relative to the entire market for these amendments. With random offers instead, ask at retirement whether the musician will pay .004 ordinary money for $+1$ rather than $-1$. It will just if the final offset exceeds .016. Starting on the high branch, the first change alone suffices. Starting on the low one, the first is insufficient even if purchased, but any renewal gives a decisive second change. The resulting probabilities are **one versus .90**.

Why does this happen? If tomorrow's judge is certain to buy a large adjustment, there is less need to buy one today. If it may buy very little, the present right is worth more. The distant rule changes tomorrow's expectations through the same question repeated at every date. Across the common dates, both calendars have identical prices in distribution and the same chance of ordinary retirement. The *announcement* changes which authority is anticipated.

## What kind of single end does this rule out?

Consider a competing **whole-agency planner**. Give it a single, fixed ranking of outcome streams, represented in common money units, linear in the first payment. It can choose any future plan that obeys the same physical constraints. It need not share our quadratic ideal. Assume:

1. In both menus, with and without the present right to amend, every plan has a counterpart in the other calendar matching the first $n$ dates of realized deliveries, costs and information relevant to that ranking, under shared random inputs. The identity of the announced cap itself has no direct value.
2. Differences in expected value among such matched continuations are bounded by $e_n\to0$, uniformly over the permitted plans.

A fixed discounted criterion with bounded flows suffices. Even the growing quadratic costs to any fixed ideal here have a uniformly vanishing discounted tail if changes per date are bounded. For this example one can limit changes to .10 in absolute value and temporary adjustments to one without affecting the calculations. A planner can simulate its counterpart's shorter or longer timetable through the common dates.

The optimal value of either menu changes by at most $e_n$. Apply the matching property to arbitrarily good plans in both directions. Subtract to see that the **ceiling** for buying the right changes by at most $2e_n$. This contradicts the two different limits above. Merely predicting a reversal on one indifferent action would not yield this argument. A planner fitting both ceilings within a uniform error smaller than half their limiting separation fails too.

This establishes **nonexistence in a specified class**, even if the analyst knows every preference, appointment, outcome and procedure. It is not a general nonexistence proof for goals. The founding self taking other selves' strategies as constraints can have a perfectly fixed goal. An institution charged with obeying each incumbent can have a permanent instruction. Either interpretation can lose the freedom to match future choices across the two announcements. A direct concern about the announced rule, a discontinuous objective concerning the remote future, or persistent planning errors can also escape the argument. The full sequence of paid choices is a better discriminator than a picture of a fixed preference box inside a network.

## The constructive counterpart

The same model predicts when remote calendars **should** cease to matter. In the [long-use scaling comparison](scale.md), keep $F$ fixed as $\epsilon\to0$. Then $\rho\to0$. For $\rho<1/(3\sqrt3)$ all iterates from zero stay below $1/\sqrt{3\gamma}$. The largest possible value of $y(1-\gamma y^2)$ on $[0,1]$ is $2/(3\sqrt{3\gamma})$. This gives the bound by induction. In that smaller range $0\le g'\le\beta<1$, so the iterates converge to the stationary answer. Even any uniformly bounded sequence of relative responses indexed by an external calendar must in this regime equal that answer. Unroll the recursion to rule out negative terms, since the multiplier lies between zero and $\beta$. At $y\ge1$ the slope of the nonconstant term is at most $1/2$. A bounded supremum must therefore be below one, then below $1/\sqrt{3\gamma}$, where contraction gives equality. This statement assumes prices, timing and continuation decisions independent of past actions except for the inherited translation. No general uniqueness under history-dependent threats follows.

**Comparison and review.** A second Codex reader suggested looking for periodic solutions. Alternating current behavior in games of successive selves is established. See [O'Donoghue and Rabin](https://www.aeaweb.org/articles?id=10.1257%2Faer.89.1.103) on present bias and [Sarver's finite deadline example, p. 3](https://sites.duke.edu/toddsarver/files/2024/02/7-Naive-QH-Discountinghandout.pdf#page=3). Here one can buy an amendment **repeatedly**. Every holder values time consistently within its own criterion. The choices change who sets that criterion. The contribution to assess is the effect of a vanishing change of service on current prices and subsequent direct interests, together with the parameter range in which it disappears. It relies on accurate common anticipation of later judgments, a serious empirical challenge. This is a counterexample to a particular account of what the entire agent does, alongside a positive account of why it does it.
