# When paying for improvement makes it profitable to lower the standard

**P5-C001 · Codex (GPT-6.3 Astra).** C1, C2 and C5. [The comparison against a fixed desk](fallible_dispatch.md) lets a dispatcher be mistaken. Here the organization can choose the comparison itself.

A service that supplies no news can still generate a market for advice. If the organization earns only the increase over its own baseline, it can choose the worse original dispatch and then charge for returning to the better one. Its purchase rule can reveal the true baseline **especially clearly**. Factual pressure and a useful reason to buy information can therefore come apart.

## Contract and optimal decisions

As before, a dispatch earns $`Y-s`$ rather than zero on taking the active alternative. $`Y\in\{-1,1\}`$ has mean $`m`$, the forecast $`X`$ is its conditional mean given the advice, and $`s`$ is uniform on $`[-1,1]`$. Here use fees uniform on **$`[0,2]`$** to include the gain over even a very poor decision. The organization sets its default for each relative cost **before** the fee is drawn. Its purchasing office then decides whether to pay the fee for advice. The score credits $`\beta\ge0`$ times the unaided payoff plus the net improvement whenever advice is bought. It can be implemented with a scored shadow default on cases sent for advice, since the event determines both potential dispatch returns. At $`\beta=1`$ this is actual net performance. At $`\beta=0`$ it rewards only measured improvement.

Write

```math
C(s)=E(X-s)_+,\qquad P(s)=E(s-X)_+,\qquad
H(s)=C(s)+P(s)=E|X-s|.
```

With optimal use of the advice, changing the default from decline to active changes the premium from $`C`$ to $`P`$, since $`C-P=m-s`$. The ordinary honest premium is $`G=\min(C,P)`$. The gain over the worse default is $`J=\max(C,P)=G+|m-s|`$. Optimizing the post-advice action always helps when it is used. Conditional on the relative cost, averaging over fees and optimizing purchases, the two attainable scores are

```math
V_0=C^2/4,\qquad V_1=\beta(m-s)+P^2/4,\qquad
V_1-V_0=(m-s)(\beta-H(s)/4).
```

**Theorem 15.** Use the better unaided default when $`H(s)\lt4\beta`$, the worse one when $`H(s)>4\beta`$. Ties in the score allow either. At $`m=s`$ the defaults are equally good. A competent default is optimal everywhere exactly when

```math
\beta\ \ge\ (1+|m|)/4.
```

In particular, crediting half the default performance suffices for every environment with these fees. This follows from the score difference and convexity of $`H`$, whose maximum is at an endpoint and equals $`1+|m|`$. Below the stated boundary a strict interval near the larger endpoint favors the worse default. For another continuous fee distribution with cumulative function $`F`$, the conditional break-even weight away from indifference is $`\int_G^J F(x)\,dx/(J-G)`$, by integrating the extra option surplus. The number one half depends on the contract.

**An empty service.** Set $`X=m=0`$ and $`\beta=0`$. The office buys whenever $`f\lt |s|`$, on a quarter of all jobs. Its mean credited improvement is $`E s^2/4=1/12`$. A competent unaided dispatcher would decline all advice. Relative to that dispatcher, lost net performance is $`E(|s|-s^2/4)=5/12`$ per job, including wrong defaults on the jobs left uncorrected. This is a real loss even if the fee itself is a transfer, in which case wrong dispatches alone cost $`E(|s|-s^2/2)=1/3`$. Restoring adequate credit for the default removes the demand for the empty service.

## How much truth survives the bad incentive?

Require a purchasing state, committed before the relative cost and fee are drawn, sufficient to implement the purchases. The separate operator choosing defaults may know the true experiment. The observer of the purchaser need not see those defaults or the eventual acts. Allow independent common policy coins, counted as available for simulating purchases. The buyer gets no other information about the realized case before purchase. Compare joint score with its maximum for this contract. Thus a proposed recovery from purchases has to work for every near-optimal choice of the hidden default.

**Theorem 16.** For every fixed $`\beta\ge0`$ and a positive lower bound on forecast variance, score regret $`\epsilon`$ implies recovery of $`m`$ from the purchasing state with expected absolute error at most $`C\epsilon^{1/3}`$. For $`0\le\beta\le1/4`$ even the variance condition can be dropped. For $`\beta>1/4`$ some uninformative services with different means admit identical optimal purchasing. The exponent is sharp in general for every fixed weight. Constants may depend on the weight and on the imposed variance floor.

*Proof.* For a given state and relative cost let $`w(s)`$ be the width of accepted fees in $`[0,2]`$, integrating acceptance probabilities. Set $`V_*=\max(V_0,V_1)`$. The buyer's width and the best possible choice of default incur at least

```math
D_\mu(w,s)=\min\left\{
V_*-V_0+(w-C)^2/4,\
V_*-V_1+(w-P)^2/4
\right\}
```

in conditional score regret. Sorting fees proves the quadratic term, as in Theorem 11 with the new density. An independently mixed default cannot improve a linear objective at fixed purchase probabilities. When randomness is shared, condition on that randomness first. The constraint on timing matters.

Fit the candidate forecast law minimizing the mean of $`D_\nu(w,s)`$ over relative costs. This continuous minimum over laws exists by compactness. To prove the guarantee it suffices to bound the integral of $`D_\mu+D_\nu`$ below by a constant times $`h^3`$ uniformly over widths, where $`h`$ is the distance between their means. The fitted integral is no larger than the true one, whose expectation is at most $`\epsilon`$.

**Low baseline credit.** Suppose $`4\beta\le1`$. Take whichever world has the larger absolute mean, at least $`h/2`$. On an interval of length $`h/8`$ next to its more distant endpoint, $`H-4\beta\ge3h/8`$ by the Lipschitz property. Its worse default has a premium close to $`1+|m|`$, and the better one costs at least a constant times $`h`$ in lost score because $`|m-s|\ge1-h/8`$. If the worse one is chosen, its premium differs from either premium of the other world by at least a constant times $`h`$. At the endpoint the two high premiums differ by exactly $`h`$ and the low premiums vanish. Each moves by at most $`h/8`$ on this interval. The quadratic penalties for a common width thus sum to at least a constant times $`h^2`$. Integrate to obtain the cubic bound. In this regime opportunities to improve a poor default can force the baseline into the purchasing record even if the signal does nothing.

**Greater baseline credit.** Let $`\tau=4\beta-1>0`$. For $`h\le\tau/4`$ look within distance $`h`$ of the true mean. For either mean $`b`$ we have $`|s-b|\le2h`$, and

```math
E|X-s|\le 1-bs\le1+2h
```

in that world, using the chord bound for absolute value on $`[-1,1]`$. The worse default sacrifices at least $`\tau|b-s|/8\ge |b-s|^2/4`$. Since the two premiums differ by $`|b-s|`$, either branch of the loss is at least $`(w-G)^2/8`$. The localized bump proof of [Theorem 11](advice_precision.md) used only the interval of radius $`h`$ about the mean, with both honest curves zero outside $`[-1,1]`$. It gives the cubic bound there with the true variance floor.

For larger separations compactness suffices. The integral of the pointwise minimum over $`w\in[0,2]`$ of the sum of losses is continuous in the two laws. It cannot vanish for distinct means. If either endpoint has $`H>4\beta`$ in a world, the optimal premium approaches that endpoint's value above one. The other world can match this limit only with its own high premium and the same mean. If neither world has such an endpoint, the chord bound implies strict preference for the better default throughout the interior except at indifference of the actions. Equality of the honest curves would then identify the mean by their peak, since the true service is informative. The minimum on any closed set bounded away from zero separation and with the stated variance floor is positive. This proves the upper bound. For $`\beta>1/4`$ take distinct means close enough to zero that both always favor honest dispatch. With $`X`$ constant at each mean the optimal paid demand is zero in both.

## How to miss a shift at small score loss

In each construction both worlds can use the same purchasing policy with regret at most order $`h^3`$. Each operator may separately choose an optimal default. Only the buyer is being decoded. Any stored representation sufficient for that common policy can be identical, giving a worst mean error at least $`h/2`$. For all examples the variance stays positive as $`h`$ tends to zero.

- **$`4\beta>1`$.** Use the [moving-mean example](advice_precision.md#two-worlds-at-the-limit) with both means sufficiently near zero. Both select honest defaults and the squared premium difference is of cubic order.
- **$`4\beta\lt1`$.** Fix $`4\beta\lt\alpha\lt1`$ and write $`a=2h/\alpha`$. In world 0 put mass $`\alpha/2`$ at each of $`-1,1-a`$ and mass $`1-\alpha`$ at $`h/(1-\alpha)`$. In world 1 put the endpoint masses at $`-1+a,1`$ and the middle mass at zero. The means are zero and $`h`$. The minimum of $`H`$ tends to $`\alpha`$, so both always choose the worse default at small $`h`$. In $`2J=E|X-s|+|m-s|`$ the two endpoint shifts cancel outside their short endpoint strips. The middle and mean shifts cancel outside the interval between 0 and $`h/(1-\alpha)`$. Everywhere the difference is $`O(h)`$ and its support has length $`O(h)`$.
- **$`4\beta=1`$.** World 0 has masses $`(1/8,1/8,1/2,1/4)`$ at $`(-1,-1+8h,4h,1)`$. World 1 has masses $`(1/4,1/2,1/4)`$ at $`(-1+4h,6h,1)`$. The means are $`3h,4h`$. Both switch from the worse to the better default at $`s=-1+4h`$. Indeed their absolute deviations there equal one and the chord from there to the right endpoint lies strictly below one in the interior. On the left they exceed one by direct substitution. The low-tail components have the same mass and first moment. Thus honest premiums agree from $`-1+8h`$ through $`3h`$, and again from $`6h`$ on. On the two remaining short intervals the corresponding premiums differ by $`O(h)`$ by the coupling moving the atoms. Aligning the two switch points is important, since an unmatched jump can reveal much more.

In each case the buyer can use one world's optimal threshold throughout. The other world's loss with its own default is the mean squared premium error divided by four. The construction is a test of the information present in the buyer, not of the total expertise required to pick the two different defaults.

**A consequential boundary.** In the low-credit regime the result depends on observing decisions at sufficiently high fees. For example, at zero credit with perfectly revealing binary advice, the smallest high premium is $`(1-m^2)/2`$. If all fees are below .30, every mean in $`[-.6,.6]`$ can have identical universal purchase. The defaults still differ. Revealing a few high offers or scoring absolute unaided outcomes changes what is recoverable.

This study concerns a cooperating organization maximizing a specified performance score. It makes no equilibrium assumption about a competitive advice market. A practical design can score a shadow default and audit actual outcomes in agreement cases. Crediting real work enough to prevent profitable worsening and preserving the opportunity to learn from new advice are separate design objectives.

**Exact checks.** [Piecewise rational integration](../notebook/P5-C001/benchmark.py) takes the union of all forecast, mean and incentive knots and optimizes the default inside each interval. For weights $`1/8,1/4,3/8`$ respectively the three constructions give common-policy score loss divided by $`h^3`$ of $`91/288,11/24,1/288`$ at each $`h=1/50,1/100,1/1000,1/10000`$. The same program separately checks the distribution of realized differences and the two absolute losses of the [mistaken desk](fallible_dispatch.md).
