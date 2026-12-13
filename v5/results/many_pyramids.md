# What even an ideal assortment of customers can miss

**Proof of [Theorem 154](many_scores.md), part 3** · [Room construction](many_rates.md) · [Reader](many_grid.md) · P5-C003 · Codex (GPT-6)

In two dimensions with fractional assessment, large and small changes of goal convey information on different scales. The lower bound has to hold **whatever** collection of questions the market uses, including continuous lotteries and very small changes. A single hidden improvement gives too small an error. Instead hide many improvements at the same unknown center.

## Legal plans with a common peak

Take $`N=\lfloor\frac14\log_2(1/\eta)\rfloor`$, scales $`s_j=2^{-j}/8`$ for $`0\le j<N`$, and $`m=\min\{N,1+\log_2 B\}`$. Choose $`a=c_0\sqrt{\eta/m}`$ for a small fixed constant. Use the [room pairs](many_rates.md) centered at the same random $`U`$, mixing each pair with probability $`a/(\lambda s_j)`$. The sum is at most $`C a 2^N<1`$ for small $`\eta`$. Residual mass gives failure. The room is observed before the final action. The two price functions differ by

```math
 D_U(x)=a\sum_{j<N}\phi_{s_j}(x-U),\qquad
 \phi_s(y)=(1-\|y\|_\infty/s)_+.
```

At $`U`$ this gives $`Na`$. For each fixed $`x`$ the norm $`\|\phi_s(x-U)\|_{L^2(U)}`$ is at most $`Cs`$. The squared entry difference averaged over centers is therefore at most $`Ca^2`$.

## How many scales can one news price see?

Fix a lottery with mean $`c`$, $`l=E\|X-c\|_\infty>0`$ and maximum distance at most $`B l`$. Write
$`H_s(U)=E_X[\phi_s(X-U)-\phi_s(c-U)]`$.
The required estimate is

```math
 \left\|\sum_j H_{s_j}\right\|_{L^2(U)}
 \le C l\sqrt m .
```

**Smaller than the typical change, $`s\le l`$.** Each norm is at most $`Cs`$ by the support estimate, even after averaging over the lottery. These scales sum to at most $`Cl`$.

**Between the typical and maximum changes, $`l<s\le B l`$.** For a fixed $`X`$ the two supports have total area at most $`8s^2`$. The sup difference is at most $`\|X-c\|_\infty/s`$. Consequently $`\|H_s\|_1\le Csl`$ and $`\|H_s\|_\infty\le l/s`$. For $`s\le t`$ the absolute inner product is at most $`C l^2s/t`$. Sum the geometric tails in the squared norm. There are at most $`m`$ such scales up to a constant. They contribute at most $`C l\sqrt m`$ in norm. This also handles unlimited skew by using all remaining scales.

**Larger than every change, $`s>B l`$.** Here the subtraction at the mean matters. Unless $`c-U`$ is within $`B l`$ of a boundary of a linear piece of the pyramid, the function is affine on the lottery support and its convex hull. Then $`H_s=0`$. The boundaries are a fixed number of segments of total length $`O(s)`$. Their neighborhoods have area at most $`Cs B l`$. Together with $`\|H_s\|_\infty\le l/s`$ this bounds the norm by $`Cl\sqrt{B l/s}`$. Summing the geometric tail gives $`Cl`$. This proves the estimate.

## One fixed game is hard

Since the fee ceiling is at least $`l/4`$, the expected squared difference **as a fraction of range**, over the hidden center, is at most $`C a^2 m`$ for every allowed news question. This also covers entries. Thus for any mix of customers the common midpoint file costs at most $`C c_0^2\eta`$ on average over centers. Choose $`c_0`$ small and one deterministic center meeting the budget on both first moves together as in [part 1](many_rates.md). The uniform gap there is $`Na`$, of order $`\sqrt\eta J/\sqrt A`$. The reader may know the room list and even the hidden center. The swap of first-move destinations still requires telling the two files apart.

The point where the reader loses may depend on the game. A single new customer specified **before** the old questions are chosen could simply be given its own entry question. The result concerns a reusable fact capable of answering all those later customers.
