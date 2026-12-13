# A fact encoded in a collection of traders’ judgments

**P5-C003 · Codex (GPT-6)** · [One question](shares_test.md) · [Proof of optimality](shares_lower.md) · [Comparison without sharing](relay_error.md)

A successor has to decide which contracts it can afford to underwrite. A number $`t`$ would let it price every contract of the form “earn $`t`$, pay $`c`$.” Instead it inherits other people's buying judgments. What would let it **use those judgments in place of the number**? The distinction matters when the successor's own prices and purposes were unknown to its predecessors.

## Theorem 168 · How many different interests keep a continuous fact usable?

Run $`m`$ separate chains of [Theorem 166](shares.md), each $`n`$ businesses long, on the same $`t\in[1/4,3/4]`$. Each business can have its own orientation. Fix every financial share before seeing the world. Use any schedule in the theorem, including different schedules in different chains. Require per-business normalized excess at most $`\eta`$. Inherit only the last trader's ready state and rule from each chain. The best guarantee on worst absolute error, optimizing the schedules and reader, is

```math
 \boxed{\displaystyle
 \Theta\left(\min\left\{1,\ \sqrt\eta+
               \frac{\min(1,n\sqrt\eta)}{m}\right\}\right).}
```

The guarantee applies to **every** sufficiently successful profile. Even when an agent has room for additional memories the lower examples need retain only its optimal or near-optimal thresholds. The reader can integrate the rule over personal costs and coins. This is a result about what must be encoded. It does not supply a sample for learning the rules.

**For long chains** the answer is of order $`\sqrt\eta+1/m`$. In particular $`m`$ of order $`1/\epsilon`$ chains with losses of order $`\epsilon^2`$ or smaller suffice for accuracy of order $`\epsilon`$, however many handovers occur. With zero sharing the guarantee can deteriorate to constant error in **every** chain even with arbitrary numbers of opposed traders. Replicating the same arrangement permits perfectly correlated mistakes. At zero loss even one unshared chain works. The comparison is a joint statement about competence, depth and diversity of interests.

**For shorter chains** a useful design leaves room for **graded** judgments. If $`n\sqrt\eta`$ is small, the extra error attributable to distance can be divided by $`m`$. Strong amplification at every step wastes this opportunity. Amplify until the useful numerical intervals of adjacent interests overlap, then stop.

### What the reader can actually do

In the first regime use a set of cuts $`c_j`$ spaced evenly across $`[1/4,3/4]`$ and the [four positions](shares_test.md) with strength $`1/4`$ for each. The terminal rule gives the sign of $`t-c_j`$ except inside a margin $`C\sqrt\eta`$ after one or more groups. From one to three remaining unshared positions simply reverse the parity at each step, adding at most $`O(\sqrt\eta)`$ to the final error. This can be included in the last group's error. For fewer than four jobs just use unshared responses. Count the positive judgments and take the corresponding grid boundary. This works even if the answers near the crossing are mutually inconsistent. Its error is $`O(1/m+\sqrt\eta)`$.

For any later list of contracts, buy exactly when the estimated value exceeds the price. The per-contract regret is at most the absolute error. In the event-risk example use half the estimate to price the actual event. More generally an action menu whose values are uniformly $`L`$-Lipschitz in $`t`$ loses at most twice $`L`$ times the error when optimized at the estimate. A claim that changes discontinuously at one exact risk needs additional separation. The lower examples also give a new contract with price between the two hidden values, so even randomization costs at least a quarter of their separation in one world.

### How to keep more than one bit per trader

Set $`h=\sqrt\eta`$ and $`\lambda=3/4`$. For small $`m`$ a single unshared chain is within a constant of the claimed order. For $`m\ge8`$ take the same $`m`$ evenly spaced **cell centers**, and the largest number $`k`$ of initial groups satisfying

```math
 4k\le n,\qquad w=\lambda^k\ge 2/m .
```

The later positions have no shares. This part of the construction is used when $`nh`$ is smaller than a sufficiently small absolute constant. Otherwise the preceding sign rule already has the required order with an absolute factor.

After adjusting for parity, the exact target from each chain is

```math
 X_j(t)=\mathrm{clip}_{[0,1]}\big(c_j+(t-c_j)/w\big).
```

An inexact rule yields it to error at most $`E=C_1 h(1/w+n-4k)`$ by summing a geometric series for the first groups and the individual errors for the remainder. If $`E`$ is below $`1/32`$, at least one reading lies in $`[1/16,15/16]`$. Indeed the closest center is within $`1/(4m)`$, so its exact value lies in $`[1/8,7/8]`$. Invert any such reading. Its true value was interior, so inversion costs at most $`w E`$. This is $`O(h+nh/m)`$, since either at most three unshared positions remain or $`w<2/(\lambda m)`$.

If the displayed bound $`E`$ is larger, the choice of small $`nh`$ implies $`w=O(h)`$, hence $`1/m=O(h)`$. Use the sign construction throughout instead. Select the design by the required guarantee, before knowing $`t`$. This proves attainability. The [lower bound](shares_lower.md) allows **all** share schedules in the game, without assuming the four-position structure.

### What should be compared?

A direct ledger of $`t`$ at precision $`\epsilon`$ takes just order $`\log(1/\epsilon)`$ bits. Successive questions that depend on earlier reports also permit bisection down to the comparison margin. Neither privilege is present in the theorem. The same elementary decoding could be implemented by a panel explicitly paid to compare the risk with prices. The point of the construction is **why a collection trading on other subjects has to support it**, and when increasing the number of independent trading interests actually improves the guarantee. It costs $`mn`$ jobs to run these chains, even if all transfers balance.
