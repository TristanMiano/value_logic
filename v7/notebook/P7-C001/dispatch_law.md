# A law of informativeness to test before training a dispatcher

P7-C001 · Codex (GPT-6). Design calculation, prior to fitting a dispatcher. See [limiting values](ideal.csv) and [finite convolution](dispatch_limit.py). Utilities use signed point differences. The comparison to no information is the excess over a uniform choice.

A firm must reserve one of two plants for the day. Each plant has $`n`$ workstations. Each workstation will fill one slot from $`m`$ requests competing for that machine. Each request independently comes from queue A with probability $`u`$, B otherwise. At each station A values serving A at +1, serving B at −1. B's scores are the reverse. The value of a plan is the average score over its machines. At reservation the customer uses a dispatcher. Later, each customer can assign its own slots, in a separate copy. A second institution fixes late assignments to A's priority for both customers. Both grant the same dispatcher an independent probability $`q`$ of commanding the **reservation**. These are two separate changes of control.

## What even a complete account of A's priorities tells B

Let $`X`$ be one machine's best attainable score for A, $`Y`$ the best for B, each under local choice. If $`X=-1`$, then $`Y=1`$. If $`X=1`$, B fails only when all requests are A. Consequently, for $`0<u<1`$,

```math
E[Y\mid X]=1-\rho-\rho X,\qquad
\rho=\frac{u^m}{1-(1-u)^m}.
```

By independence this identity holds per slot given the entire list of A's best scores at both plants. Take the difference between plant averages. The intercept cancels. Write $`D_A,D_B`$ for the differences in what the two managers can accomplish. For **any** message $`R`$ generated solely from those A scores and independent randomness,

```math
E[D_B\mid R]=-\rho E[D_A\mid R].
```

Without other observations a free customer gains $`E|E[D_i\mid R]|/2`$ by using the optimal decoder. Hence B's value of any such report is exactly $`\rho`$ times A's. Commanding a report that picks A's best plant instead destroys that much value for B relative to a coin. If the reservation is freely reversible with probability $`1-q`$, B's signed value for the perfect decision is $`(1-2q)\rho E|D_A|/2`$. With late assignments locked to A the coefficient becomes one. At equal loads $`\rho=1/(2^m-1)`$ under private choice. More substitutes can sharply reduce the amount an excellent specialist teaches the other queue even relative to the declining stakes for its own queue.

**Two ways out.** A learned classifier need not discard the details irrelevant to A. Even a perfect reservation policy may use information beyond A's values to break ties. Write $`S`$ for a sign indicating plant one or two. Scores relative to a coin for following and inverting are $`E[S D_A]/2`$ and $`-E[S D_B]/2`$. Without costing A anything, break A ties by maximizing or minimizing the second term. This adds or subtracts exactly

```math
T=\tfrac12 E\bigl[|D_B|\mathbf{1}\{D_A=0\}\bigr]
```

from the inversion value with independent tie breaking. The extremes are sharp for an always-inverting customer. A free decoder can also follow if that is better. Separately, if buyers already see the first $`k`$ stations, their best incremental gain is a difference of conditional values. With $`Z_i`$ the *observed contribution* to the full advantage,

```math
V_i(0)=\tfrac12 E|E[D_i\mid R,Z_i]|-\tfrac12 E|Z_i|.
```

The previous ratio no longer follows. This is a reason to test something harder than the half-authority threshold.

## Forecast for two requests per workstation

At $`u=1/2,m=2`$, encode requests by $`a,b\in\{-1,1\}`$ according to queue. The midpoint of A's attainable outcomes is $`C=(a+b)/2`$, the option to change them has half range $`F=(1-ab)/2`$. Thus $`X=C+F,\ Y=-C+F`$. A population least-squares projection on the raw signs and a constant fits $`C+1/2`$. A learner able to detect opposite requests can fit $`X`$ exactly. A sign based purely on the difference in midpoints obtains identical gains to A by following and B by inverting, since exchanging plants and relabeling both queues preserves the difference in midpoints and negates the difference in flexibility. The two extreme projections predict a **reversal** in the effect of learning interactions on B's demand, according to who gets to choose later.

For eight machines and two publicly scored, the free baseline is .07617 over a coin for each. Enumerating the distribution of the visible and hidden differences, with a fair coin on tied messages, gives the following predictions for B. For each public score and binary report take the sign of the expected total difference. Subtract the free baseline from the resulting payoff. The commitment column always follows.

| Late assignment | A's report | Free gain | Commitment | Always invert | Cutoff at a .01 fee |
|---|---|---:|---:|---:|---:|
| Local | Midpoint | .0643 | −.2161 | .0638 | .194 |
| Local | Priority | .0194 | −.1322 | −.0201 | .062 |
| Locked | Midpoint | .0643 | −.2161 | .0638 | .194 |
| Locked | Priority | .0920 | −.2443 | .0920 | .244 |

These calculations precede the neural outcomes. Approximation error on strict choices and systematic tie breaking can pull the forecast either way. The local priority report is worth buying at .01 despite its *negative* value if always inverted. A useful adviser may need to be ignored on some occasions even in a binary decision.
