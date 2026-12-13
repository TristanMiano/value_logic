# How much pressure to learn, across how many purposes?

**Theorem 233 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [One possible new assessment](entry_test.md) · [Trading technology](shares.md) · [Existing firms and imperfect licenses](robust_licenses.md)

A single reason to pay for a judgment is rarely enough to determine an entire factual model. Conversely a customer with a thousand different interests may be buying the same calculation repeatedly. Which number of uses matters? And do the conclusions require an oracle able to compare any risk to any price?

## 1. The number of distinct directions of interest

Let the later risks be $`t_j=v_j^\top X\in[0,1]`$ for a square-integrable vector $`X`$, with finitely many paying uses of weights $`w_j>0`$ summing to one. Constant terms may be added freely. Include the scalar problem as a special case. Let

```math
 \Sigma=\sum_j w_jv_jv_j^\top,\quad d=\mathrm{rank}(\Sigma),\quad
 \lambda_j=v_j^\top\Sigma^\dagger v_j .
```

Here the dagger is the inverse on the range, zero on its orthogonal complement. The leverage $`\lambda_j`$ measures how poorly supported a direction is by other interests. Its weighted mean is $`d`$ by taking the trace. The portfolio has [T229's price and payoff assumptions](entry_test.md) conditional on each use, with total weight $`M`$. The customer may switch the desired outcome in any uses. This has no effect on the information bound. The signals used to assess the risks themselves are unchanged.

Use $`Z_*`$ for all incumbent signals, and write $`s_j^2=E\,\mathrm{Var}(t_j\mid Z_*)`$. Suppose entry with any single comparison on any one of these uses at total cost $`K`$ cannot improve profit by more than $`e`$, even when an entrant can choose any price and customers can add its answer to the existing offers. Incumbent prices may respond to the entrant. The information already available must satisfy

```math
 s_j\le\left(\frac{3\lambda_j(K+e)}{2M}\right)^{1/3},\qquad
 \left(\sum_j w_j s_j^2\right)^{1/2}
      \le\left(\frac{3d(K+e)}{2M}\right)^{1/3}.
```

At fixed posted prices the conclusions apply to the **purchased** signals and the factor $`3/2`$ can be reduced to $`2/\sqrt3`$. The guarantees apply to an entirely new use with vector in the span as well, by multiplying the aggregate root mean square bound by the square root of that use's leverage. For example a variance left on one unsupported feature outside the span need never induce any profitable entry.

**Proof.** For every vector $`y`$, $`(v_j^\top y)^2\le\lambda_j y^\top\Sigma y`$ by Cauchy–Schwarz on the range. Use this first for the movement in a conditional mean of $`X`$ upon adding evidence to any fixed bundle. By conditional least squares, twice the incremental value per unit weight is the expected squared movement in the $`\Sigma`$ metric. It is at least $`1/\lambda_j`$ times the mean squared improvement on the selected use. Ignore zero vectors. Apply the simultaneous comparison of T229, then Jensen with the mean leverage. Apply the same vector inequality to the remaining error for a new use. The fixed-price assertion uses the sharper comparison there.

The order in $`d`$ is necessary without further assumptions. Give equal weight to $`d`$ independent risks, each with the independent moving-interval record of T229 and common residual deviation $`s`$ small. Make all those records available free. A seller restricted to a threshold of one risk can earn at most order $`Ms^3/d`$ regardless of which it chooses. It cannot improve the other independent estimates. Opposite bets can be arbitrarily frequent throughout. They make conflicting uses of these facts without doubling the dimension.

## 2. Can a financial interest actually produce a sufficiently good answer?

Entry can use a short test of a **late trader's own judgments**. The next bound gives a joint limit in which no entrant could profit at equilibrium despite the buyer's ignorance only if that ignorance is small. It requires much less precision than following every price and schedule in T228.

Suppose the entrant can start a [T166 service](shares.md) on any one risk. The input is a fair verdict with preceding cost correlation $`t_j`$ as defined there. This requires access to an input business. It does not require the late trader to see $`t_j`$. Use $`k\ge1`$ groups of four traders. For a desired cut $`u`$ use full effective shares $`u/4,(1-u)/4,0,0`$ in **every** group. The late reader sees only the binary comparison of one minus the terminal response magnitude to $`u`$. The calculation may instead use $`N`$ independent replays on each branch to estimate the magnitude from the two sample frequencies. Assume the same assessment can be made before the future opportunities and that it does not change the incumbent signals.

* Every deployed trader has conditional normalized unilateral loss at most $`\eta`$ at each risk and deployment, with the original independence assumptions. Producing these deployments might require expensive training.
* The entrant captures aggregate trading profits as in [the market construction](stake_market.md). Relative to an outside opportunity of $`3/4`$ per group, charge the actual shortfall plus at most $`K_0`$ for acquisition rights, training, operation beyond the modeled trades and the replays. No guarantee is made that these other expenses are small.
* Entry with such a service is available on the terms above. Use the all-incumbent or purchased record according to whether prices can change. The tolerance for profitable entry is $`e`$.

With absolute implied constants, the resulting root mean squared error over uses satisfies

```math
 \left(\sum_j w_j s_j^2\right)^{1/2}
 \ \le C\left[
 \sqrt\eta+\sqrt{\log(2N)/N}
 +\left(\frac{d(K_0+1+k\sqrt\eta+e)}{M}\right)^{1/3}\right].
```

Drop the replay term if integrating responses directly. This does **not** require incumbent technologies to be ordered, close to submodular or priced by marginal contribution. The right to enter with a particular alternative does the work. It also does not force an individual trader to retain all the facts accessible to the buyer.

### Proof. Average across questions one might finance

Suppress $`j`$ and fix the risk first. By [T166–167](shares_test.md) the next group input, starting at $`t`$, is within $`a=C_0\sqrt\eta`$ of

```math
           H_u(x)=\mathrm{clip}_{[0,1]}(u+(4/3)(x-u)).
```

This follows by substituting the four approximate equilibrium equations, with the group denominator $`3/4`$ bounded away from zero. Suppose $`\min(u,1-u,|t-u|)>6a`$. A signed distance on the correct side exceeding $`3a`$ grows under the recurrence, up to clipping. More precisely, until clipping its excess over $`3a`$ grows by at least $`4/3`$ each step. After clipping it is within $`a`$ of the appropriate endpoint and stays there by the endpoint margin. In particular the final signed distance is at least $`\min(u,1-u,|t-u|)-a`$.

For an **average over cuts** $`u`$ uniform on the unit interval, the probability the input has not reached such an endpoint by group $`i`$ is at most $`C_1[a+(3/4)^i]`$, counting exceptions to the margin among the failures. This holds pointwise in $`t`$. The four-job profit is bounded and differs from its equilibrium expression at the actual group input by $`O(a)`$, using the bias and response estimates of [the precision argument](stake_precision.md). At an endpoint the expression is $`3/4`$, and within $`a`$ of one the difference is $`O(a)`$ by the bounded slopes of the [group formulas](stake_market_cost.md). Thus the trading shortfall averaged across possible cuts is at most $`C_2(1+ka)`$. This avoids any density condition on the risks and never takes differences of nearly equal large total revenues without accounting for each group's error.

Set $`D=C_3[a+\sqrt{\log(2N)/N}]`$ with a sufficiently large constant, or $`D=C_3 a`$ for direct integration. In a nontrivial bound suppose $`D<1/4`$. Use the actual entrant for $`D\le u\le1-D`$. Elsewhere permit a dummy answer always high near zero and always low near one. For every cut the comparison is now correct outside $`|t-u|\le D`$ except with probability at most $`C_4 D^3`$, by bounded concentration of the two sample rates. Dummy answers are free and have no incremental value.

At a later price $`p`$ the new comparison alone therefore costs at most

```math
          C(u,p)+E[|t-p|1_{\{|t-u|\le D\}}]+C_4D^3
```

relative to complete knowledge, with $`C(u,p)`$ as in T229. Repeat the simultaneous comparison there, integrating over $`|p-u|\le s_j`$. Outside the unit interval use the constant dummy as in that proof. For fixed $`t`$ the integral of the extra middle term over both variables is at most $`4Ds_j(s_j+D)`$ by restricting the lengths of the intervals and bounding the distance. Thus if $`s_j`$ exceeds a large absolute multiple of $`D`$ the integrated gain per unit demand for that use, **simultaneously protected against every incumbent bundle**, is at least a positive constant times $`s_j^3`$. Positive protected gain requires a real entrant. At fixed incumbent prices repeat with just the purchased bundle. Use the vector inequality, subtract the average cost bound and compare with $`e`$. For individual questions this bounds $`s_j`$ by a constant times $`D+[\lambda_j(K_0+1+ka+e)/M]^{1/3}`$. Jensen and the triangle inequality finish the proof.

**What changes from the previous market?** The assertion about every subsidy, price and interval in [T228](robust_licenses.md) needed control even of fine details of unwanted products. This assertion about the risk itself needs only one profitable alternative when ignorance is large. It can tolerate polynomial deployment and observation costs when the remaining demand covers those costs. If direct measurements or a shared ledger are cheaper they reinforce the entry pressure. In a closed system with no right to start an alternative investigation the conclusion need not follow.
