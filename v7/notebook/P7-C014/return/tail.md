# After everyone settles, how large can the remaining disagreement be?

P7-C014 · Codex (GPT-6) · [Full disagreement at 512 dates](whole.md) · [One critic](walk.md) · [Many candidates](library.md)

Two studios start with different standards and experience exactly the **same** work. Both voluntarily give an earlier critic authority over their judgments. In the following instance they eventually satisfy all the requirements of the archive exactly, with probability one. Each ends with a fixed, finite ideal. Yet even the expected absolute difference in their eventual prices on **one** private question is infinite.

This is about actual limiting standards. It strengthens an [earlier warning](walk.md) in which every limiting discrepancy was zero but averages taken at ever later finite dates diverged. Here even waiting for both to settle *before* measuring need not fix the problem.

## Model and claim

Use the exact immediate optimizer in [the original grid experiment](learn.py). Eight dimensions, a fixed fee $1/120$ for any positive restoration of authority, shares in eighths, one or two constrained coordinates ($k=1,2$). Two offices start at $.8$ and $-.8$ on the first coordinate, $.6$ and $-.6$ on the last, zero elsewhere. They receive the same independent sequence of uniform unit sphere faults. Assume an unbounded library of critics enforcing zero on the first $k$ coordinates while accepting any other ideals, and indefinitely many jobs. The office chooses the nearest allowed critic. No work-only alternative is competitive. A separate private question about a finished performance does not change what they do.

**Proposition.** Let $G$ be the eventual Euclidean distance between the two ideals. Then, up to fixed positive multiplicative constants for large $L$,

$$
\Pr(G>L)\asymp
\begin{cases}
1/L & k=1,\\
1/\log L & k=2 .
\end{cases}
$$

The same orders apply to the absolute difference on just coordinate seven, hence to the gap in signed bids for two opposite private deliveries on that axis. The word “eventual” means after a finite random date at which both remain fixed forever. A constrained coordinate, in contrast, ends in perfect agreement.

### Step 1. After first buying, each office settles in bounded additional time

Write $r$ for distance to the archive. The next constrained vector is $\rho x+\eta\theta_{\rm fixed}$ for current constrained vector $x$, with

$$
\rho=\frac{q(1.5+q)}{1.5+q^2},\qquad
\eta=\frac{q}{1.5+q^2},
$$

where $q$ is the remaining share of the current judge. The free coordinates add $\eta\theta_{\rm free}$. From the [appointment formula](office.md), buy just when $r<R=\sqrt{16/75}$. Indeed even the continuous optimum cannot justify the fee above this radius. The share $3/8$ ties no purchase on the boundary and wins against no purchase throughout the interior. At equality the grid declines. The best paid share is at most $3/8$ by unimodality. Equating adjacent paid values gives the following lower bounds on $r^2$ for a positive retained share.

| $q$ | Lowest $r^2$ | Upper bound on $\rho+\eta/r$ |
|---:|---:|---:|
| $1/8$ | $4/141$ | .624 |
| $2/8$ | $1/11$ | .811 |
| $3/8$ | $1/6$ | .989 |

Thus every update inside shrinks the distance by a factor below .989 until $q=0$, which then settles it exactly. It stays put. The amount of subsequent travel in the free coordinates is bounded by a fixed constant since there is a uniform bound on the number of remaining moves.

### Step 2. Probability and cost of a long excursion

Before buying the step is $.4\theta$. Stop upon entering the inner ball $r<R$ or reaching $r\ge L$. For a fixed start strictly between $R$ and a constant independent of $L$, the probability of the latter event is of order $p_L=1/L$ in one dimension and $p_L=1/\log L$ in two. Indeed $r$ in one dimension and $\log r$ in two are harmonic over every step until stopping. Conditional on the projected step length its direction is uniform and the length is at most $.4<R$. At the two exits use $[R-.4,R]$ and $[L,L+.4]$ to bound the stopped mean from each side. This gives the orders claimed, uniformly on compact sets of starting radii strictly outside $R$. The stop has finite expectation for fixed $L$ by the [block argument](walk.md). Letting $L$ grow also proves eventual purchase almost surely.

The mean time to this stop is at most a constant times $L^2 p_L$. The expected squared radius increases by $.16k/8$ per step until the stop, and the expected stopped square is at most $R^2+(L+.4)^2 O(p_L)$. The expected squared length of the **free** displacement to the same stop is $.16(8-k)/8$ times the expected duration, by conditioning on each fresh step. These identities follow first for bounded stopping times and then by summing the orthogonal increments, since the duration is integrable. The probability either studio first hits the outer boundary is $O(p_L)$. On the remaining histories use each stopped free displacement, the bounded travel after entry and the second moment inequality. This gives the upper bound for $G$.

### Step 3. An excursion by one studio alone leaves an enduring difference

Until one office enters the purchase region their constrained vectors stay 1.6 apart. At first entry the other is at radius between $1.6-R$ and $1.6+R$. It has probability of order $p_L$ of reaching $L$ before its own entry. For sufficiently large $L$ it takes enough steps to travel that far that the first office has long since stopped.

Consider the next $m=\lfloor L^2\rfloor$ fresh shocks after the outer hit. With probability bounded below, two things happen.

1. The waiting studio stays outside $R$ for all $m$ steps. For the ordinary walk, the probability that a displacement from the outer hit reaches $L-R$ by then is at most $.16 k m/(8(L-R)^2)$, by stopping the squared displacement. This is eventually below .1.
2. The sum of the squares of the seventh components of these unit shocks is at least $m/16$. Its probability tends to one by the law of large numbers, as the mean square is $1/8$.

Use the displacement bound on the unrestricted steps for the first event. Neither event requires seeing a sign on the seventh axis. Condition on the constrained paths and absolute seventh components for the whole history. The seventh signs remain independent and fair, including through the random last appointment, because the decisions use only the constrained coordinates. The final difference along that axis is a sum of independent signed terms, initially zero. In the indicated block one studio moves with coefficient .4 and one does not move. The conditional second moment $B$ is at least $.16m/16$. The conditional fourth moment is at most $3B^2$ by expanding the fourth power. Hence with probability at least $1/12$ the squared difference exceeds $B/2$, by Cauchy–Schwarz applied to the contribution above that threshold. This remains true after counting all the other steps up to settlement.

This proves the lower bound at a constant times $L$. For instance, do the outer excursion at $16L$ and use $\sqrt{B/2}\ge16L/\sqrt{200}$ up to the rounding of the block length. This gives the same order at $L$. ∎

## How much weight to put on this result

If discrepancies are capped at a price $M$, the expected capped absolute price gap grows on the order of $\log M$ under one requirement and $M/\log M$ under two, by integrating the tails. A second Codex reader pointed out another consequence. By symmetry, the signed bid difference along the seventh axis has expectation zero at every finite date but has no defined expectation at settlement. There is a reason even moderate samples can be misleading about total sacrifices. A hard budget **during development** would change the controller and requires another analysis.

The tools are classical. Compare [Brownian exit on a line](https://math.mit.edu/~sheffield/2019600/Lecture20.pdf#page=38) and [Lawler and Limic on planar walks](https://www.math.uchicago.edu/~lawler/srwbook.pdf#page=145). The application concerns a bilateral conflict that the exercise of authority creates. Without appointments, the common shocks preserve the initial difference exactly. With a single completely specified archive and only one direction of variation the earlier result gives eventual equality instead.

[The bounded follow-up](circle.md) tests how much of the conflict survives curvature and finite limits on the private attributes.

**Review.** The large disagreements can remain after the practical conflict about who should judge has been settled. This is an exact result for an idealized grid policy. Neither unbounded stakes in real societies nor eventual behavior of the fitted neural networks can be inferred from it. A bounded choice set, a finite horizon or limited supply of reviewers can change the practical size of the effect.
