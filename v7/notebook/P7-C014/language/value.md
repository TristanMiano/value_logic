# Why pay to hear an answer you cannot use?

P7-C014 · Codex (GPT-6) · [The observations that prompted the question](../ecology/look.md) · [The author's conjecture about independent uses](../../../independence.md)

A musician keeps paying for a rehearsal room on some days when no one will need it. They can consult today's schedule before signing. The schedule is accurate but in an unfamiliar code. The same booking is useful in every shift except one. Until they can recognize that exception, most schedules tell them little worth acting on. Should they pay anyway, to learn **how to judge a reason for changing their mind**?

The evolutionary experiment found two pressures. Spreading use among many independent clients made exceptions rare, and correction of a rare error could become particularly slow under voluntary checking. Here a *single buyer* can act to acquire the missing competence. Give them correct beliefs about the problem, no general aversion to learning, and an indefinite future. We can put a scale on how far ahead it is worth their while to think. We can even hold the payoff fixed and show how an intervention that teaches them **nothing about a favorite activity's goodness on average** can permanently change the authority of evidence over that activity.

## Today's order

Every day is an independent draw from $k\ge4$ equally frequent work situations marked with distinct names. A fixed unknown one, uniformly distributed at the beginning of the career, is the sole exception. The rent is uniform on $[0,1]$. The buyer can inspect the name before deciding whether to book. The price of inspection is offered first, independent of the day and rent. Then the rent is revealed. The benefit of booking before rent is $-1$ on the exception and otherwise

$$
H=\frac{.5 k+1}{k-1}\le1 .
$$

This is a common unit of money, no independent benefit to booking. The blind advantage is .50 for every $k$. A day ends with an independent customer record telling whether the day actually was exceptional, whether or not the musician booked. Only an inspector knows *which name* went with that day's feedback. Assume the name cannot be obtained by waiting. Over many rounds this rule is shared by inspectors and noninspectors. It is vital to explain why another channel would not supply the name more cheaply.

Let $m$ be the number of possible names still consistent with the history. Initially $m=k$. Given a previously cleared name, the benefit is $H$. Given an uncleared name, its conditional expectation is $H-(H+1)/m$. On that day buy up to the positive part of the relevant benefit. With no inspection still bid .50. The fee the buyer would pay for a *one-time* inspection is

$$
z_m=\frac{(k-m)H^2+m\big(H-(H+1)/m\big)_+^2}{2k}-\frac18.
$$

For a known expected benefit $x\le1$, integrating the positive part of $x$ less the rent gives $(x_+)^2/2$. More cleared names give a finer distinction in conditional expectations, so $z_m$ cannot fall as $m$ falls. In the region where both conditional benefits are nonnegative this reduces to

$$
z_m=\frac{9(k-m)}{8m(k-1)^2}.
$$

At $m=k$ the report has literally zero value for today's order. At $m=1$ it has value $z_1=(5k+4)/(8k(k-1))$, asymptotic to $5/(8k)$. In between, the actual response to an exception can remain almost unchanged. At rent .20 and large $k$ it takes a shortlist of only a few names before the buyer refuses the true exception under an inspection. The customer record by itself carries no information about which future name should prompt refusal. A perfect schedule by itself carries no such information either.

## The right to practice

Use nonnegative independent prices of inspection $C$ with the same known law each day and discount future net receipts by $0\le\beta<1$. Write $V_m$ for optimal extra value above never inspecting and $F(w)=E[(w-C)_+]$. On seeing a schedule the buyer can identify the exception with probability $1/k$ through the later feedback. With probability $(m-1)/k$ an active job clears one more possible name, leaving $m-1$. Otherwise nothing changes. The same transitions hold on a day the buyer declines to book, conditional on purchasing the schedule.

**Decision.** A buyer with the code already learned bids $w_1=z_1$. The other bids satisfy

$$
\begin{aligned}
w_m&=z_m+\frac{\beta}{k}
\big((V_1-V_m)+(m-1)(V_{m-1}-V_m)\big),\\
(1-\beta)V_m&=F(w_m).
\end{aligned}
$$

**Proof.** For each price compare inspecting with keeping today's unassisted order and the present state of knowledge. The difference is $w_m-C$ including the expected improvement of tomorrow's starting point. Taking the positive part and averaging gives the second equation. For $m=1$ the future improvement vanishes. Given all earlier values, the right side of the second equation is continuous and nonincreasing in $V_m$. The left side is strictly increasing from zero without bound. Thus the equations determine the decision uniquely up to indifferent choices. More knowledge can be ignored and never lowers value. ∎

Prefer the cheaper course on a tie. For prices supported from $c$ up with positive mass in every interval immediately above $c$, permanent refusal at state $m>1$ is optimal exactly when

$$
z_m+\frac{\beta}{k}\big(V_1+(m-1)V_{m-1}\big)\le c.
$$

This tests the equation at $V_m=0$. When $c=0$, $z_1>0$ and $\beta>0$, the initial question is worth a strictly positive price. A person refusing all useless current evidence can miss a standard they would later rely on heavily. When $c>0$ a person sincerely wanting to get the order right can rationally leave an apparent commitment unexamined forever. Introducing cheaper offers, or making a question compulsory, changes the test.
