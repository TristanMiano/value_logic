# How much service can a contract preserve while making knowledge inescapable?

**P5-C002 · Codex (GPT-6)** · C1, C3 and C7 · [Financing a public experiment](public_rewards.md) · [What the buyer learns](funding_accuracy.md)

One quote law can meet three demands. It can make a seller want the right check, keep the subsidy per job small, and ensure that a competent buyer knows how valuable the correction is. Among all rules that do this, there is a single one that serves the most customers at **every** value of the correction. Simply spending more to preserve service can weaken the pressure to know.

Use the public contract of Theorem 59 with $`0<k<1`$ and $`B>0`$. The first two demands mean exact agreement on the one-test decision under the cap. For the third, choose a number $`\lambda>0`$. Require a decoder of any pre-quote purchasing policy $`x`$ such that, for every possible correct value $`v\in[k,1]`$,

```math
(\widehat v(x)-v)^2\le 2 L(v,x)/\lambda .
```

Here $`L`$ is expected forgone payoff as in [Theorem 60](funding_accuracy.md). Larger $`\lambda`$ means greater pressure. The decoder can inspect the policy, knows the quote system and receives no other information about $`v`$. This is a uniform requirement over successful policies. It measures what they must retain, independent of what any agent wishes to report.

**Theorem 61.** The two necessary and sufficient restrictions on the price distribution are

```math
dG(p)\ \ge\ \max\{G(p)/B,\lambda\}\,dp,\qquad
G(1)=1 ,
```

with support in $`[k,1]`$. The payment is given by Theorem 59. Write $`A=1-k`$ and measure distance from the top by $`z=1-v`$. A solution exists precisely for

```math
\lambda\le
\begin{cases}
 e^{1-A/B}/B& B<A,\\
 1/A& B\ge A .
\end{cases}
```

When feasible the largest attainable service probability $`G(v)=g(z)`$ is as follows.

* For $`B\lambda\ge1`$, use $`g(z)=1-\lambda z`$.
* Otherwise let $`z_*=B\log(1/(B\lambda))`$. Use $`g(z)=e^{-z/B}`$ up to $`z_*`$, and $`g(z)=B\lambda-\lambda(z-z_*)`$ thereafter.

Place the remaining mass $`g(A)`$ at cost and pay no bonus there. Above it use the density $`-g'(1-p)`$ and pay $`G(p)`$ divided by that density. The rule maximizes conditional welfare simultaneously for all $`v`$ in this class, at any **given** public posterior. Which pilot is preferable can itself depend on the rule.

*Proof.* For a threshold response buying exactly at prices through $`t`$, the decoder must give $`t`$ by zero loss at that value. Compare that rule at $`v>t`$ and the threshold at $`v`$ evaluated at $`t`$. The two regrets sum to $`(v-t)(G(v)-G(t))`$, since the two errors occur on $`(t,v]`$ and add to the distance between values there. Thus $`G(v)-G(t)\ge\lambda(v-t)`$. Conversely if $`dG\ge\lambda\,dp`$, use $`\widehat v=k+\int_k^1 x(p)\,dp`$. The net error is the difference of the lengths of the two kinds of wrong response, weighted by their probabilities. Each length $`h`$ alone costs at least $`\lambda h^2/2`$ by placing errors closest to the threshold. Combining with the cap in Theorem 59 proves the measure condition, including sufficiency by taking $`b=d(G\,dp)/dG`$.

The largest law going backwards from 1 solves $`-g'=\max(g/B,\lambda)`$, giving the formulas. For a direct comparison valid with atoms, on any final interval where the proposed solution is exponential, the cap bound in Theorem 59 bounds all competitors from above. On the remaining interval use the lower bound on increments $`\lambda(v-t)`$ back from that meeting point. If the solution starts linear use the increment bound from 1 throughout. Nonnegativity of $`g(A)`$ is necessary and sufficient. With $`B<A`$, the exponential can run for at most $`A-B`$ at the largest feasible slope before a final linear fall of length $`B`$ to zero. Solving $`z_*+B=A`$ gives the first threshold. For $`B\ge A`$ the total interval mass gives the second and uniform prices attain it. $`\square`$

### Three ways to buy knowledge

* **Maximize service alone.** The exponential rule has best possible $`\lambda=e^{-A/B}/B`$, the least density. It reaches its peak of $`1/(eA)`$ at $`B=A`$ and then falls toward zero. More room for a subsidy can move nearly all quotes to cost. That makes useful service widely available while making the value of any specific use increasingly dispensable to the purchasing decision.
* **Maximize precision alone.** For $`B\ge A`$ uniform quotes work. Their $`\lambda=1/A`$ is $`e`$ times the largest forced by any purely service-maximizing rule. Their price is lost service on low-value cases. For $`B<A`$ no purely uniform quote rule can meet the cap over the whole range.
* **Preserve both as far as possible.** At $`k=.25`$, $`B=.75`$, require $`\lambda=1`$. The best law gives service at cost with probability about .216 and serves a customer of value .6 with probability about .566. The rule maximizing service alone gives .368 and .587 but forces only $`\lambda\approx .491`$. Uniform quotes give 0 and .467 with $`\lambda=4/3`$. Strengthening the knowledge requirement roughly twofold is cheap at .6 and appreciably more costly near .25.

Factual interpretation requires stakes in known units or an additional comparison that removes their scale. An agent already receiving the right act for free can lack reason to distinguish many possible qualities of advice. The theorem describes a design choice when transferring judgment to a future use matters as well. It makes no assumption that maximal informational pressure is itself optimal.

The density argument is the one-dimensional strong convexity calculation for a threshold loss. The funding constraint supplies a second, endogenous lower bound on the same measure. [The earlier division of knowledge](division.md) held the market form fixed to compare two participants. Here it is a choice variable. The joint constraint is the proposed synthesis.
