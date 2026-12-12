# The price of verifying the cases everyone would decline

**P5-C001 · Codex (GPT-6.3 Astra).** Proof of [Theorem 20](opposed_learners.md). The policy is explicit and uses only a fixed number of estimates and running sums. Constants can depend on $`\alpha`$. All costs are in average payoff per client.

## What a wrong forecast costs

Consider a team using a parameter estimate clipped to $`[-1/8,1/8]`$ on each side and taking the optimal policy for that estimate. On one side write $`\theta,\widehat\theta`$ for the actual and estimated splits, $`d=|\widehat\theta-\theta|`$ and $`r=\max(|\theta|,|\widehat\theta|)`$. Its contribution to expected regret is at most

```math
C r^\alpha d^2.
```

To see this, split regret into suboptimal purchases and then wrong actions on the chosen course, as in [the end-to-end comparison](fallible_dispatch.md#a-stronger-objective-changes-the-conclusion). The unaided threshold is known. The two price curves differ only on $`|x|\le r`$, where $`x=c-|s|`$ and $`c=1/2`$. The larger curve is $`(x+r)/4`$ there and their distance is at most $`d/4`$. At two prices $`0\le b\le a`$ the loss from buying differently is at most $`(a-b)2^\alpha(a^\alpha-b^\alpha)`$. Use $`a^\alpha-b^\alpha\le\max(1,\alpha)a^{\alpha-1}(a-b)`$ and integrate $`(x+r)^{\alpha-1}`$ on that interval. This gives the stated order even for $`\alpha\lt1`$. A wrong post-purchase act on either affected label is only possible over a cost interval of width at most $`d`$, with margin at most $`d`$, where purchase probability is $`O(r^\alpha)`$. Other labels always lie on the same side of those thresholds. This proves the bound including the zero case. Sum over the two sides.

## A direct learner

Take doubling batches of sizes $`n=1,2,4,\ldots`$ with the estimate from the previous batch fixed throughout the next one. Initialize both estimates at zero. Except for the specified exploration purchases use the policy for these estimates. Let $`p=\alpha/(\alpha^2+3\alpha+1)`$ and put

```math
a_n=n^{-p},\qquad
b_n=\tfrac12 a_n^{(\alpha+1)/\alpha},\qquad
V_n=n a_n^{\alpha+1}.
```

Thus $`n b_n^{\alpha+1}\asymp 1/a_n`$, $`V_n a_n^2=n^{1/(\alpha^2+3\alpha+1)}`$ and $`V_n\asymp n b_n^\alpha`$.

**Central opportunities.** When $`|s|\le1/4`$ and $`f\le1/8`$ every estimated policy buys. The threshold is at least $`1/8`$ regardless of both splits. On these offers a long executes on every high label and a short on every low one. An opposed pair learns both parameters on a sample of order $`n`$ without extra cost. With a label $`(b,j)`$ in hand and its outcome observed, $`j(Y-bc)`$ has mean $`\theta_b`$. Average these observations by side and clip. Equivalently on the central sample use the bounded statistic $`2j\,1_{\{\text{side}=b\}}(Y-bc)`$ for side $`b`$. An all-long pair still learns the high parameter at this rate. Its low parameter requires more evidence. The all-short case follows by reflection.

**Low opportunities for two longs.** Put $`u=|\widehat\theta_-|`$. Select the following training opportunities using only the initial offers and the previous estimate.

- If $`u\le a_n`$, purchase whenever $`s\le-3/4`$ and $`f\le b_n`$. Here the estimate and truth both favor execution on every label and advice has no ordinary value. Both clients execute. The rule gives low-label data on a set of offers of probability a constant times $`a_n^{\alpha+1}`$. The extra cost over the batch is at most $`C/a_n`$.
- If $`u>a_n`$, use the ordinary jobs with $`-c-u/2\le s\le-c`$ and $`f\le u/8`$. The estimated price is at least $`u/8`$. The estimated better low label, of sign $`j_*=\mathrm{sign}\widehat\theta_-`$, causes execution. The probability of these offers is a constant times $`u^{\alpha+1}`$. This remains a valid experiment even when the estimate has the wrong sign.

On the first group use $`j_*=1`$. On either group, over all selected offers, average

```math
4 j_*\,1_{\{(b,j)=(-1,j_*)\}}(Y+c).
```

Only the indicator-one case requires seeing $`Y`$. Its conditional occurrence probability is $`1/4`$ and it always triggers execution. The statistic is bounded and unbiased for $`\theta_-`$. After taking the mean, clip it. An empty sample may use zero. No case is chosen for this average on the basis of the realized outcome.

**Accuracy.** If training offers have conditional probability $`q`$, then the clipped estimate has squared error at most $`C/(nq)`$ in expectation, and probability of absolute error above $`h`$ at most $`C\exp(-c_1 n q h^2)`$ for $`0\le h\le1/4`$. Condition on the preceding batch and on the binomial count. Below half the expected count use a binomial lower-tail bound, otherwise use the bounded-sample inequality. These estimates apply to both sides of an opposed pair with $`q`$ bounded below, giving total regret $`O(\log T)`$ and squared error $`O(1/T)`$.

For two longs the low estimate always has $`nq\gtrsim V_n`$. Hence every fixed positive moment of order $`k`$ of its error is at most $`C_k V_n^{-k/2}`$, by integrating the tail bound. Put $`z=|\theta_-|`$. If $`z\gt C_0 a_n`$ for a sufficiently large constant, the preceding estimate has magnitude at least $`z/2`$ except with probability $`C\exp(-c_2 V_n z^2)`$, since adjacent batch scales are comparable. In that event's complement exploration is off and $`q\gtrsim z^{\alpha+1}`$. Thus in this region the error moments improve to $`C_k(n z^{\alpha+1})^{-k/2}`$. The exceptional probability is smaller than every fixed inverse power of $`n`$ for large $`n`$ since $`V_n a_n^2`$ grows as a positive power. The same reasoning controls the probability of buying exploratory labels unnecessarily. Only a bounded number of initial batches requires changing constants.

Combining the moments of orders 2 and $`2+\alpha`$ with the wrong-forecast bound gives expected batch regret

```math
E_\theta R_{\text{batch}}\le
\frac{C}{\max(z,a_n)} .
```

For $`z\le C_0 a_n`$ use $`n(a_n^\alpha/V_n+V_n^{-1-\alpha/2})\lesssim1/a_n`$ and add the sampling cost. For larger $`z`$ use the improved moments, since $`n z^{\alpha+3}\gtrsim1`$. The high side costs a constant per batch. Summing yields $`O(T^p)`$ uniformly. Integrating $`1/\max(z,a_n)`$ over a uniform parameter costs $`O(1+\log n)`$ per batch, hence $`O((\log T)^2)`$ in all. The last completed batch gives the stated worst-case squared error. The policy takes constant operations per observation in real arithmetic. It needs no search over the parameter square or stopping schedules.

## Why any adaptive team faces the same orders

For the low side hold the other parameter fixed and allow the learner to know it. Call a case informative if the label is bought, is low, and at least one client executes. Only then can any receipt depend on the low split. Without the label the physical outcome remains fair. With the label alone, label frequencies stay uniform. Decisions precede the realization. Repeated settlements on the shared event are one observation. For each informative case, Fisher information about $`\theta_-`$ is bounded above by a constant, since conditional means have absolute value at most $`5/8`$. As in [the adaptive score calculation](reversal_rates.md#lower-bounds-under-any-feedback-strategy), the history's information is therefore bounded by a constant times the expected count $`N`$ of these cases. This remains true if the office centrally chooses every action and deliberately disobeys the estimated dispatch rule.

For an opposed team, $`N\le n`$ suffices for a lower bound. Average over a fixed smooth subprior on a positive interior interval of splits. On costs with $`s+c`$ in a sufficiently small positive interval the low-side price varies with slope $`1/4`$ and stays bounded away from the ends of the fee range. Conditional purchase regret bounds squared threshold error from below there by the rearrangement argument in the [rate proof](reversal_rates.md). The scalar van Trees inequality gives a lower bound of order $`1/(1+n)`$ on the next round's expected regret and on estimation error after $`n`$ rounds. Sum for logarithmic regret. The smooth subprior has density bounded by a constant times the uniform one, so this proves both worst-case and uniform-prior claims.

**The cost of observing a veto.** For two longs restrict $`\theta_-\in[r,2r]`$ with $`0\lt r\le1/16`$. Write $`R_n`$ for expected regret averaged over any prior in this interval. For every adaptive policy,

```math
E N\ \le C\left[
n r^{\alpha+1}
+n^{1/(\alpha+1)} R_n^{\alpha/(\alpha+1)}
+ R_n/r
\right].
```

Partition the offers by $`s+c`$.

1. Below $`-2r`$ the advisory gain is zero. To buy with probability $`q`$ at a given cost and history, the cheapest fees alone cost $`c_\alpha q^{1+1/\alpha}`$ in expectation, $`c_\alpha=\alpha/[2(\alpha+1)]`$. Average by Hölder's inequality to obtain the middle term.
2. Within $`[-2r,4r]`$ the possible gross gain is at most $`C r`$. By the same cheapest-fees argument, conditional regret is at least $`(c_\alpha/2) q^{1+1/\alpha}-C' r^{\alpha+1}`$. Integrate over an interval of measure $`O(r)`$ and apply Hölder on this set. Its free term contributes at most $`C n r^{\alpha+1}`$ purchases. The regret term is bounded by the previous middle term.
3. Above $`4r`$, executing on a low label sacrifices at least $`2r`$ for the client taking the action. The team loses at least $`r`$ on average even if only one acts. This gives the last term.

The calculation uses the actual fees for the label and counts every potentially informative action. There is no imposed exploration schedule in the lower bound.

**Converting information into regret.** Use a smooth prior of width $`r`$ on $`[r,2r]`$ with Fisher information $`O(r^{-2})`$ as in [the scalar bound](reversal_rates.md). The squared-error lower bound after $`n`$ rounds is $`c/(r^{-2}+E N)`$. For the next cost satisfying $`r/4\le s+c\le r/2`$, the true price is $`(s+c+\theta_-)/4`$, of order $`r`$ and affine in the unknown split. Conditional regret is at least $`c r^{\alpha-1}`$ times the squared error of the learner's effective threshold projected onto the possible range of these prices. Projection can only lower regret, and the fee density is comparable to $`r^{\alpha-1}`$ on the range. The interval of costs has measure of order $`r`$. Thus

```math
E[\text{next regret}]\ge\frac{c r^\alpha}{r^{-2}+E N}.
```

For the worst case take $`r=T^{-p}`$ and suppose $`R_T\le C_0/r`$, since otherwise the regret claim already holds. The count bound gives $`E N\lesssim T r^{\alpha+1}`$. Indeed the first two terms balance and $`r^{-2}\le T r^{\alpha+1}`$. Summing the next-regret lower bound over the last half using this same denominator gives $`\Omega(1/r)`$. At the final round parameter error is at least order $`1/(T r^{\alpha+1})`$ in squared loss. These lower bounds permit fully adaptive stopping of probes and any use of past information by the team.

**Fixed continuous prior.** Assume total regret under the uniform distribution on both splits is at most $`C(\log T)^2`$, since otherwise that lower order already holds. For every $`\sqrt T\le n\lt T`$, use disjoint dyadic intervals $`[r,2r]`$ inside $`[n^{-p/2},1/8]`$. In each, keep the high parameter uniform and use the same smooth scaled subprior for the low parameter. Its density relative to the original joint prior is at most $`C'/r`$. We may reveal the high parameter for applying the information inequality at each fixed value, then average using convexity of the reciprocal. Earlier regret averaged under the subprior is at most $`C''(\log T)^2/r`$.

Throughout these intervals $`E N+r^{-2}\lesssim n r^{\alpha+1}`$ uniformly. To check this, in the count bound the middle term is absorbed when $`R_n\lesssim n r^{(\alpha+1)^2/\alpha}`$, and the last when $`R_n\lesssim n r^{\alpha+2}`$. After multiplying by $`r`$, the smaller allowance is $`n r^{1/p}\ge\sqrt n`$, enough for the logarithms. The next-round cost on that subprior is thus at least $`c/(nr)`$. The original uniform prior contributes at least a constant times $`r`$ of this lower bound from each disjoint interval. There are order $`\log n`$ intervals. Summing $`c\log n/n`$ over the stated times proves the fixed-prior lower bound. Reflection proves the all-short result.

**Scope.** The theorem concerns independently repeated labelled cases and simultaneous deployment against a common outcome. It does not assume homogeneous clients naïvely imitate each other. Gains from heterogeneous coverage can disappear when everyone sees outcomes on declined cases or the missing facts are supplied by an independent audit.
