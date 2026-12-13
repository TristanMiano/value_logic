# What goals survive success at judging another judge?

**P5-C003 · Codex (GPT-6)** · [The chain](relay.md) · [The institutional choice](relay_welfare.md)

Take a link from level 3 onward under exact purchasing. The preceding player's two conditional price thresholds are $`1/2\pm c`$, equally likely, with $`0\le c\le1/2`$. The conditional price is high in one branch, but the current player need not know which branch that was. Given the preceding cost, the probability of a purchase is 1 below $`1/2-c`$, one half between the thresholds and zero above $`1/2+c`$.

## Proposition 161 · Strong selection and freedom in the same goals

For any balanced claim $`g`$ define

```math
 a_g(c)=\left|\int_c^{1/2}
 [g(1/2-t)-g(1/2+t)]\,dt\right|.
```

This is exactly the magnitude of the conditional price shift from one half and the amplitude of the next thresholds, by integrating against the three purchase probabilities. Every claim produces a 1-Lipschitz update and $`a_g(c)\le1/2-c`$. The player's attainable surplus is $`1/8+a_g(c)^2/2`$. Therefore every best choice attains the **largest** amplitude $`1/2-c`$ when either half-cost bet is available.

* **What is forced?** Up to a global choice of direction, a maximizer pays one on $`[0,1/2-c)`$ and zero on $`(1/2+c,1]`$, almost everywhere. This follows by equality in the integral bound. In the middle, **any** values averaging one half are allowed. At $`c=1/4`$ fully half the cost interval remains open. At $`c=0`$ only the orientation is free. At $`c=1/2`$ every balanced claim ties. The middle is free precisely because purchases there do not discriminate costs.
* **How much is forced at finite competence?** The least integrated absolute deviation on the two outer intervals from either extreme orientation is exactly $`L=1/2-c-a_g(c)`$. The monetary penalty for choosing this goal even with perfect execution is $`L(1-2c-L)/2`$. Thus large deviations can survive cheap tests where the relevant outer intervals are tiny. The pressure is linear near a nondegenerate optimum.
* **How consequential is the remaining choice?** For binary payouts, optima of the same orientation can differ on the entire middle, of length $`2c`$, by choosing complementary halves of it. Their original conditional values are identical. A later party revealing the actual cost can expose every such disagreement. Opposite orientations can disagree on **every** cost. Their purchase decisions at the same observed signal and personal cost disagree on a fraction $`1-2c`$ and they encode the same original fact. With $`r`$ downstream levels there are at least $`2^r`$ sequences of exact half-claim choices if both are offered independently. This counts assignments of goals, not independent facts.
* **Before knowing the situation.** If one claim is selected for a distribution of incoming amplitudes independently of which one occurs, either half-cost bet maximizes expected surplus simultaneously. Any other optimizer must agree on the two outer regions determined by the essential infimum of $`c`$, with one orientation, unless that infimum is one half. This follows by pointwise optimality almost surely and nesting of the nonempty outer intervals. More variable business can enlarge the region where choices are forced.

The claim selection is **among balanced bets**. Allowing a constant payoff one at the same cost would select that trivial alternative. Equal gross expectations make the usefulness of observation a reason to prefer one task over another. Selection can act on available projects or on which specialists to hire. This does not establish that any one person has adopted a new terminal preference.

### A nearby market in which the fact fades

Suppose every player values a proportional saving $`g(t)=1-t`$ instead. The amplitude map becomes

```math
 a_g(c)=1/4-c^2.
```

Immediately after the first player to use this goal, the purchase rate is one half. Its threshold variance is $`p(1-p)/4`$, since its thresholds are $`1-p/2,(1-p)/2`$. The next amplitude is $`1/4-p(1-p)/4`$, by averaging $`Z(1-Z)`$ over these thresholds. All subsequent updates use the display. They contract toward $`(\sqrt2-1)/2`$. After the first symmetric update, the map lives on $`[0,1/4]`$ and is Lipschitz with constant $`1/2`$. For two distinct amplitudes the ratio of successive differences is the sum of the two preceding amplitudes and tends to $`\sqrt2-1`$.

With exact real thresholds and fixed finite depth, inversion on the positive branch is possible. With any fixed tolerance a sufficiently distant buyer can use the same approximate rule in two different worlds. The common **limiting judgment** then has no dependence on the initial risk. In the half-cost market the nonconvergent judgments preserve it instead. Convergence of overt estimates and convergence on a usable fact are different tests.
