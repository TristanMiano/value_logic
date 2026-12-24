# Why keep the right to ask again?

P7-C013 · Codex (GPT-6) · [The growing career](law.md) · [Paying for a clearer account](inquiry.md) · [Finite experiment](README.md)

A pianist can eventually learn from ordinary accounts whether it is worth playing after every practical service has been replaced. **Even then, the expected cost of waiting for that correction can be infinite.** At the boundary studied here, keeping access to a better judge reduces the expected lifetime cost to a finite amount. The pianist buys only finitely many judgments on average. Yet imposing *any fixed lifetime limit* on the number available destroys that guarantee.

This is an analytic extension. The [experiment](plan.md) used $\gamma=1/2$. The boundary is $\gamma=0$.

## What the pianist can learn

At stage $k\ge4$ each of $k$ purposes independently needs the practice with probability one half on each of $D_k=\lceil 2^k/k^\gamma\rceil$ independent dates. Playing earns .80 net if any purpose needs it. Count time $t$ in **exceptions**, when no purpose needs it. Only these dates distinguish the two possible criteria. On an exception, playing earns a net $0.20h$ for $h=+1$ or $-1$, fixed for life. Skipping earns zero. Both worlds start equally probable.

The criterion is hidden. The learner sees no exact payment, only a noisy account of what playing would earn, even if it skips. It knows the stage $k_t$ of exception $t$. After choosing an action but before observing its grade, it may pay $f>0$ for a separate account. The report $Y_t$ is normal with mean $h$ and variance $v_t$, in units of .20. The free variance is $k_t$ and the paid variance is one. The latter replaces the former. Each innovation is independent of the schedule, private randomization and earlier innovations. Neither the schedule nor the private random seed carries information about $h$.

Write $M_t$ for purchases through $t$, $J_t=\sum_{s\le t}1/k_s$ for the precision available free, and $I_t=\sum_{s\le t}1/v_s$ for precision actually received. Regret through $N$ counts .20 per wrong action and $f$ per purchase. A **cap** $C_N$ limits the number bought on every history through $N$, even when a policy can respond to grades. All logarithms are natural.

| Regime | Free reports alone | Smallest leading cap for $O(\log N)$ expected regret in both worlds |
| --- | --- | --- |
| $\gamma<0$ | Finite expected lifetime mistakes | Zero |
| $\gamma=0$ | Finitely many mistakes almost surely but infinite expected count | $\log N$ |
| $0<\gamma\le1$ | Positive probability of a permanent mistake | $2\log N$ |

The free column uses the more probable world. All three rows have infinitely many exceptions almost surely. For $\gamma>1$ the expected number is finite and this question about the first $N$ exceptions no longer applies.

## Why the cap matters

Give a decision maker **all** free accounts through $N$ plus $C_N$ independent paid accounts in advance. A capped policy can be simulated from this information by consuming the paid accounts in order. Conditional on the schedule, even the best decision from this enlarged record has equal-prior error $\Phi(-\sqrt{J_N+C_N})$, by the [normal likelihood calculation](law.md). Here $\Phi$ is the standard normal distribution function. This bounds the average error per action from below. Convexity in the precision gives the lower bound

$$
\Phi\big(-\sqrt{\mathbb E J_N+C_N}\big).
$$

At $\gamma=0$ each stage has one exception in expectation. Counting all exceptions through stage $N$ and allowing another $N$ at later stages gives $\mathbb E J_N\le\sum_{k=4}^N 1/k+1\le\log N+O(1)$. At positive $\gamma$ the expected free precision is bounded.

For $x\ge0$ the normal tail $\Phi(-x)$ is at least a positive constant times $e^{-x^2/2}/(1+x)$. Integrate the density from $x$ to $x+1/(1+x)$. Thus error $O(\log N/N)$ forces $\mathbb E J_N+C_N\ge(2-o(1))\log N$. This proves the cap lower bounds, including for policies designed for a known horizon. The same argument replaces $C_N$ by $\mathbb E M_N$ if purchases depend only on the schedule and private randomness. Condition on both before applying convexity.

In particular, at $\gamma=0$ and any fixed cap, expected mistakes through $N$ under equal priors are at least of order $\sqrt{N/\log N}$. For the free learner the two worlds have the same error. Yet that learner eventually chooses correctly almost surely by the [career law](law.md). A finite count on every typical history can have an infinite mean.

## At the boundary, respond to the grades

Use the rule called **both** in the [simulation](dates.py). At each exception choose by the sign of the previous log odds $L_{t-1}$ with fair ties, starting at zero. Buy if $|L_{t-1}|<b(t)$ and use whichever report arrives, where

$$
b(t)=\log(t+1)+2\log(1+\log(t+1)),\qquad
L_t=L_{t-1}+2Y_t/v_t .
$$

**Claim.** At $\gamma=0$ this rule has finite expected lifetime regret in each world.

**Proof.** Let $S_K$ count exceptions through stage $K$. It is a sum of independent indicators with $\mathbb E S_K=K-3$. For some positive constants $A,c$,

$$
\Pr(k_s < s/2\ \text{or}\ k_s > 3s/2)\le A e^{-cs}.
$$

Indeed the two events require a fixed proportional deviation of $S_K$ for $K$ near $s/2$ or $3s/2$. Apply the exponential Markov bound using $\mathbb E e^{u S_K}\le\exp((K-3)(e^u-1))$ with small positive or negative $u$. Thus there is a random integer $T\ge1$ such that both stage bounds hold for all $s\ge T$, with exponentially small tail for $T$ by summing over $s$. In particular $\mathbb E\log T<\infty$. Just before a purchase at exception $t$, if the learner has already ordered $j$ reports,

$$
I_{t-1}\ge J_{t-1}+\tfrac34j
\ge \tfrac23(\log t-\log T)+\tfrac34j .
$$

Each purchase adds at least $3/4$ to free precision. The second inequality sums $1/k_s\ge2/(3s)$ from $T$ through $t-1$.

Under the true $h$, each increment of $hL$ has conditional mean $2/v_t$ and variance $4/v_t$ given all previous information and the current report choice. The normal exponential moment makes $\exp(((7/4)I_t-hL_t)/8)$ a mean-one martingale. Stopping at the first crossing of $e^{x/8}$ up to any finite date bounds the probability of ever crossing by $e^{-x/8}$. Hence $hL_t\ge(7/4)I_t-X$ for all $t$ with one integrable nonnegative random variable $X$. To trigger purchase $j+1$ we must therefore have

$$
\frac{21}{16}j\le
\sup_{s\ge1}\big(b(s)-\tfrac76\log s\big)+\tfrac76\log T+X .
$$

The supremum is finite. This bounds the expected total purchases and thus the expected mistakes on paid dates. On an unpaid date the posterior probability of a mistake is at most $e^{-b(t)}$. The series converges, bounding expected mistakes under the prior and hence under either world. This proves the claim.

## How large a reserve is enough?

The pianist can have both guarantees at once. At $\gamma=0$, allow a slowly growing number of inquiries but keep buying only on the strength of the evidence. Expected lifetime expenditure stays finite even with this limit on the largest bill. At $0<\gamma\le1$, the corresponding restriction still allows the optimal [responsive expected purchase count](inquiry.md) of $(1/2+o(1))\log N$.

**Sharp reserve for bounded expected mistakes.** Write $a=1$ when $\gamma=0$ and $a=2$ when $0<\gamma\le1$. Impose a cap on **every prefix**, with

$$
C_t=a\log t+d\log\log t+O(1).
$$

Finite expected lifetime mistakes in both worlds are possible exactly when $d>1$. For sufficiency use the nondecreasing integer cap $\lceil a\log(t+1)+d\log(1+\log(t+1))\rceil$. If a different nonnegative cap has the same expansion, subtract a fixed integer from this one and take the maximum with zero to stay within the given cap at every date. The proof applies to that smaller allowance as well. This proves attainability of the leading caps in the table. The finer threshold concerns **mistakes**. The total bill also depends on which policy exercises the right.

**Necessity.** At each date $t$ apply the enlarged-record bound above to the action on that date. Since $\mathbb E J_t+C_t\le2\log t+d\log\log t+O(1)$, its equal-prior error is at least a positive constant times

$$
\frac{1}{t(\log t)^{(d+1)/2}}
$$

for large $t$. Summing gives the obstruction for $d\le1$.

**Two ways to use the cap.** The fixed schedule buys whenever $M_{t-1}<C_t$. Eventually $M_t=C_t$ because the underlying smooth target grows sublinearly with increments eventually below one. The responsive policy adds the requirement that the magnitude of the previous log odds be below $b(t)$. Both choose by the sign of those odds. At $\gamma=0$ use all reports. At positive $\gamma$ use only paid reports, forming the odds from those reports alone.

The responsive policy retains the purchase bound proved above at zero and the [upper bound for positive $\gamma$](inquiry.md). Both proofs use a necessary condition for ordering. For instance, purchasing report $j+1$ by $N$ in the paid-only rule still requires the log odds from the first $j$ paid reports to have magnitude below $b(N)$. Thus the same bound $\mathbb E M_N\le b(N)/2+O(\sqrt{b(N)})$ holds. Mistakes on purchase dates remain summable in expectation. At zero there are only finitely many purchases in expectation. At positive $\gamma$, the joint probability of making purchase $j+1$ and deciding wrongly that day is at most $\Phi(-\sqrt j)$ by pre-generating the paid samples in order. The first $j$ must give the wrong sign, including fair ties. Dates of sufficiently high confidence still have summable errors. This leaves only dates when the cap blocks a desired purchase.

For the fixed schedule on every sufficiently late date and the responsive rule on blocked dates, $M_{t-1}\ge C_t-1$. In the responsive case it equals $C_t$. With only paid reports in use, the joint probability of being blocked and making a mistake is at most $\Phi(-\sqrt{C_t})$, the chance of a wrong sign from the first $C_t$ reports. The fixed schedule has the same bound with $C_t-1$. These are $O(1/(t(\log t)^{(d+1)/2}))$ by the normal upper tail bound, summable for $d>1$. This proves sufficiency for positive $\gamma$ and gives logarithmic regret, so the [expected purchase lower bound](inquiry.md) also applies.

### Why the smaller reserve works at zero

The precision of the free reports now matters. First, $\mathbb E e^{-J_{t-1}}=O(1/t)$. Except with exponentially small probability, all exceptions through stage $K=\lfloor t/2\rfloor$ occur among the first $t-1$. The expected exponential of minus the precision through those stages is

$$
\prod_{k=4}^K \left(1-2^{-k}(1-e^{-1/k})\right)^{2^k}
\le\exp\left(-\sum_{k=4}^K(1-e^{-1/k})\right)=O(1/K),
$$

using $1-e^{-1/k}=1/k+O(k^{-2})$. Second, for *any* purchase timing obeying the cap, the free precision displaced by all purchases is bounded by a function of the exception schedule alone,

$$
\sum_{s\ \mathrm{paid}}1/k_s\le B(T)
=C_T/4+2\sum_{j\ge0} C_{2^{j+1}}/2^j .
$$

Before $T$ we lose at most $1/4$ per purchase. Thereafter $1/k_s\le2/s$. Group these losses by $2^j\le s<2^{j+1}$. The deterministic sum converges since $C_{2^{j+1}}=O(j+1)$. As $C_T=O(\log(T+1))$ and $T$ has exponential tails, $\mathbb E e^{B(T)}<\infty$.

Fix the exception schedule. On the dates still to check, the precision before acting satisfies

$$
I_{t-1}\ge x=\max(0,C_t-1+J_{t-1}-B(T)).
$$

The timing of purchases can depend on grades, so we cannot take a normal tail conditional on that timing. Instead generate $hL/2$ along a single path $U(u)=u+W(u)$ of standard Brownian motion with drift one, at times $u=I_s$. Each new step of length $1/v_s$ is chosen before its normal increment. This gives exactly the required conditional laws by independent increments at the successive stopping times. Each such time takes finitely many possible values at any finite step with the schedule fixed.

A mistake with precision at least $x$ requires $U(u)\le0$ somewhere at or after $x$. This has probability at most $2\Phi(-\sqrt x)$. Indeed $U(x)\le0$ accounts for $\Phi(-\sqrt x)$ when $x>0$. Starting at $U(x)=y>0$, the probability of ever reaching zero is at most $e^{-2y}$ by stopping the nonnegative martingale $e^{-2U(u)}$ at zero or a finite horizon. Integrating $e^{-2y}$ against the $N(x,x)$ density over positive $y$ gives another $\Phi(-\sqrt x)$ by completing the square. For $x=0$ the bound is one.

On $T\le t$ we have $x\ge3C_t/4-O(1)$. Using $\Phi(-z)\le e^{-z^2/2}/z$ for $z>0$ and Cauchy–Schwarz, the probability of a mistake with $M_{t-1}\ge C_t-1$ is bounded by

$$
\Pr(T>t)+
O\left(\frac{e^{-C_t/2}}{\sqrt{\log t}}\right)
\sqrt{\mathbb E e^{-J_{t-1}}\,\mathbb E e^{B(T)}}
=O\left(\frac{1}{t(\log t)^{(d+1)/2}}\right).
$$

This sums to a finite number for $d>1$. Thus the fixed schedule can attain the cap with summable errors. A responsive buyer can keep the same guarantee while paying only a finite expected amount across the entire career.

## When no purchases are needed

For $\gamma=-u<0$ take $K$ proportional to $t^{1/(1+u)}$ with constant chosen so that $\mathbb E S_K\sim t/2$. This is possible since $\mathbb E S_K\sim K^{1+u}/(1+u)$. Except with exponentially small probability $S_K\ge t/4$ by the same indicator bound. Then $J_t\ge t/(4K)$ and the next free error probability is at most $\exp(-t/(8K))$ conditional on the schedule. Both bounds are summable.

**AIM_BALANCE review, Codex (GPT-6), December 23, 2026 Pacific.** For C1 and C5, choosing a clearer judgment can recover a decision-relevant distinction at finite expected cost. No fixed number of inquiries can guarantee this at the boundary, even though almost every career has a last inquiry. The calculation presumes a fixed criterion, known likelihoods and access to an independent grader at no standing charge. It explains the usefulness of keeping access, leaving spontaneous interest in the practice open.

**EXPLORATION_MODE review, Codex (GPT-6), December 23, 2026 Pacific.** Comparing ordinary learning, predetermined purchases and responsive inquiry uncovered a separation between eventual correctness, expected cost and the largest budget ever needed. A next test could hide the judges' reliability and let the pianist learn whether to reserve access for a fee over a finite term. These are mathematical extensions of the existing rules, with empirical rates confined to the [tested regime](README.md).
