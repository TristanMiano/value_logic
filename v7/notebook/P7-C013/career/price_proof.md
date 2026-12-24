# Proof of the lifetime consultation price criterion

P7-C013 · Codex (GPT-6) · [Question, assumptions and rule](prices.md) · [Calendar bounds](boundary.md)

All logarithms are natural. Use the pianist's two possible criteria $h=\pm1$ and the exception calendar of [the statement](prices.md). Put $d_j=\sqrt{e^{-j}f_{j+1}}$ and $b_j=d_j+(1+j)^{-2}$. Constants in inequalities can change between lines. In this proof all cumulative variables with a date $t$ refer to the moment **before** receiving that date's report.

## 1. A comparison law for entire careers

Fix the exception calendar. Write $j_t$ for the number of earlier paid inquiries and $a_t$ for the indicator of ordering one at $t$. Include independent randomization for actions and purchases in the history. For grade $Y_s$ of variance $v_s$ define

$$
S_t=\sum_{s<t}Y_s/v_s,\quad
I_t=\sum_{s<t}1/v_s,\quad
J_t=\sum_{s<t}1/k_s,\quad
R_t=\sum_{s<t}a_s/k_s.
$$

Thus $I_t=J_t+j_t-R_t$. Under a reference law $Q$ use mean zero in every grade, keeping its conditional variance, the calendar and the policy unchanged. Conditional densities multiply, so the likelihood of the history in world $h$ relative to $Q$ is $\exp(hS_t-I_t/2)$. This holds with adaptive sampling. It only requires choosing the report before receiving it. The reference law need not describe a possible world.

Set $Z_t=\sqrt t\exp(-j_t/2-|S_t|)$. Under the equal prior, the smaller likelihood times one half gives the density of mistakes for the better of the two actions. The sum of likelihoods times one half weights the purchase. At a given history the respective costs **under $Q$**, to be integrated over histories, are

$$
\begin{aligned}
\text{best error cost} &= .10\,D_t\, Z_t/t,\\
\text{purchase cost} &= a_t D_t\,\frac{1+e^{-2|S_t|}}{2}
                 \frac{d_{j_t}^2}{Z_t},\\
D_t &= \exp\big((\log t-J_t+R_t)/2\big).
\end{aligned}
$$

Other decisions can only raise the first cost. This is a finite-date change of measure, followed throughout by summing nonnegative expectations. It assumes no equivalence of the laws at infinity.

### Calendar control

There is a calendar variable $A\ge0$ with $\mathbb E e^{cA}<\infty$ for every finite $c>0$ such that $|J_t-\log t|\le A$ simultaneously. Indeed, let $B_k$ count the full substitutions in stage $k$. These are independent binomial variables of means one. For any real $u$, the exponential moment of $u\sum_{k=4}^m(B_k-1)/k$ is bounded by

$$
\exp\left(\sum_{k\ge4}(e^{u/k}-1-u/k)\right)<\infty.
$$

Stopping the exponential submartingale at a crossing up to a finite horizon (or applying the maximal inequality) at either sign and arbitrarily large $|u|$ gives every exponential moment of the supremum of the absolute partial sums. As in the [calendar estimate](boundary.md), $t/2\le k_t\le 3t/2$ eventually, with the first permanent such date $T$ having exponential tails. Sandwich $J_t$ between the sums through stages $k_t-1$ and $k_t$, comparing harmonic sums with logarithms. Before $T$ use monotonicity. This gives the claimed $A$ bounded by a constant plus the partial-sum supremum and a constant times $\log(T+1)$.

Hence $D_t\ge e^{-A/2}$ for any policy. Under the proposed policy $Z_t\ge b_{j_t}$ to buy, so at a purchase $j_t\le\log t+4\log(1+j_t)$. Consequently at all times the purchase count through $t$ is bounded by $C(1+\log t)$ for an absolute $C$. Displaced precision $R_t$ is bounded uniformly by $C'(1+\log(T+1))$. Up to $T$ use the count bound and $k_s\ge4$. For $s\ge T$ group by $2^m\le s<2^{m+1}$, bounding the contribution by $C''(m+1)2^{-m}$. So the proposed policy also has a common upper bound on $D_t$ with every finite moment.

## 2. A policy with finite loss

Use the sign of $S_t$ for the action and buy if $Z_t\ge b_{j_t}$. Each index $j$ can occur at most once as a purchase. Its charge in the above formula after removing $D_t$ is at most $d_j^2/b_j\le d_j$. On purchase dates the total of $Z_t/t$ is at most $\sum_j e^{-j/2}$, since $t\ge1$.

For unpurchased dates with index $j$ we must bound time spent below the threshold. Partition $(0,b_j)$ into intervals $[z,ez)$ with upper endpoints $b_j e^{-m}$ for integers $m\ge0$. Consider one interval and condition on the first entry $t$ at index $j$. A later date $u\ge t$ in that same interval and still at the same index requires

$$
|S_u-S_t|\ge \tfrac12\log(u/t)-1
$$

and no intervening paid reports. Generate a stream of free reports independently from $t$ onward. Even if the worker orders a report and leaves this stream, the event in question requires that the free stream satisfy the displayed inequality. The free increment under $Q$ has mean zero and variance at most $\log(u/t)+2A$. Exponential Markov bounds on both signs with parameter $1/2$ give probability at most $2\exp(1/2+A/4)(u/t)^{-1/8}$, also valid at $u=t$. Summing with weights $1/u$ is bounded uniformly in the first entry.

Thus the expected sum of $Z_u/u$ at this index while below the threshold is at most $C e^{A/4} b_j$, by summing the geometric upper endpoints. Sum over $j$ and integrate over calendars with the common $D_t$ bound. The expected lifetime loss is finite if $\sum_j d_j<\infty$. The same calculation through $N$ costs at most

$$
C\left(1+\sum_{0\le j\le C'(1+\log N)}d_j\right).
$$

Both worlds obey this bound up to a factor two. The successful rule buys only finitely many times almost surely under either world. In fact, the bound on the probability of purchasing at index $j$ follows from the payment formula with a unit fee on that occasion. It is at most $C e^{-j}/b_j$, a summable sequence.

## 3. Why better timing cannot defeat the criterion

We give a finite-horizon bound uniform over policies. Condition on a calendar with $A$ and $\sup_t t/k_t$ bounded by fixed constants. Such a set has positive probability, by the calendar control. In this section expectations are under $Q$ on such a calendar. Denote conditional equal-prior regret to $N$ by $L_N$.

Let $\tau_j$ be the date of buying report $j+1$ (infinite if never bought). Define

$$
\begin{aligned}
p_j&=Q(\tau_j\le N),\\
w_j&=\mathbb E_Q[\sqrt{Z_{\tau_j}}\,\mathbf 1_{\{\tau_j\le N\}}],\\
A_j&=\mathbb E_Q\sum_{t\le N}\mathbf 1_{\{j_t=j\}}Z_t/t.
\end{aligned}
$$

Products involving a nonexistent purchase are zero. Section 1 gives $\sum_j A_j\le C L_N$ and

$$
\sum_j d_j^2 \mathbb E_Q[Z_{\tau_j}^{-1}\mathbf 1_{\{\tau_j\le N\}}]\le C L_N.
$$

We will show that $\sum_j w_j^2\le C(1+L_N)$. **This step deals with the freedom to choose when to ask.**

### A bound on successive purchases

Set $F_t=\sqrt{Z_t}$. Define $D'_j$ as $A_j$ with $Z_t$ replaced by $F_t$. Then $D'_j\le C\sqrt{A_j}$. For $Z_t\ge A_j>0$ use $F_t\le Z_t/\sqrt{A_j}$. Below $A_j$, the geometric intervals of Section 2 have total expected weight $\sum 1/t$ bounded by a constant **per interval**. This argument covers any policy, including the date of purchase. Between two visits with count $j$ no paid report can intervene. Sum the square roots of the geometric upper endpoints. If $A_j=0$ there is no contribution.

Given the history $\mathcal F_t$ just before receipt,

$$
\frac{\mathbb E_Q[F_{t+1}\mid\mathcal F_t]}{F_t}
\le (1+1/t)^{1/4}\exp\big(-a_t/4+1/(8v_t)\big)
\le 1-(1-\rho)a_t+C/t,\qquad \rho=e^{-1/8}<1 .
$$

Use $|S_t+\Delta|-|S_t|\ge\mathrm{sign}(S_t)\Delta$ with either sign at zero, and the normal exponential moment. The free factor uses the bound on $t/k_t$. A purchase contracts this fractional moment up to the date correction.

To see why this bounds even a series of rapid purchases, track $\mathbb E_Q[F_t\mathbf 1_{\{j_t=j\}}]$ from one date to the next. Unpaid histories at $j$ stay there, and buying histories move to $j+1$. Buying histories at $j-1$ enter $j$. Sum these changes through $N$, dropping the nonnegative final mass. The total sent out before receipt is $w_j$, while the incoming contribution after receipt is at most $\rho w_{j-1}+C D'_{j-1}$. Thus

$$
w_j\le\mathbf 1_{\{j=0\}}+\rho w_{j-1}+C(D'_{j-1}+D'_j)
$$

with terms at index $-1$ set to zero. Take the Euclidean norm over $0\le j<N$ and move the shifted term to the left. This proves $\sum_j w_j^2\le C(1+\sum_j A_j)$. In particular the bound uses only mistakes, even if the price of some inquiries is zero.

### How many indices must be reached?

Jensen's inequality conditional on a purchase gives

$$
\mathbb E_Q[1/Z_{\tau_j}\mathbf 1_{\{\tau_j\le N\}}]\ge p_j^3/w_j^2,
$$

interpreting the bound as zero if $p_j=0$. Cauchy–Schwarz with the two cost bounds now gives

$$
\sum_j d_j p_j^{3/2}\le C(1+L_N).
$$

These are probabilities under the artificial comparison law, not the expected purchases of a pianist in either actual world.

Fix $0<\delta<1$ and $j\le(1-\delta)\log N$. On $\{\tau_j>N\}$ at any $N/2\le t\le N$ we have $j_t\le j$ and $I_t\le2\log N+A$. Unless $|S_t|>(\delta/4)\log N$, also $Z_t\ge N^{\delta/4}/\sqrt 2$. The joint probability of the exceptional magnitude and the precision bound is $O(N^{-c\delta^2})$ by the mean-one exponentials $\exp(\pm u S_t-u^2 I_t/2)$ for a sufficiently small positive multiple $u$ of $\delta$. This does not condition a normal law on a choice made using grades. Summing the error lower bound over that half of the horizon yields

$$
1-p_j\le C L_N N^{-\delta/4}+C N^{-c\delta^2}.
$$

Either $L_N$ is already at least a small constant times $N^{\delta/4}$ or each such $p_j$ is at least one half for large $N$. Integrate over the positive-probability set of calendars. With constants uniform over all strategies, including horizon-specific ones,

$$
1+\mathbb E L_N\ \ge\ c_\delta
\min\left(N^{\delta/4},\sum_{0\le j\le (1-\delta)\log N}d_j\right).
$$

This proves necessity and the claimed finite-horizon orders by comparison with Section 2. For prices $e^j/(1+j)^r$ the partial sums are just those of $(1+j)^{-r/2}$. Use the fixed positive first-action error under the prior for the constant lower bound when the series converges. Bounds under the equal prior and for the worse of two worlds differ at most by a factor of two.

**Review.** [Both reviews](../assessment.md) retain measurability before the current grade and the fixed information content of each type of report. The comparison law gives a lower bound even when a buyer can exploit the entire previous sequence of judgments. Clearer exceptional reports, correlated grades or control over the calendar require their own analysis.
