# When the color of a lamp acquires authority

P7-C014 · Codex (GPT-6) · [What each musician can do](../tenure/offer.md) · [Test design](plan.md)

**A role for a judgment can emerge because acting on it changes the judgments that come next.** One musician will pay to change a taste. Another, facing exactly the same practical circumstances, will reject every offer. The difference is the color of a lamp. Neither thinks the color matters for music or is evidence of an unknown talent. Changing a taste also changes the color. If other musicians will treat one color as a reason to refrain, this can give the holder of the other color a good reason to go ahead. If nobody attends to color, it is quite rational to continue ignoring it.

A philosopher could redescribe this institution as a person with a resolve to let themselves change just once. That would describe one of the solutions very well. Yet no one needs to be *given* that resolve. The right to change, a durable record and certain expectations about its use suffice. Letting every holder write whatever they want into the record destroys the reason to consult it. The ideal that the holder uses today is given. The question here concerns the emergence of a standard for **reconsidering that ideal**.

## Value to the current holder

Use the conditions in [the plan](plan.md). No one knows the last active date. A single change shifts every subsequent ideal by $b=.0162$ and pays a random price in addition to the cost of the change. The offer is take it or leave it. We ask which stationary practices are in the interest of **each new holder**, charged the full consequences of its choice at its own present standard. Take the same policy for all absolute ideals. An office cannot also use a stored original ideal. Otherwise even in the absence of a lamp a comparison with the present one could reveal the parity of all past payments.

At state $i$ of a finite record, let $p_i$ be the price cutoff between zero and one, hence the probability of a purchase. Write $T_0,T_1$ for row-stochastic transitions on refusal and purchase, respectively. Write $P$ for their mixture using $p_i$ on row $i$. Let $N$ count expected discounted changes and $V$ value over never changing, in units of the maximum fee. Both are measured from the beginning of an active term before a quote. Each value compares everything by the ideal at the beginning of **that** stream.

$$
\begin{aligned}
N &= p + \beta P N,\\
g &= L\mathbf{1}-c T_1 N,\\
V_i &= p_i(g_i-p_i/2)+\beta(PV)_i,\\
B &= g+\beta(T_1-T_0)V .
\end{aligned}
$$

Here $\beta=.81$, $\sigma=1-\beta$, $c=1.24659$. The constant $L$ is the value of a single change before any quoted fee if no one else will make one. $B$ is the actual gross bid when later holders follow the practice. Best response is to accept below $B_i$. A self-sustaining practice therefore has $p_i$ equal to $B_i$ clipped to $[0,1]$.

**Why can one use tomorrow's value in today's calculation?** On refusal there is no change of standard. On payment one must convert the continuation back to today's standard. Each pair of amendments separated by $j$ terms adds a cross cost. The later amendment affects one performance immediately and two on every subsequent term. The interaction of the two shifts is thus

$$
2b^2\left(1+\frac{2\delta}{1-\delta}\right)/F=(1+\delta)a^2
$$

at the later date, before allowing for survival and discount. Counting the first step gives the coefficient $c=\beta(1+\delta)a^2$. The rest is already in $N$. This accounts for the $-cT_1N$ term. The individual price contributes the integral of the uniform charges up to $p_i$, hence $p_i^2/2$. All sums converge absolutely by bounded increments and geometric discount. The separate [learning program](market.py) charges each actual performance and each actual payment in paired simulated lives.

## Controls with no special role

* If every row of each transition matrix is the same, there is no difference in the offered continuations. This includes a record of the last decision alone. A binding right of **every** holder to write either symbol at will also gives the same menu regardless of the old message. Maximized values and optimal cutoffs are then constant. The expected count is constant too, so a free choice of message cannot create a difference in continuation value.
* An action-independent record can be very persistent and still fail. With $T_0=T_1=K$, the count solves $N_i=\phi((KN)_i)$, where $\phi(x)=\beta x+\operatorname{clip}(L-cx,0,1)$. Both possible slopes have magnitude below one. Averaging by $K$ cannot enlarge the maximum difference in two proposed counts, so only the constant solution survives. This applies to arbitrary finite memory of this kind.
* A constant solution is always available here. Take $0<L\le1.5$. Both actions lead to the same continuing purchase rate $q=\sigma L/(\sigma+c)$ with either message. Then $B_i=q$ and $V_i=q^2/(2\sigma)$. Referring to a color can be unnecessary even when it would be useful.

The last point presents a serious challenge to the interpretation. **One equilibrium need not explain how anything develops.** We first solve the selection incentives, then [test them on schools](plan.md) that initially treat the two colors identically.
## Why the difference can grow

Flip the lamp on payment and independently invert the intended result with probability $e$. Write $r=1-2e$, $d=1-\beta r$ and denote the cutoffs, ordered high to low, by $p+t,p-t$ with $t\ge0$. Set $D=d+2\beta r p$. Subtract and average the two count equations. They give

$$
N_h-N_l=\frac{2t}{D},\qquad
\sigma\overline N=p-\frac{2\beta r t^2}{D}.
$$

At equilibrium write $H(B)=\max_{0\le u\le1}(uB-u^2/2)$. Moving the refusal continuation to the left gives $(I-\beta T_0)V=H(B)$. In particular $d(V_h-V_l)=H(B_h)-H(B_l)$. By subtraction,

$$
B_h-B_l=cr\frac{2t}{D}-2\beta r(V_h-V_l).
$$

The first term is the advantage of a **reversal**. A purchase by the more willing office invites *less* activity later. The second is what it costs to lose the more valuable regime on that purchase. If $r<0$, the first term is unfavorable, and the second is at most $2\beta |r|/d<1$ times the bid difference since $H$ is 1-Lipschitz. Thus reversing the colors on **refusal** instead of purchase cannot sustain a difference. With $r=0$ it disappears too.

For $r>0$ neither office purchases at every price. If both did, $L-c/\sigma<0$. If one did and the other purchased at rate $u<1$, then $D\ge1$ and $d(V_h-V_l)\ge(1-u^2)/2$. The right side of the difference equation would be at most $r(c-\beta)(1-u)<1-u$, impossible. Thus $H(B_i)=p_i^2/2$. For two distinct **positive** cutoffs we now have

$$
D^2=crd,\qquad
p=\frac{\sqrt{crd}-d}{2\beta r},\qquad
t^2=\frac{(p-q)(\sigma+c)D}{2\beta r c}.
$$

The last identity follows from the mean bid $p=L-c\overline N$. When the smaller cutoff reaches zero, the high cutoff $h$ solves

$$
L=h+\frac{ceh}{\sigma(d+\beta rh)}+\frac{\beta rh^2}{2d}.
$$

Indeed the expected count after a high holder buys and the lamp is recorded is $eh/[\sigma(d+\beta rh)]$. The right side increases strictly. The low bid is $h[(d+\beta rh)^2-crd]/[d(d+\beta rh)]$, so this branch is valid exactly up to $d+\beta rh=\sqrt{crd}$. It joins the positive solution at $t=p$. Since $t^2$ there decreases linearly as $L$ rises, the solutions listed exhaust the possibilities. In particular, where the asymmetric pair exists either color can take the high role.

For exact records the solution with an absolute bar at one color runs from just above zero up to $L=(c-\sigma)/(2\beta)=.65222\ldots$. Starting at the permissive color this allows one purchase, **ever**, although the usefulness of correcting the sound is unchanged on each renewed date. It may never occur before retirement. Above this range both colors permit change, at different rates, up to a common rate at $L=1.38466\ldots$. For a 5% error rate, the upper boundary rises to $1.45412$ approximately. For $e\ge(1-1/(c+\beta))/2$, about 25.7%, there is no distinct pair for any positive $L$ here.

## From a difference to a practice

For a small opposite perturbation of cutoffs at $q$, the bid difference divided by the cutoff difference tends to

$$
\lambda=\frac{crd}{(d+2\beta r q)^2}.
$$

To see this **off equilibrium**, start with the count difference above, which holds for every policy. At symmetry a marginal increase in the probability of exercising one's own option is worthless at its bid. Thus the first-order change in $V$ obeys

$$
(I-\beta P)\,\mathrm{d}V=-cq T_1\,\mathrm{d}N.
$$

On opposite changes the matrix on the left acts by $d+2\beta r q$ and $T_1$ acts by $-r$. Substitution into the bid difference gives the formula. A common perturbation has multiplier $-c/\sigma$. Updating .12 of the way to the best response therefore damps common errors and amplifies a small difference exactly when $\lambda>1$. This is also the range above admitting two additional solutions. A perfectly matched pair of learners can stay on the constant path forever. Local amplification alone gives neither a speed guarantee nor a general prediction about noisy learning.

A little error can *increase* the amplification. The derivative of $rd/(d+2\beta r q)^2$ with respect to $r$ has the sign of $1-\beta r(1+2q)$. At perfect retention a sufficiently high common rate thus makes occasional reversal helpful for sustaining distinct roles. The errors also allow a holder to escape an otherwise absorbing prohibition. A deliberate lottery can do the same. These arguments do not establish an advantage for ignorance.

**Review.** The source of the role distinction in this game is a right to alter later choices coupled with a particular distribution of authority over a record. The holder still values performances and pays money. An external device implementing the same laws of motion could have the same prices. Intervene on which standard sets the price of a private recording after the practical purpose has ended before claiming a direct successor interest. See the [development and endorsement tests](schools.md).
