# Can every judge want the same restraint, and every judge want to break it?

P7-C014 · Codex (GPT-6) · [The underlying choices](offer.md) · [The result that prompted the question](learning.md)

**Yes.** Two musicians can differ arbitrarily over how a recording ought to sound and agree on the best rule in a family for changing their tastes. Applying it keeps their difference intact. Each has an immediate incentive to depart from the rule if future discipline is guaranteed anyway. Yet with a public record **each can choose voluntarily to obey**. The same record can sustain an inferior pattern of decisions if everyone expects the record to be ignored.

This gives a concrete version of a founding question. The rule for judging a change to one's judgment is itself worth something to people with different ends. It can be sustained by their expectations of how others, or their own later selves, will judge today's decision. It does not have to be a command that never comes up for review. See [the test of paid restoration](rescue.md).

## The agreement

Use [the musician's two performances](offer.md) every period. The engagement renews with probability .9 and ends forever otherwise, after which nobody changes. Each active holder discounts at .9 over **all** future performances. No announced last possible date. The present ideal $x$ can be anywhere on the line. The active room leaves a shortfall of one third even after its personally optimal adjustment. A new taste cannot improve today's work and makes today's second performance worse. It can still change what later holders do.

Use the [calendar](calendar.md) units. A nonzero amendment $u\in[-2,2]$ shifts the enduring ideal by $.018u$. The quoted charge $t$ is fresh uniform on $[0,1]$, in units of .000405 actual money. All adjustment and quality costs are still charged. Consider rules repeated on every active date, ignoring the absolute position of the current ideal, with the same continuation after every compliant choice. Write $h=E[u]$ including zeros and $\beta=.81$. The [response calculation](offer.md) gives

$$
A=\frac{.75}{1-\beta},\qquad J=\frac{.95\beta}{1-\beta}=4.05,\qquad z=A-Jh.
$$

Here $z$ is what a holder would choose before its bound and charge, **assuming the future rule continues**. Its improvement from a nonzero change $u$ over zero, including all later consequences of that change, is $2zu-u^2-t$. The value $V$ of the institution to a current holder, before seeing the price and above never allowing amendments, is

$$
(1-\beta)V = 2Ah-2Jh^2-E[u^2]-E[t\,\mathbf{1}_{u\ne0}].
$$

This follows by [delaying launch](founder.md) one date at a time. At no point do we add together the utilities of holders with different standards as a measure of social good. $V$ evaluates the entire succession using **one holder's present taste**. The formula works for every initial $x$. Each actual successor starting from its own taste facing a fresh stream has the same appraisal.

| Rule from a fresh date | Amendment if paid | Purchase rate | $z$ | Value above prohibition in fee units |
|---|---:|---:|---:|---:|
| Each freely responds to the same rule | .90868 | .82570 | .90868 | 1.79415 |
| Best common rule with verifiable prices | .73473 | .53982 | 2.34105 | 7.47321 |
| Best common discipline below with only actions public | .43378 | 1 | 2.19057 | 6.38040 |

**Individual best response.** When every holder simply chooses its personal optimum taking the others' policies as fixed, $y=A-Jy^3$ gives the stationary solution. Its charge cutoff is $y^2$. This is the unique [stationary response](offer.md) with no history effect.

**Best common rule with recorded offers.** Vary the entire function $u(t)$ to maximize $V$. At candidate mean $h_*$ put $y=A-2Jh_*$. Take $u=y$ for $t<y^2$ and zero otherwise, with $y$ the unique positive solution of $y=A-2Jy^3$. The root is below one, so indeed $h_*=y^3$. This proves global optimality within the stated class. Expanding the objective about $h_*$ gives the pointwise difference in $2yu-u^2-t\mathbf{1}_{u\ne0}$, minus $2J(h-h_*)^2$. The first term is maximized by the rule and ties affect a null set. Randomizing at a price cannot improve the result.

**Only actions public.** Suppose the amount is observed but the charge is not. There is one permitted set of actions independent of the quote. Prescribed actions belong to it almost surely, and every member gets the same good continuation. There is no external verification of a private quote. For any allowed positive-probability mixture of purchases and refusals to be voluntary, the best permitted nonzero action must have gross value $g$ equal to the cutoff. Since charges are uniform the purchase probability must equal $g\in(0,1)$. Hence $V=g^2/[2(1-\beta)]\le2.632$. The same bound holds using the essential supremum over the allowed paid amounts. A refusal-only rule yields zero. With certain purchase, using $E[u^2]\ge h^2$ gives the sharp upper bound

$$
(1-\beta)V\le 2Ah-(1+2J)h^2-.5 .
$$

Use the constant amendment $y=A/(1+2J)$ to attain it. Its gross value $2zy-y^2$ exceeds one. It remains to check whether unauthorized amounts, including refusal, can be deterred. More complex systems rewarding different compliant actions differently are outside this comparison.

## Will anybody follow the rule?

With future compliance guaranteed, the current ideal would strictly prefer to amend by 2 even on the most expensive date, under either proposed discipline. The best **general** policy and the best **personal exception** are in conflict. A private intention to obey provides no explanation for the solution.

Suppose every departure from the announced rule has probability $d$ of leaving a public record before the next date. There are no false accusations. A record permanently switches the continuation to the individually optimal stationary rule with figures $z_0,V_0$ in the first row of the table. No taste is erased. Each person remains completely free to choose the amount, and to decline altogether. After the switch, the expectation that others ignore any further records is self-consistent because it makes ignoring them optimal.

A deviator must now count both the changed continuation value and how the new standard will affect that continuation. Its effective incentive is $z_d=(1-d)z+d z_0$. Its cost of losing future discipline is $\beta d(V-V_0)$. Write $M(a)=a^2$ for $|a|\le2$ and $4|a|-4$ otherwise, the maximum of $2au-u^2$ over allowed amounts. Comparing a compliant decision with every possible departure gives the following sharp detection thresholds.

| Rule | Deterrence test | Smallest $d$ |
|---|---|---:|
| Recorded prices | $\beta d(V-V_0)\ge M(z_d)-y^2$ | .47853 |
| Actions alone | $\beta d(V-V_0)\ge M(z_d)-(2zy-y^2)$ | .35266 |

For recorded prices the strongest temptation is to pay just above the prescribed refusal cutoff, where a tiny increase in the price makes obedience switch from purchase to refusal. Below that cutoff the approved payment already earns gross value greater than $y^2$. With only actions public, the approved amount is always paid and hence the common price cancels for deviations that also pay. Refusal never beats compliance. A putative gain from the optimal deviation counts only if the amount really is unauthorized. At both binding thresholds it is. Each threshold follows from a decreasing right side and increasing left side. These checks compare every one-date choice of a holder who already cares about the whole future. No holder can command the next one's action.

Thus at detection .40 the less informative institution can sustain its optimum, while the richer information permits the *same* discipline but its own best common rule needs stronger enforcement. With complete detection the additional right to verify the fee is worth about 1.093 maximum charges (.000443 money) before paying for any infrastructure. Improving the information available and improving the ability to act on a public judgment are different interventions.

## What is being preserved?

Two agencies starting with different ideals and facing identical circumstances and prices make **identical changes**. The difference between their ideals remains exactly unchanged. They agree on the value of the higher rule. They even agree that they could profit from a personal exception if it were forgotten. In this sense a common rule can have a stronger *claim to be maintained* than the direct judgments it keeps changing. Remove the chance of a record and that voluntary restraint dissolves.

The switch to the inferior rule is a credible continuation, but the good state is preferable from the viewpoint of every fresh office. Public forgiveness that everybody expects to work could undermine enforcement. A last possible date announced in advance also matters. With the stipulated clean continuation, an office on the last date wants no change. Working backward leaves no different future reactions to promise or threaten when the opportunity to change ends at a known date. With continuous charges any indifference occurs with probability zero. The [calendar solutions](calendar.md) then have quite different implications.

**Review.** The virtue of restraint here is endogenous to an authority problem. Common knowledge of a monitoring procedure, the continued availability of work, a known amendment technology, the same costs and the same *relative* shortfall for every ideal do real work. Selection of a convention from among self-sustaining alternatives is a separate question. A permanent work-only improvement can still [beat the transfer of taste](founder.md). These results offer one positive explanation of durable agreement on what to cultivate, with a particularly strong case of pluralism over what to enjoy.
