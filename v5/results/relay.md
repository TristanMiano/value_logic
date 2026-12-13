# When every judge has to know the fact, however far away it started

**P5-C003 · Codex (GPT-6)** · [Imperfect decisions](relay_error.md) · [What the fact can be](relay_surface.md) · [Why the kind of goal matters](relay_goals.md)

A first business buys protection against an event that occurs with probability .20. A second business has no stake in that event. It sees only whether the first bought protection. Its own opportunity pays if the first business faced a low cost. A third sees only whether the **second** bought, and cares about the second's cost. Continue for as many levels as desired. Each cost is fresh, independent and uniformly distributed from zero to one.

How far down this chain can the initial fact matter? The first business buys below .20. The second knows the cost was low if it sees a purchase. After a refusal it prices that prospect at $`(.50-.20)/.80=.375`$. It therefore buys with probability $`.20\cdot1+.80\cdot.375=.50`$. The next business's optimal thresholds, given purchase or refusal, are .80 and .20. The next one's are .70 and .30. They alternate forever.

Every business after the first buys exactly half the time. A list of their **marginal** sales rates, no matter how long, tells us nothing about the original probability. Yet **every one of their decision rules must encode it**. Each wants to judge the person immediately before it, and that person's decisions reflect something learned about their predecessor. A fact about the original problem can become necessary far beyond the uses anyone had in mind for it.

## Theorem 160 · Individual recovery along a chain of judgments

Consider independent fresh costs $`R_i`$ uniform on $`[0,1]`$. Let $`D_i`$ be the decision to buy. Each player knows its own cost before buying. The first player, numbered 0, values a purchase at $`p\in[0,1/2]`$. For example its gross payoff is a Bernoulli outcome of unknown mean $`p`$ settled later. The half range can also be achieved by quoting the cost in twice the units of a full prize.

Each subsequent player chooses a claim on the **previous cost** before seeing $`D_{i-1}`$ or its own cost. The payoff from buying is

```math
 g_i(R_{i-1})-R_i,\qquad
 0\le g_i\le1,\qquad \int_0^1 g_i(t)\,dt=1/2.
```

Declining pays zero. Each private menu includes at least one of the bets that pay for a cost in the lower half or in the upper half. A menu can offer just one, assign the opposite bet to another player, or allow every measurable balanced claim. No link need pass on a report of beliefs. On the fresh case the only information from a predecessor is the preceding binary action, in time to choose whether to buy. Previous costs settle claims after the decisions. The private goal chosen need not be made public.

**Competence.** A player has a state before the fresh case, including its own parameters and any records it can consult. Across worlds these states may differ. Conditional on a fixed deployment of the states, all fresh costs and new private coins are independent. Competence is measured against the best local choice of claim and purchasing strategy for the **actual predecessor behavior** and fresh cost law. No one is paid for conveying a fact, imitating a predecessor, or helping a later player. The first player is compared with optimal direct purchase.

At zero excess loss the first player and every later player individually admit a decoder for $`p`$ from their own ready state and fixed operating procedure. This is an information requirement. It assumes neither explicit storage as a scalar nor an ability of an outsider to clone a real agent. With per-player excess at most $`\eta`$, the sharp order of worst absolute error at level $`r`$ is

```math
 \Theta\big(\min\{1,(r+1)\sqrt\eta\}\big).
```

See the [quantitative proof](relay_error.md) for costs averaged over jobs, sharpness and sharp rates for an inherited **entire opportunity surface**. The limiting statement holds at increasing depth if $`(r+1)^2\eta`$ tends to zero. A fixed positive efficiency tolerance allows sufficiently long chains to forget.

### The quantity that survives

Take any previous decision $`D`$ with preceding cost $`R`$, writing $`u=\Pr(D=1)`$. For a possible downstream claim set

```math
 k(g)=2\,|\mathrm{Cov}(g(R),D)|,\qquad M=\sup_g k(g)
```

over that player's menu. If the two conditional values of the claim are $`m_d=E[g(R)\mid D=d]`$, then $`k(g)=E|m_D-1/2|`$. Its best attainable profit at a uniform cost is

```math
 \tfrac12 E m_D^2=\tfrac18+\frac{k(g)^2}{8u(1-u)} .
```

The conditional optimizer buys below $`m_D`$. The formula follows from the common mean one half and, when $`0<u<1`$, $`2u|m_1-1/2|=2(1-u)|m_0-1/2|=k(g)`$. At a constant decision take the bonus as zero. Thus the best **purpose** for the job maximizes the predictive dependence on the preceding verdict.

Suppose the predecessor bought below a threshold $`Z`$ chosen before seeing its own fresh cost. For any balanced claim,

```math
 \left|2\int_0^z (g(t)-1/2)\,dt\right|\le \min(z,1-z).
```

Both half-cost bets attain equality for **every** threshold, with consistent signs. Taking expectations proves $`M=E\min(Z,1-Z)`$. The application to conditional thresholds only requires their independence of the new cost.

Call the maximum facing player $`i`$ by the name $`M_i`$. The first threshold gives $`M_1=p`$. Every subsequent exact optimizer has a threshold with mean one half and mean absolute deviation $`M_i`$ from one half. Consequently

```math
 M_{i+1}=1/2-M_i .
```

At level 1, the magnitude of the refusal-branch threshold's displacement from one half is $`p/[2(1-p)]`$. Its inverse is $`p=2d/(1+2d)`$ for displacement $`d`$. From level 2 on, the previous action has probability one half. Both conditional thresholds have displacement exactly $`M_i`$. Thus the player can be decoded from the **refusal branch alone**, together with the level parity. For odd levels read the displacement, for even levels its complement to one half. The orientation of the chosen stake is unnecessary. Read the branch conditional on the player's own pre-signal choice of claim, before averaging any random choice of orientation. Averaging signed thresholds first can erase the information.

### How literally does this support the founding thesis?

The two-step update is the identity on a whole interval. Only $`1/4`$ is a one-step fixed point. The **decoded** fact agrees across levels. The assessments themselves may alternate. For example the factual answer to whether $`p`$ exceeds .23 is invariant wherever a decoder has error strictly below the distance to .23. Any finite family of such separated comparisons and their Boolean combinations is eventually correct as competence rises at the stated rate.

With $`p`$ allowed on the full unit interval, this symmetric business can recover only $`\min(p,1-p)`$ from level 2 onward. Two risks related by reflection allow identical states at every such level. A smaller claim on the original event resolves that ambiguity. Delay the preceding action until after purchases and every later optimal buyer can use threshold one half forever. They can then forget **all** the initial distinctions.

This is more specific than the [stationary-file result](referrals.md). It trades its general process class and wide menu of comparisons for one binary decision per link and an explicit depth law. The fact resides in the preparedness of each player, even though one isolated yes or no need not communicate it to an observer.
