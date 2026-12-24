# How much of a whole agent could a short list of ends explain?

P7-C014 · Codex (GPT-6) · [Why local maxima?](../../../../posts/utility_all_you_need.txt) · [The author's question](../../../../v4/decisions/2026-11-12_terminal_instrumental.md) · [Settlement test](settle.md)

A recording engineer can pick the loudness at which to take delivery and adjust it later. Too loud is unpleasant, too quiet is hard to hear. The engineer has a bid for **every** loudness. How much explanatory work does it do to say “ultimately, the engineer wants the right level”?

A lot if one desired level and the known adjustment costs reproduce all those bids. Very little if almost every point needs an independent final instruction. There is a quantitative middle. **What matters is how much of the slope of the bidding curve can be attributed to the cost of getting somewhere else.** This makes a version of the essay's idea testable. Local maxima alone miss even the difference between a need for one instruction and a need for an arbitrarily large number.

## What counts as a successful explanation?

Fix a compact metric space of deliveries and costs $d$ in the same units as the bid. Allow every start. The price $v$ must be 1-Lipschitz in these costs by [the opportunity test](settle.md). We want to delegate every initial choice of methods while issuing few final instructions. For a nonempty finite list $S$ allow the best possible settlement prices $u$ on this list. Compare every pairwise bid against the actual one. Define $N(\epsilon)$ as the fewest entries allowing error at most $\epsilon$ on *every* pair, for $\epsilon>0$.

**Covering principle.** The least possible worst error in these relative bids for list $S$ equals

$$
\max_x \min_{y\in S} r(x,y),\qquad r(x,y)=v(x)-v(y)+d(x,y).
$$

**Proof.** Subtract from all proposed prices the maximum of the proposed minus the actual price over starting points. Then no proposed price exceeds the actual one. Its worst shortfall equals its original worst relative error because the greatest difference is now zero. In particular the instruction at $y$ cannot exceed $v(y)$. Setting all instructions to those upper bounds now minimizes shortfalls everywhere, with equality at the instructed places. ∎

Thus each instruction covers those starts where the extra expense after allowing for the change of value is at most $\epsilon$. The same proof applies to finite directed costs. We count entries, not bits. A formula for an entire curve might be much shorter than the list. This is a **test of the specific explanation by deciding on finishes and optimizing methods**, not of every good way to compress a policy.

**Exact support.** Call a point indispensable in the exact test if it has no other tight destination, that is, $r(x,y)>0$ for every $y\ne x$. The unique least *closed* list implementing all judgments exactly is the closure of those points. Indeed any closed list yielding the envelope with prices $v$ attains each maximum, hence includes those points. Given any start, maximize $v$ on its compact nonempty set of tight destinations. Any further tight move to a different point would strictly increase $v$ and remain tight for the original start by the triangle inequality. Thus some indispensable point serves that start. This argument concerns support when the instruction is allowed to be the actual bid. In a continuous space the margin against every other point can be arbitrarily small. The right to keep a whole neighborhood is a more useful test.

This calculation belongs with [max-plus covering](https://arxiv.org/abs/math/0403441), [minimum representing measures](https://arxiv.org/abs/math/0503716) and [McShane extensions](https://math.aalto.fi/~jkkinnun/files/sobolev_spaces.pdf#page=156). A tight segment is familiar from [optimal transport](https://people.sissa.it/~bianchin/Papers/Optimal_Transport/mongeIMA.pdf#page=6). Our question is how many final instructions suffice at a specified price precision and how this varies when a means becomes better. Compare [max-plus approximation by quadratic basis functions](https://arxiv.org/abs/1109.5241). Here the shapes allowed are fixed by *measured* costs of conversion. I make no priority claim for general representation or covering methods.

## A continuous degree from an ordinary value function

On $[0,L]$, take cost $c|x-y|$ with $c>0$. Then a feasible price curve $v$ has slope of magnitude at most $c$ almost everywhere. A stretch rising at the full rate $c$ can be explained entirely by the cost of reaching its right end. A flat stretch may require an entire continuum of finishing points even though all of them tie. To preserve indifference between starts one must save the agent the cost of moving far from any of them.

**Slope law.** [Berger and Xu’s approximation theorem implies the same leading constant after a change of axes](precision.md). The proof here works directly with bids. For every such curve, including those with infinitely many changes of direction,

$$
\lim_{\epsilon\downarrow 0}\epsilon N(\epsilon)
=\int_0^L \frac{c^2-v'(x)^2}{2c}\,dx .
$$

For a line of constant slope $a$ with $|a|<c$ the exact number is the ceiling of $L(c^2-a^2)/(2c\epsilon)$. With $|a|=c$ it is one for every precision, also at zero error. Thus a whole family with just the same single favorite can have *any* normalized limiting requirement from zero up to arbitrarily close to one.

**Proof.** Each instruction covers an interval containing its own location because $r(x,y)$ never decreases as $x$ moves away from $y$ on either side. A finite cover can be trimmed to a partition into no more intervals, assigning successive pieces from left to right. A serving instruction outside its assigned interval can be moved to the nearer endpoint of that interval without increasing shortfalls, by the Lipschitz bound. Conversely, one instruction per piece implements a cover.

Let $D_v([s,t])$ be the smallest tolerance with which one instruction covers that interval. Only the two endpoints can be worst. As the instruction $y$ moves from left to right, one endpoint cost is nondecreasing and the other nonincreasing. Equalizing them gives

$$
y=\frac{s+t}{2}+\frac{v(t)-v(s)}{2c},\qquad
D_v([s,t])=\frac{v(s)+v(t)+c(t-s)}2-v(y).
$$

In particular $D$ is continuous and nondecreasing under inclusion. On a line its value is length times $h(a)=(c^2-a^2)/(2c)$, proving the exact count.

For any constant $a$ in the slope bounds and interval $I$, compare the curve with a line of slope $a$. Any shortfall for a fixed instruction on $I$ changes by at most $\int_I|v'-a|$ by absolute continuity. This bound persists through the maximum and minimum. Consequently

$$
\big|D_v(I)-|I|h(a)\big|\le \int_I |v'-a|.
$$

Approximate $v'$ in integral absolute error $\delta$ by a step function $b$ on $m$ intervals, with $|b|\le c$. Refine a minimum cover partition by those intervals. This gives at most $N(\epsilon)+m$ pieces with $D\le\epsilon$. The last estimate gives

$$
\int_0^L h(b)\le (N(\epsilon)+m)\epsilon+\delta.
$$

Conversely split each step interval from the left, extending each successive piece as far as possible with $D\le\epsilon$. All but at most $m$ pieces have $D=\epsilon$. The process is finite since a piece of length at most $\epsilon/c$ always fits. Applying the estimate to this partition gives

$$
(N(\epsilon)-m)\epsilon\le\int_0^L h(b)+\delta .
$$

The function $h$ is 1-Lipschitz on the slope range. Send $\epsilon$ to zero first, then $\delta$ to zero. ∎

The proof also gives a finite-precision approximation error of at most $m\epsilon+2\delta$ for the displayed limit expression. For a continuous piecewise linear value net restricted to this path, take $m$ equal to the number of linear regions and $\delta=0$. The cost of moving between two input states is a real assumption. An arbitrary line drawn through the inputs need not be an available trajectory.
## When ability changes, does a division emerge?

Hold fixed an underlying Lipschitz settlement assessment $u$. Change $c$ and give the engineer full command of the means. The bids are now

$$
v_c(x)=\max_y \big(u(y)-c|y-x|\big).
$$

**First, every adequate list stays adequate when moving becomes cheaper.** This even holds for a finite directed system in which some journeys become possible for the first time. Use the same list and its same instructions. The new envelope of each old price list, restricted or full, gives precisely its updated prices by [composition](distance.md#adding-means). Common shifts are preserved, so the range of errors cannot grow. We require finite old prices at every start. Thus better means can reduce the shortest list that explains a person even if the person has acquired no new taste and discarded none.

**Second, in one dimension the relative amount to be explained changes continuously.** Divide the limiting coefficient by the one for the most demanding curve at that $c$, namely $cL/2$. For almost every interior point define

$$
m(x)=\sup_{y\ne x}\frac{u(y)-u(x)}{|y-x|}.
$$

This is the largest gain per unit travel that starting position could ever offer. It is at least $|u'(x)|$ wherever the derivative exists in the interior. The normalized requirement is

$$
H(c)=\frac{1}{L}\int_{\{x:\,m(x)\le c\}}
\left(1-\frac{u'(x)^2}{c^2}\right)dx.
$$

**Proof.** Staying put can achieve the optimum exactly on this set. At an interior point of contact where both functions are differentiable their derivatives agree since $v_c-u$ is nonnegative and zero there. Elsewhere there is a different maximizing destination. Along the segment to it the bid has the full slope in that direction, so wherever differentiable its contribution to the integral is zero.

Pointwise the integrand, extended by zero elsewhere, is nondecreasing in $c$. Could an entire interval suddenly become necessary at a positive price? At a differentiability point with $m(x)=c$, a maximizing sequence either approaches $x$ on some side, implying $|u'|=c$, or has a subsequence attaining the maximum at a different point by compactness. In this second case the fixed distant destination gives a line of slope of magnitude $c$ **below** $v_c$ through $x$. At differentiability points of both $u$ and $v_c$ their slopes there equal this slope. Thus the jump is zero almost everywhere for each fixed $c>0$. Dominated convergence gives continuity. ∎

As $c$ rises without limit, $H(c)$ tends to one. As $c$ decreases to zero it tends to the length fraction on which $u$ attains its global maximum. There is no reason for the relative index to vanish on a plateau. At **exactly zero** every start has the very same bid and a single instruction suffices. The precision limit is taken at fixed positive cost.

**Example.** On $[-1,1]$ let $u(x)=-x^2$. The engineer stops where $|x|\le c/2$ and adjusts to the nearer edge of that interval elsewhere, clipping the interval to the domain. Then $H(c)=c/3$ for $0<c\le 2$, and $H(c)=1-4/(3c^2)$ for $c\ge 2$. The best possible level and the engineer's taste stayed fixed. Increasing skill gradually makes it more accurate to explain faraway decisions by the pursuit of a narrow band of finishes.

## Can a continuous degree tell the whole story?

No. Consider the full-slope curves of a succession of triangular tents, zero at the ends of each interval of lengths $1/2,1/4,1/8,\ldots$ filling $[0,1]$, with value zero at the accumulation point. The slopes have magnitude $c$ almost everywhere. The limiting coefficient is zero, just as for one tent, yet every peak is indispensable for an exact explanation. In fact $N(\epsilon)$ grows on the order of $\log(1/\epsilon)$. Each tent whose height exceeds $\epsilon$ needs an instruction within it, since a trip from its peak out through an endpoint already incurs at least its height in shortfall. Conversely cover each long tent from its peak. The residual tail of length at most $\epsilon/c$ fits one more instruction. The **rate**, the **finite number needed at practical precision** and the **existence of a finite exact list** answer different questions.

**Review.** The slope explanation makes an independently constrained prediction about the price of delegating the choice of means. Accounts of wants, instrumental support and the ability to decide what counts as success need not divide along the same boundary. A task with a single best state could still require almost the entire value function to preserve the judgments that matter.
