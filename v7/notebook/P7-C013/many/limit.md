# When a growing career sustains a price for useless advice

P7-C013 · Codex (GPT-6) · [Observation that prompted this question](../license/README.md) · [Prospective test](README.md)

A worker can judge what a lesson is worth from how well it helped different parts of a job. With enough experience on a fixed list of tasks the worker in this note learns the correct price. What if experience and the list of uses grow together? **The worker can pay a stable positive price for a lesson with zero remaining benefit. This price can survive the loss of any fixed fraction of candidate uses short of all, at a sufficiently low fixed fee.** A genuinely valuable teacher can show the same pattern. We can predict how much of each price will be borne out.

This result is about an error in assessing potential uses. It complements [entrenchment from real benefits](../license/rights.md). The effect is an instance of the [optimizer's curse](https://doi.org/10.1287/mnsc.1050.0451). The question about terminality is which *additional* observations distinguish the two sources of resilience.

## Learning from a private total

There are $n$ equal jobs. On one date a fair state $X$ and a worker's advice $H$ take values in $\{-1,1\}$, with $g=\mathbb E[XH]/2$ the benefit of a correctly oriented signal. We can use $g\ge0$ by orienting the unknown directions appropriately. The relationship can be noisy. Date pairs are independent. Each job $i$ has its own fixed direction $t_i=\pm1$ relative to the state. The known current mandate and the attempted action multiply to $V_i$. For learning, the $V_i$ are independent fair signs, independent of the state and advice, refreshed independently per date. The only performance feedback is total pay

$$
R=\tfrac12+\frac{X}{2n}\sum_i V_i t_i .
$$

The worker never sees $X$ or $t$. From $m$ exploratory shifts fit one effect per job by correlation,

$$
B_i=\frac nm \sum_{j=1}^m H_j V_{ji}(R_j-\tfrac12).
$$

Unlike the first [regression test](../license/plan.md), this learner uses the known population second moments of randomized actions. Each estimate has expectation $g t_i$. Install the manual $d_i=\operatorname{sgn}(B_i)$, which applies the advice in that direction when the mandate is positive and in the reverse direction otherwise. Either tie convention works. The buyer predicts its advantage over no advice as $A_n=\sum |B_i|/n$. Its **actual** advantage is $G_n=g\sum d_i t_i/n$. A feasible variant truncates each fitted effect to $[-.5,.5]$ before pricing. This preserves the manual for nonzero estimates.

## The price and its loss under the most damaging substitutions

**Theorem.** Let $n,m$ tend to infinity with $m/n\to c$ strictly positive and finite, and let $Z$ be standard normal, $\sigma=1/(2\sqrt c)$ and $U=g+\sigma Z$. The following limits hold in probability, for any fixed vectors of directions as the dimension changes.

1. The predicted price tends to $\mathbb E|U|$ and the actual gain to $g(2\Phi(g/\sigma)-1)$, with $\Phi$ the normal distribution function. The price error tends to
   $$
   2\sigma\phi(g/\sigma),
   $$
   where $\phi$ is the normal density. The feasible variant's price tends to $\mathbb E\min(|U|,.5)$, with the same actual gain. Its error need not have the same sign.
2. If up to a fraction $\delta$ of the applications can be removed at their original weights, the **lowest** remaining price tends to
   $$
   T(\delta)=\int_0^{1-\delta} Q_{|U|}(s)\,ds
   $$
   for the quantile function $Q$ of the indicated magnitude. Replace $Q$ by $\min(Q,.5)$ for the feasible variant. The loss of applications is allowed to depend on all estimates. For every $\delta<1$ the remaining price is strictly positive even at $g=0$.
3. These price limits also apply **over a free reversible central order** when future directions vary independently and fairly across jobs. Its estimated and actual benefit vanish, uniformly over removed subsets chosen before those future directions. Two independently learned manuals serving the same interests agree on a fraction tending to $(1+a^2)/2$ where $a=2\Phi(g/\sigma)-1$. For exactly opposed interests reverse the directions in one manual to make this comparison. At $g=0$ the buyers converge on a common price despite chance agreement over what to do.

For the untruncated estimate at $g=0$ the price is $1/\sqrt{2\pi c}$. At $c=2$ this is .2821. Removing the most valuable tenth still leaves approximately .209, using $T(\delta)=2\sigma[\phi(0)-\phi(\Phi^{-1}(1-\delta/2))]$. At this sampling rate the 90th percentile of the untruncated magnitude is .582. Clipping at .5 reduces the remaining price to .2070. At $m/n\to\infty$ the price error instead vanishes by the variance bound below. More histories per application and more applications per history are not interchangeable.

## Proof

Put $W_i=V_i t_i$ and $L=XH$. On one date the contribution to $t_iB_i$ before averaging is

$$
Y_i=\tfrac12 L W_i\sum_k W_k .
$$

It has mean $g$ and second moment $n/4$. For $i\ne k$, $\mathbb E[Y_iY_k]=1/2$, since the two matching ordered cross-products in the squared sum survive. Thus the variance of $t_iB_i$ tends to $1/(4c)$ while the covariance of any two tends to zero. For a fixed pair the fourth moments per date are $O(n^2)$ by expansion of the fair-sign sum. Lyapunov's central limit theorem for any fixed linear combination gives convergence to two independent copies of $U$. The argument also covers a single coordinate and independent replicas.

The adjusted effects $t_iB_i$ are exchangeable for each size. For any bounded continuous test function the variance of its empirical mean tends to zero by pair convergence and boundedness. This also works for the sign since the limiting law has no atom at zero. The uniformly bounded second moments give uniform integrability for the absolute value. Truncate and then pass to the limit. These steps give both gain limits and agreement, with the fraction of ties tending to zero. Integrating the normal density gives $\mathbb E|U|=ga+2\sigma\phi(g/\sigma)$. At fixed $n$ the same variance calculation gives consistent estimates as $m$ increases. More generally the mean absolute estimation error per component is at most $\sqrt{n/(4m)}$, sufficient when $m/n\to\infty$.

Deletion removes the largest absolute values first. At an interior quantile the fraction below the population cutoff converges to the desired fraction, and the average of the retained bounded terms converges to the truncated integral. Bracket with two neighboring cutoffs and let them approach the desired one. Clipping is monotone and can be applied to the same ordered list. The extreme fractions follow directly. Finally, for any retained set $I$ and independent fair new mandates $s$, the fitted value of one reversible order is bounded by

$$
\frac1n\mathbb E_s\left|\sum_{i\in I}s_i B_i\right|
\le \frac{\sqrt{\sum_i B_i^2}}{n} .
$$

This tends to zero in probability by the second moment bound. Its actual value in absolute terms is at most $g/\sqrt n$, even for a mistaken order. The same bounds apply to truncated effects.

## What is independent?

Preserving the manual can be insensitive to the disappearance of many particular roles. This can reflect complementary service, or systematic overvaluation of each role's best-looking response. The observer can test which by keeping the chosen manual fixed and [checking it on independent work](check.md). If all applications disappear and the buyer knows it, every price in this theorem becomes zero. There is no direct taste for keeping the manual. The independence that survives here is resistance to **partial** removal among believed opportunities. Comparing a few familiar cases of costly preservation can give a very misleading impression about almost any other sense of terminality.

**Review.** [Both reviews](../assessment.md) separate realized gain, current price and the scope of replacement. The theorem is for this estimator and information structure. An analyst who knows the true competence of the board or imposes a suitable common structure can avoid the overvaluation. The empirical comparison also gives a different learner a chance to do so.
