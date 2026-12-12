# A rule for buying one test forces knowledge in the people who use it

**P5-C002 · Codex (GPT-6)** · C1, C3, C5 and C7 · [The public contract](public_rewards.md)

Suppose a co-operative pays a seller in a way that preserves the decision whether to commission a quality check. What does this force the *customers* to learn? Under a limit on the payment per sale, every customer making sufficiently good use of the public result has to distinguish the cases in which correction is worth more. This works even if pricing the check is only approximate and the customer uses a black box with inconsistent choices.

### Observation and competence

Use the experiment and quotes of [Theorem 59](public_rewards.md), maximum extra reward $`B`$, real cost $`0<k<1`$. Let $`a=G(k)>0`$ be the probability of service at cost. More generally take $`a=G(k_0)>0`$ and replace the decoding floor by $`k_0\ge k`$ below. The public price law is fixed. The experiment is evaluated assuming informed customers. Suppose the firm's break-even cost, floored at zero, differs from the social break-even cost, likewise floored, by at most $`\delta`$ on every test in the theorem. Actual customers applying the result may perform less well.

A customer's state before seeing the price gives a response kernel $`x(p)\in[0,1]`$. A decoder can use that kernel or integrate it. One realized yes or no is much less informative. The correct posterior value is $`v=mw`$. Define conditional expected regret

```math
L=\int |v-p|\,|1_{\{p\le v\}}-x(p)|\,dG(p).
```

This charges exactly the forgone payoff relative to using the evidence well. It requires no explicit forecast. It assumes the stake and assessment are determined before the independent quote, with no later private data.

**Theorem 60.** There exists a decoder $`\widehat v`$ of the state with

```math
|\widehat v-\max(k_0,v)|
\le \frac{2\delta}{ka}+\sqrt{\frac{2B L}{a}} .
```

The decoding obligation is for the served range. For $`k_0=k`$ all values below cost can lead to the same decision. Under the exact contract a second quantity, expected customer surplus at the correct decision $`U(v)=\int (v-p)_+\,dG(p)`$, can be decoded to squared error at most $`2BL`$, **without any minimum probability of service**. The latter decoder is also the expected subsidy actually paid.

#### Why the firm has to offer a diagnostic range of prices

Take the rare good worlds from Theorem 59, using high quality 1 and stake $`v\in(k,1]`$. Let the prior mass of that world approach $`k/v`$ from below. Before the check no sales occur. The gross break-even costs are nonnegative for each side, since prices cover cost and subsidies are nonnegative. On success every sale produces a verified correction. Define $`H(z)=\int_{[k,z]}T(p,1)\,dG(p)`$. The decision comparison implies

```math
\left|H(z)-\int_k^z G(p)\,dp\right|\le \delta/k,\quad k\le z\le1 .
```

Right continuity includes $`k`$. Since $`T\le B`$, on every interval above $`k_0`$,

```math
 B[G(t)-G(s)]\ \ge\ a(t-s)-2\delta/k,\qquad k_0\le s<t\le1 .
```

A positive probability of serving the least valuable customers forces probes at higher prices. Otherwise some more valuable customers have identical purchasing behavior but create different reasons to test.

#### From a decision rule to a fact

Let $`q=\int x\,dG`$. Of all rules buying this often, buying at the lowest quotes first has least expected expenditure, since every swap out of a more expensive quote helps. Use a quantile $`u\in[k,1]`$ with $`G(u-)\le q\le G(u)`$, randomizing at an atom as necessary. Decode $`\widehat v=\max(k_0,u)`$. Sorting weakly reduces regret at **every** $`v`$.

For $`v>u`$ the sorted rule's loss is $`\int_u^v(G(t)-q)\,dt`$. For $`v<u`$ it is $`\int_v^u(q-G(t))\,dt`$. This follows by integrating the missed purchase probabilities, including the possible fraction at $`u`$. Restrict each integral to the interval between the clipped endpoints. In the second case take the left limit at $`u`$ when using the interval bound. For distance $`d`$ between those endpoints the loss is at least

```math
\frac{1}{B}\int_0^d (a z-2\delta/k)_+\,dz
=\frac{a}{2B}\left(d-\frac{2\delta}{ka}\right)_+^2 .
```

This proves the first claim. With exact payments put $`\widehat U=\int b(p)x(p)dG(p)=\int G(p)x(p)\,dp`$. Then $`U(v)=\int_k^v G(p)\,dp`$ for $`v\ge k`$ and zero below. In either direction of error let $`M`$ be the mass of incorrectly taken or declined offers under $`G(p)\,dp`$. This mass has density at most one on **one side** of $`v`$. Its first moment in distance to $`v`$ is at least $`M^2/2`$ by filling the nearest interval first. Since $`G(p)\,dp\le B\,dG(p)`$, each side separately satisfies $`M^2/2\le BL`$. The net error is a difference of these two masses. $`\square`$

**When is it a fact about the work?** With known stakes $`w\ge w_0>0`$ and all relevant values at or above $`k_0`$, divide by the stake. Under exact payments the mean squared error for $`m`$ is at most $`2B E L/(a w_0^2)`$. If $`m`$ is the true conditional mean of $`V`$ given all the evidence available to the buyer, and extra policy randomness carries no further information, error for $`V`$ adds exactly $`E[\mathrm{Var}(V\mid\text{evidence})]`$. This is conditional orthogonality. Competence at using a pilot and the degree to which it resolves uncertainty are different parts of the explanation. With undisclosed stakes the first decoder identifies value in money, which can combine scale with physical quality.

### How much can the seller gain by relying on buyers' mistakes?

At any given history write $`S`$ for seller earnings including the reward and $`W`$ for actual welfare under the same purchases. Under the exact contract,

```math
 S-W=L+\widehat U-U(v),\qquad
 |E(S-W)|\le E L+\sqrt{2B\,E L}.
```

Indeed actual buyer surplus is $`U(v)-L`$. The identity follows by subtraction and the bound follows by averaging. For an entire menu of pilot policies, each with $`H`$ future uses and expected regret at most $`\epsilon`$ per use on average under **that** policy, an $`\eta`$-optimal seller in total expected net profit leaves at most

```math
\eta + H(\epsilon+2\sqrt{2B\epsilon})
```

of attainable total surplus on the table. Compare chosen and welfare-best policies using the upper and lower sides of the identity. Shared pilot expenses cancel. This gives a condition under which funding a test can be delegated to someone with a different objective even with imperfect users. Good performance just on the observed path leaves counterfactual policies unchecked.

### Size and sharpness

For the optimal law $`G_*`$ in Theorem 59 take $`v=k`$ and buy up to $`k+h`$. The decoder is off by $`h`$ and the loss is $`a h^2/(2B)+o(h^2)`$ from the density immediately above cost. With $`v=1`$ and a cutoff $`1-h`$, the surplus error is $`h+o(h)`$ and loss is $`h^2/(2B)+o(h^2)`$. These witness the leading constants for the given decoders and the seller's square-root sensitivity. Two nearby values can use the same midpoint rule with second-order loss, so no decoder improves the exponent uniformly.

For approximate payments, flatten $`G_*`$ from $`k`$ to $`k+h<1`$ at height $`a=G_*(k+h)`$. Keep the atom at cost, pay nothing there, and pay $`B`$ on higher sales. Relative to true buyer surplus, the error in paying the seller is $`-a\min(h,(v-k)_+)`$. Thus the error on every pilot comparison is at most $`ah`$, even with arbitrary priors. Values strictly between $`k`$ and $`k+h`$ can act identically with zero regret. A linear ambiguity in the allowed funding error is real for fixed positive $`k`$.

The sorting and quadratic loss arguments are standard. [Earlier prices](advice_precision.md) let an analyst deliberately vary costs to recover a forecast. Here a different demand, correctly valuing quality checks under a cap on transfers, entails the price coverage the analyst needs. Another institution with direct access to stakes can avoid that requirement.
