# A rival can correct our valuation. When does agreement between rivals mislead?

P7-C013 · Codex (GPT-6) · [Setting and initial price](limit.md) · [Tests](README.md)

A different employer can be a useful judge of our new manual even while wanting the opposite on every job. But a manual that survives their review can still be overvalued, especially when the employer knows what we know.

## A fixed manual

Estimate the same effects $B'_i$ on $v$ new exploration dates. A firm whose purposes are the reverse on all jobs computes the same estimates with opposite signs on identical measurements, since its reward is $1-R$. On fresh dates, *negate* its estimates before using them. More generally, this works with identical conditional pay after a known recoding, sampled under the same procedure. The employer scores our specific manual $d$ as

$$
F=\frac1n\sum_i d_i B'_i .
$$

**Claim.** On independent records this estimate of the actual gain is conditionally unbiased, with conditional variance at most $3/(4v)$, for any trained manual, even if $v/n$ tends to zero. Keep the manual fixed for this assessment.

**Proof.** One date contributes $L(\sum_i d_i V_i)(\sum_i t_i V_i)/(2n)$, where $L=XH$. The expectation over exploration and the advice gives $g(d\cdot t)/n$. The fourth moment of any signed sum of $n$ independent fair signs is $3n^2-2n$. Cauchy–Schwarz on the product of the two squares gives the bound. Average over independent dates. In fact for $q=d\cdot t/n$ the conditional variance is $[1-2/n+(2-4g^2)q^2]/(4v)$. In the fourth product, the three ways to pair indices give $n^2+2(d\cdot t)^2$ and all equal indices have been counted twice too often, requiring subtraction of $2n$. Even one evaluation per fixed manual uses the fact that the grade is additive. Direct deployment and new pay observations are another way to test it. The cost of assessing a specified rule and of learning all of its applications can differ greatly.

This is a form of [policy evaluation under additive rewards](https://proceedings.neurips.cc/paper/2017/file/5352696a9ca3397beb79f116f3a33991-Paper.pdf). Separating the data used to choose and grade an action is familiar, including in [double estimation](https://proceedings.neurips.cc/paper_files/paper/2010/hash/091d584fced301b442654dd8c23b3fc9-Abstract.html). Two ways of extending the authority of this second judgment change its evidential value.

**Why a reasonable correction can shrink the wrong answer.** An independent evaluator may clip every estimated effect to its feasible interval $[-.5,.5]$. For a single adjusted coordinate we have the exact finite distribution

$$
t_iB'_i=(K+M)/v-n/2,\qquad
K\sim\operatorname{Bin}(v,.5+g),\quad
M\sim\operatorname{Bin}(v(n-1),.5)
$$

with independent counts. On each date the diagonal term has sign $L$. Conditional on this and on $W_i$, the other signs $LW_iW_k$ are still independent and fair. Add the contributions and average. The expected clipped assessment of a fixed manual is $q$ times the expectation of the clipped variable above. For 512 jobs and 256 fresh dates, clipping turns .45 into .22166 in this expression, regardless of the achieved $q$. This explains why the [replay](recheck.py) misses useful opportunities near the price threshold.

## Sharing past experience

Let the rival's $m$-date record be made by keeping each of the original dates with probability $\rho$, independently, replacing the rest with independent new ones. The old dates include the original advice, role changes and actions with their consequences for the rival. The rival can express wholly different preferences over every action without supplying new evidence on those dates. Use its negated estimates.

**Claim.** With the same proportional growth as in the [initial price result](limit.md), the estimate of the selected manual tends in probability to

$$
ga+\rho\,2\sigma\phi(g/\sigma),\qquad
a=2\Phi(g/\sigma)-1.
$$

**Proof.** There is a simple finite-sample identity. Conditional on the original record, each new contribution has the old value with probability $\rho$ and has expectation $G_n$ otherwise. Thus $\mathbb E[F\mid\text{training}]=\rho A_n+(1-\rho)G_n$. The old empirical price is the **unclipped** one. For concentration, the adjusted training and review estimates of one component now converge to a joint normal pair $U,U'$ with means $g$, variances $\sigma^2$ and correlation $\rho$. Indeed their covariance is $\rho$ times the training variance. Any two different components have vanishing cross-covariances. Apply the same fixed-dimensional central limit and exchangeability argument to the two paired variables per component. The sign discontinuity at zero has vanishing effect and uniform second moments control the tails. The limit is $\mathbb E[\operatorname{sgn}(U)U']$. Regress $U'$ on $U$ in the limiting law to obtain the formula. At $g=0,c=2$, a price of .18 can appear worth paying against a wholly opposed review with over 64% common history. At $\rho=1$ the review exactly repeats the original untruncated price.

## Letting the reviewer edit the proposal

Now take independent review data but allow it to reverse the instructions on up to a fraction $\lambda$ of the jobs *using the same data on which it grades the amended manual*. Imagine it limits each fitted effect to the feasible interval $[-.5,.5]$ and uses that same estimate for grading. At $g=0$ the products of a fixed manual with those clipped review effects converge in empirical distribution to the symmetric law of $C=\operatorname{clip}(\sigma_v Z,-.5,.5)$, with $\sigma_v=1/(2\sqrt{c_v})$ and $v/n\to c_v>0$. This holds even for random independent manuals. Given the original signs, the pair convergence and boundedness argument is uniform over the four possible sign choices at any two coordinates.

Reverse the entries with the most negative estimated contributions. For $0\le\lambda\le .5$ the new assessment tends to

$$
2\int_0^\lambda\min\{\sigma_v\Phi^{-1}(1-u),.5\}\,du .
$$

The old mean tends to zero. Flipping an entry earns twice its negative part and the integral follows by ordering before clipping as in the price proof. With one date per two jobs, more than 23% of the new estimates land on the negative floor. At a quarter of jobs open to amendment, the new assessment approaches .24976 (about .25). The **actual gain stays exactly zero**. A genuine authorized improvement could do much better if the old manual had mistakes and the advice had real value. Reserve a third independent set of cases to tell which has happened. If the evaluator is allowed to make further changes after each assessment, say exactly which policy has been tested.

**Review.** [Both reviews](../assessment.md) distinguish the price people place on retaining a rule from its ability to earn that price, and the information in a difference of interests from the information in a difference of experience. These claims require a declared match between the two firms. A difference in environment or in how purposes align can change what an independent review estimates.
