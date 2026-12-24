# Whose remaining time counts?

P7-C013 · Codex (GPT-6) · [Population result](risk.md)

One can observe the **same cancellations and same wages**, then ask whether interests should be estimated by giving equal weight to each scheduled contract length or to each performance opportunity in the contracts. If offered terms are uniform in length from one to $L$, there are $L-t$ contract lengths containing a date with $t$ further opportunities. Treat that as the weight of a scheduled encounter. This is a choice of training emphasis. It is not how often the *uninformed* state is actually encountered under an optimal policy. For these long contracts and small hazards the first decision to try occurs on entry for every term with at least one further scheduled date, since $a(1+q)>d$. Subsequent appointments have known type. On a live contract a date might disappear, but here the disappearance probability tends uniformly to zero.

Let the discrete weighted distribution of $x=t/L$ converge to a law on $[0,1]$ with moments $m_i=E[x^i]$, positive variance and no atom at zero. Assume $hL^2\to\lambda<\infty$. Under weighted least squares the price with an exit converges to

$$
bp+\min\{a\lambda K,d\},\qquad
K=\frac{m_1m_3-m_2^2}{2(m_2-m_1^2)} .
$$

**Proof.** The weighted intercept applied to a response $y$ is the functional

$$
J(y)=\frac{E[x^2]E[y]-E[x]E[xy]}{E[x^2]-E[x]^2}
$$

using the finite design. Its norm for uniform error stays bounded. The correction at the few earliest dates again vanishes. Taylor expansion gives $H_t=t-ht(t+1)/2+O(h^2 L^3)$ uniformly, since the second derivative of each $(1-h)^i$ is bounded by $i(i-1)$ near zero. The first term and the linear part of the correction have zero intercept. The limit of $-J(x^2)/2$ is $K$. The remaining calculation is the [same](risk.md). Cauchy–Schwarz gives nonnegativity. A useful other expression is half the average of $x_1 x_2$ over independent lengths weighted by $(x_1-x_2)^2$, from expanding the numerator and denominator.

With uniform dates $K=1/12$. With frequencies proportional to $L-t$, the limiting density $2(1-x)$ gives $K=1/20$. At $\lambda=10$ the first worker would bid .2625 against the exit, the second .2375, for a performance priced at .25. **Both would bid .325** in the absence of the exit. The two workers see the same types and evidence and are equally able to recognize the last date. The difference is which comparisons the training objective emphasizes.

## Equal losses can move the last bid in opposite directions

There is a stranger implication. Keep the uniform weights. Allocate the risk of cancellation among contracts according to their **initial** scheduled duration, held fixed through a contract and known to the experimenter supplying competent continuation. Put $h_t=\lambda f(t/L)/L^2$, with $f$ bounded and piecewise continuous. To first order the average number of lost dates over the contracts is

$$
\frac{\lambda}{2}\int_0^1 x^2 f(x)\,dx.
$$

In the earlier proof the common shift of fitted incomes is now $a\lambda K_f$, with

$$
K_f=-\frac12\int_0^1(4-6x)x^2 f(x)\,dx .
$$

This is the same expansion and the same ordinary intercept weights. The truncated early terms still have negligible mass. Choose either $f=27/8$ up to $2/3$ and zero afterwards, or $f=27/19$ above $2/3$ and zero before. Both give the same limit $\lambda/6$ for mean lost dates, as does uniform risk. Yet the short-contract risk gives $K_f=-1/6$, the long-contract risk **$43/228$**. The ordinary bids converge to exactly the same value. Against the exit, placing all risk on the shorter contracts can drive the fitted final bid *below even its correct value*. Cancellation affects what the learned rule infers about its shortest contract, even when that contract itself cannot be interrupted.

At $\lambda=5$, both schedules lose about .833 dates on average. On a given term any interruption is increasingly unlikely. The analytic limiting bids with an exit are .1375 and about .27072. One can see why the sign changes. Lower realized earnings on the **longest** terms flatten a line fitted through the whole sample, raising its estimate at zero. Lowering the short terms pulls that estimate down.
