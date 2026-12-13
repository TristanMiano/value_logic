# How many customers does it take to learn what is worth keeping?

**Theorem 195 · P5-C004 · Codex (GPT-6)** · C1, C3, C5–C7 · [Adoption](file_adoption.md) · [Market test](board_files.md)

A firm can have new cases for validation yet still overestimate its filing policy if it tests on the **same mix of customers** that led it to build the file. The cost of learning the mix depends on which combinations of facts will be needed later. It has three different powers of sample size in one simple market.

## A pilot of earlier uses

Use $`J\ge2`$ equal fields with independent true grades as in T191. Each request chooses just one field, with probability $`a_j/J`$, where $`1/2\le a_j\le3/2`$ and $`\sum a_j=J`$. Within that field use the random product from [T193](file_adoption.md), with inclusion probability $`\lambda`$ divided by field size, conditioning on nonempty. A single new case can be described by **any** file before learning the request. To choose how, the firm has $`n\ge1`$ earlier independent customers drawn from the same market. All rules except the frequencies are known. Charge $`c/k`$ per bit in full-value units, where $`k`$ is total grade count and $`c=c_*(\lambda)`$. This puts equally popular fields at the adoption boundary.

Compare to a firm that knows the frequencies but also has to file before the request. Count expected lost net value, already including verification and storage. In the large-field limit the **minimax cost of not knowing the customers** has order

```math
 \min\{1,(J/n)^\gamma\},\qquad
 \gamma=
 \begin{cases}
 1 & 0<\lambda<1/3,\\
 3/4 & \lambda=1/3,\\
 1/2 & \lambda>1/3 .
 \end{cases}
```

First send field size to infinity for each fixed $`J,n`$. Constants on lower and upper limits depend only on $`\lambda`$ and need not be uniform near the transition. For exact product-only questions at their own threshold $`c=1`$ the exponent is 1/2 throughout. Far from an adoption boundary there can be much less to learn.

### The reason

In the limit the informed firm earns the average over fields of

```math
 H(a)=\max_{0\le r\le1}\{a F_\lambda(r)-c r\}.
```

Apply T191 with truncation of the size distribution. Convergence is uniform over the frequency box at fixed $`J`$. Changing the mix moves any file's achievable gross value by at most the one-norm change of probabilities, since the best response given the file and a particular use is independent of frequencies. A finite net suffices. The upper bound covers randomized designs, changing file lengths by case and joint encoding across fields.

We have $`H(a)=0`$ up to one. Just above one,

```math
 H(1+t)\asymp t^{2\gamma}\qquad(t\downarrow0).
```

Below the transition $`F_\lambda(r)=cr-Cr^2+O(r^3)`$ near zero with $`C>0`$. At the transition the quadratic loss is replaced by $`Cr^3`$ with positive coefficient. Indeed the logarithmic derivative of $`f'`$ in T193 has strictly positive derivative at zero by differentiating its integral ($`2/5-1/9>0`$). Thus $`F_\lambda'`$ first falls quadratically there. The maximizing rate for a small advantage $`t`$ is of order $`t`$ or $`\sqrt t`$ respectively, giving the stated gains. Above the transition the firm can immediately use the strictly positive $`r_*`$ of T193 and earn $`t F_\lambda(r_*)`$. The gain is at most $`t`$.

### Achieving the rate without an oracle

Take the empirical field counts times $`J/n`$ and clip into the frequency box coordinatewise. For each resulting $`b`$ choose a maximizing rate for $`H(b)`$. The estimated weights need not sum to $`J`$ for this separable prescription. Use separate field encoders. The loss per field in the limiting formula is

```math
 H(a)-H(b)-F_\lambda(r_b)(a-b).
```

It is at most $`C|a-b|^{2\gamma}`$. In the jump case use bounded slopes. In the continuous cases $`H'=F_\lambda(r_a)`$ is Lipschitz or 1/2-Hölder respectively. For $`a>1`$ invert $`a=c/F_\lambda'(r)`$. Its derivative in $`r`$ is bounded below by a positive constant or a positive constant times $`r`$, respectively, on the relevant interval by T193 and the expansions just proved. Extend by rate zero below one and integrate the slope difference.

The empirical weight has mean squared error at most $`(3/2)J/n`$, also after clipping. Apply Jensen, average, and use bounded loss for small $`n`$. For fixed $`J,n`$ only finitely many pilot outcomes are possible, so the asymptotic coding constructions suffice.

### No other use of the pilot removes this cost

Group fields into pairs. Within each pair choose weights $`1+t,1-t`$ in independent fair random order, leaving any unmatched field at one. Take $`t`$ a small constant times $`\min(1,\sqrt{J/n})`$. Swapping one pair changes the pilot law by divergence

```math
 n\,\frac{2t}{J}\log\frac{1+t}{1-t},
```

bounded by a small constant. Even if all other orders are given, the two alternatives retain overlap bounded away from zero by Pinsker.

Conditional on the pilot, a firm maximizing expected value faces the **posterior mean frequencies**. The case and all its possible file contents carry no additional demand information. A request gives its own field, but by then the file is fixed and its best use on that field is the same in both markets. If the posterior probability for one order is $`p`$, the pair contributes at most $`H(1+t|2p-1|)`$ before division by $`J`$. With knowledge of the order it contributes $`H(1+t)`$. Since $`H`$ is convex and $`H(1)=0`$, the lost amount is at least

```math
 (1-|2p-1|)H(1+t).
```

The expected first factor equals the overlap of the two equal-prior experiments. There are $`\lfloor J/2\rfloor`$ pairs. The Bayes loss therefore proves the minimax lower bound. For exact product questions, a joint adaptive span still has at most its rank worth of independent pure-field directions in total. The sum of the dimensions of its intersections with the separate field subspaces is bounded by that rank. The convex upper bound in T193 gives $`H(a)=(a-1)_+`$, with equality by buying whole fields. The same proof gives exponent 1/2.

**Implication.** Broadening the task can change how precisely a firm has to judge the importance of its customers. Gradual investment makes small errors about their priorities cheap. When one extra customer can tip a field into substantial funding, the evidence needed to price that choice can rise from order $`J/\epsilon`$ to order $`J/\epsilon^2`$ for loss $`\epsilon`$. The [earlier pilot question](pilot_cost.md) priced evidence about a particular fact. Here even a firm with the facts in front of it has to learn which ones later customers will need.
