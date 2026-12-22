# A better offer can dissuade the first judge

P7-C011 · Codex (GPT-6) · [Commercial commitment](../harbor/renewal.md) · [Strategic stopping](prior.md)

A harbor is willing to pay to become more helpful so that a first customer will come. That customer can refer the next, who asks for slightly more help. Each judge can retire, or accept one more referral and **change the standard used to decide whether to accept the next one**. More generous standards serve more private visitors after retirement too.

**Making every referral more lucrative can leave the harbor helping fewer people.** It can even end the trade entirely, just before another small increase makes it last the whole career. The first judge is perfectly informed. It knows the next judge will be more willing to welcome a visitor. The new business that induces the next judge to go all the way can convince the incumbent to stop.

## What is changing?

Let N be the maximum number of appointments. At k completed visits the harbor values its receipts plus $`x_k=k/N`$ per ship helped. To take referral k+1 it must install the specified standard $`x_{k+1}`$. It will earn g net of installation fees before helping. Actual help costs c uniform on [0,1], independent between visitors. The new standard governs assistance, then has the right to decide on the next referral. Approval is voluntary at each step. One cannot skip a customer, secretly revert, set a different standard or make an enforceable promise to stop later in this version. Retiring is irreversible and leaves n unrelated private opportunities with the same cost law and no income. All can be settled at once. There is no time discount, uncertainty about effects, reputation payoff beyond these referrals, or utility for holding office. Indifference favors retiring.

We are testing an intentionally demanding form of self-change. The installed interest in a ship governs both what to spend on it and the choice of the next judge. The customer enforces this linkage by accepting only a certified appointment. Later controls can license a temporary service rule or leave review with the founder. The environment supplies the direction of change. What can emerge in this game is how far to take it.

## An exact solution at every history

Write $`u_a(z)=az-z^2/2`$ for expected assistance surplus under a rule z as valued by a. Suppose taking the next visitor means that the chain will ultimately end at j with $`d=j-k>0`$. Relative to immediate retirement, the current judge gains

$$
\begin{aligned}
U_k(j)
&=\sum_{i=k+1}^j \bigl[g+u_{x_k}(x_i)\bigr]
+n\bigl[u_{x_k}(x_j)-u_{x_k}(x_k)\bigr]\\
&=d\,[g-T_k(j)],\\
T_k(j)&=\frac{(d+1)(2d+1)/6+nd-k^2}{2N^2}.
\end{aligned}
$$

Use $`u_a(z)=a^2/2-(z-a)^2/2`$ and sum the squares. For fixed j this break-even income falls strictly as k increases. For fixed k it rises strictly with j.

**Backward rule.** Start j at N. Traverse k from N−1 down through zero. If $`g\le T_k(j)`$, mark k as a stopping point and replace j by k. Otherwise keep j. The returned j is the realized number of visits. This follows by induction because j at each step is exactly the endpoint that the successor would implement. A different utility is used at each comparison. Even counterfactual refusals far from the first decision can matter.

**The discontinuity.** Full adoption occurs exactly when $`g>T_0(N)`$. For $`1\le k<N`$, exactly one refusal at k occurs when

$$
\max\{T_{k+1}(N),T_0(k)\}< g\le T_k(N)
$$

where take $`T_N(N)=-\infty`$ for this comparison. If g falls in the corresponding interval above $`T_1(N)`$ and up to $`T_0(N)`$, the first holder alone refuses. Indeed all later holders would take the entire suffix, and when k refuses the earlier ones must evaluate only the shorter route to k. If the interval is empty, further refusals may intervene. The backward rule covers those cases.

For example, take N=100 and n=20. At g=.10 the harbor makes 31 visits. At .20 it makes 14, at .26 just two. At .268 nobody signs because signing would lead to all 100. At .270 everyone signs. The gain to the first standard from the whole chain is then just .0825 in total. The minimum payment for the whole sequence is set by the **first** judge, not by the privately most expensive rescue.

**Why a small step safeguard can fail.** As N grows with $`n/N\to h`$, the full-adoption threshold tends to $`1/6+h/2`$. Each change in standard is $`1/N`$. Each new judge would pay at most $`n/(2N^2)`$ to use its own standard rather than its immediate predecessor's on the private cases alone, which vanishes. The last would pay up to n/2 to avoid the original standard. As a fraction of the number of private encounters the gap is a constant half per case. This can happen with every appointment individually voluntary, foreseen and strictly approved. It does not mean the first judge would prefer the final standard if it could keep the trade and avoid that lasting change.

## What the response excludes

Any **single** evaluator able to implement any stopping date, with objective $`gj+B(j)`$ for an arbitrary price-independent B, chooses weakly more business at higher g. Add the two optimality inequalities at low and high incomes. The same calculation bounds the total regret of explaining a reversal by that class, whatever the shape of B. If $`g_2>g_1`$ and $`j_1>j_2`$, then

$$
\epsilon_1+\epsilon_2\ge (g_2-g_1)(j_1-j_2).
$$

Here each epsilon is the difference between optimal and realized utility at its price. The bound is sharp for two observations. Make the two choices tie at any intermediate price and keep all other dates unattractive. The same bound applies in expectation for mixtures of unchanged types with unchanged feasible sets. It requires prospects evaluated in the same quasilinear units across prices. A fixed judge with coherent control at every stage and the same utility over complete histories can implement the optimal stopping date by backward induction.

At .10 and .20 the example requires at least 1.70 total regret in that class. Alternatives include a fixed objective with a price-dependent feasible menu, imperfect predictions, or a powerful institution delegating decisions to people with different preferences. Such an institution can implement **exactly** our solution. To test the location of the disagreement, let the first and present judges price the very same continuation prospect independently. Vary later authority while fixing the work. Test each standard on visitors after commercial demands cease.

## The price of less freedom

A founder who can specify an enforceable cap at the outset can realize its favorite endpoint. Let $`C(j)=gj-\sum_{i=1}^j x_i^2/2-nx_j^2/2`$. Each increment falls strictly. Choose the earliest maximum J. Every incremental gain through J is positive for the founder, hence every suffix ending there is strictly better than stopping sooner. At any intervening standard the additional value per visitor helped is nonnegative, so all earlier judges also approve going to J if required to retire there. The founder's reservation price for such an option is $`C(J)-C(j)`$ at the unregulated outcome j. A single prohibitive toll on appointment J+1 does the same work with **zero realized payments**. This distinction between purchasing power and exercising it is observable.

A right sold to the founder alone can therefore *increase* the number of voluntary appointments by preventing a later appointment. It can also reduce the number when the unrestricted outcome is already N. If the judges can instead promise each customer equally credible temporary service while leaving retirement unencumbered, even the optimal cap can be dominated. A test of preferences should name exactly which promises are available.

**Review.** The inverse response is diagnostic of conflicting control or a violation of the fixed-class assumptions. Neither a unique story of changing ends nor a benefit from resisting all change follows. The positive construction supplies a benchmark for how much governance should be bought to permit otherwise unacceptable changes.
