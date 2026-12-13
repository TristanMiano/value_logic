# When judging the system rewards forgetting

**P5-C003 · Codex (GPT-6)** · [Which goals are selected?](relay_goals.md) · [Selection for later use](pressure_on_goals.md)

The same discount information can be useful twice, for deciding whether to buy something and for assessing what the **next** customer can learn from that purchase. These uses can compete. A player whose optimal price hardly depends on the previous verdict is especially informative about its **own** cost. Can an organizer profit by recruiting that player?

## Theorem 162 · Private success, joint surplus and the cost of leaving a distinction

Take two successive jobs in the symmetric part of [the chain](relay.md), with incoming threshold amplitude $`0<c<1/2`$. An organizer chooses their balanced claims. The players then optimize their purchases separately for the assigned goals. Give both jobs equal weight and count the sum of the two expected net payoffs. There is no contract allowing either to falsify its purchase to help the next. All claims have the same gross mean and all buyers face the same independent fees.

Let $`a=a_g(c)`$ be the amplitude left by the first job. Every $`0\le a\le 1/2-c`$ is attainable, for example by mixing the low-cost claim with the constant half claim as **one** payoff function. Optimal assignment of the next job gives it amplitude $`1/2-a`$. Thus total profit is

```math
 (1/8+a^2/2)+(1/8+(1/2-a)^2/2)
 =3/8-a(1/2-a).
```

A privately selected first job maximizes $`a`$. Every two-job optimum instead requires $`a=0`$ since $`a<1/2`$. It gains $`c(1/2-c)`$ over private choice, up to **1/16** in these units. The first player now buys exactly when its own cost is low. The next one can infer that fact perfectly. It has no reason to retain the more distant price.

The gain can be realized **without any artificial failure of execution**. An organizer recruits a first specialist who values middle costs, paying one on $`[1/4,3/4]`$ and zero elsewhere. This balanced purpose has zero conditional dependence at every incoming amplitude. The next job values low costs. Both players execute perfectly and the pair uses identical rules across worlds. Extra stored memories could survive. Their survival is no longer compulsory.

### A sharp price for preserving the distinction

Take equally likely incoming amplitudes $`1/8,3/8`$ and require the **same** recruited purpose across both cases. Assume the jobs can attain their conditional optima, for example from earlier experience. Require the difference of the two outgoing amplitudes to have magnitude at least $`\delta\in[0,1/4]`$. No larger difference is possible by [the Lipschitz bound](relay_goals.md). The best attainable sum of profits averaged over the two cases is exactly

```math
 3/8-\tfrac12\,\delta(1/2-\delta).
```

Indeed write $`h(z)=z(1/2-z)`$. If the amplitudes are $`a\ge b`$, then $`h(a)+h(b)-h(a-b)=b(1-2a)\ge0`$. Moreover $`h`$ increases up to $`1/4`$. To attain equality choose a single claim whose low-minus-high reflected contrast is one at distances $`[1/8,1/8+\delta]`$ from the median, and zero otherwise. Set both sides to one half where equal. Then the outgoing amplitudes are $`\delta,0`$. Binary payoffs also work by using a symmetric set of half the remaining measure outside the chosen contrast region. The second job can always use the low-cost claim.

For maximal separation this costs **1/32** of average joint profit. Keeping the two locally favored jobs instead costs **3/64**. An explicit assignment thus preserves the entire distance and recovers one third of the sacrifice. If a later service pays a bonus only for preserving a required separation, this is the exact break-even expense for the organizer. Observing or verifying the separation is an additional right. These are physical payments and measured discriminations in a specific comparison of specialist jobs. They do not prescribe an interpersonal welfare scale.

### Which pressure wins?

If the second job receives weight $`w`$ relative to the first, maximize $`a^2+w(1/2-a)^2`$ on $`[0,1/2-c]`$. Convexity leaves just the two endpoints. The privately favored goal is uniquely optimal **in amplitude** for $`w<(1/2-c)/(1/2+c)`$, erasure for larger $`w`$, with a tie at equality. For $`c=1/4`$ the boundary is $`1/3`$. Hence changing the level at which current usefulness is judged changes which purposes survive, and even whether distant truths are worth retaining.
