# Why one should sometimes investigate too late to change the decision

P7-C014 · Codex (GPT-6) · [Market](value.md) · [Cost of learning the language](horizon.md)

In the earlier market an inspection bought early enough could both help today's order and teach the buyer how to question later orders. A postmortem is less versatile. How much should one value the right to inspect a failure **after it is too late to fix it**?

**It can replace the entire program of advance diagnosis by beginners. In another range of the very same model it creates a willingness to investigate where none would have existed.** After learning, access to the timely reports remains indispensable.

Change only the following. At the end of a day that customer feedback reveals was exceptional, the buyer may still buy its name for the lowest possible inspection price $c=\lambda/k$. The old order and receipts stay exactly as they were. Offer the right only on that occasion. Distinguish it from an ordinary archive one could consult repeatedly on later dates.

## Complete displacement before learning

For all sufficiently large $k$, at **every** discount factor in $[0,1)$ a buyer beginning without knowledge of the names will decline every timely inspection until the code is learned. Once the first exception occurs the buyer pays for its name exactly if

$$
h B_k>c=\lambda/k,
$$

where $h=\beta/(1-\beta)$ and $B_k=E[(z_1-C)_+]$ as [before](horizon.md). Prefer not to buy on a tie. If they decline this first postmortem they face the same problem again. If they buy it, their future optimal price for a timely report rises to $z_1$.

**Proof.** Consider the current decision conditional on any price on offer in the completely uninformed state. Compare *any* policy starting with a timely inspection now with an alternative that makes blind orders through the first exceptional day inclusive, then pays $c$ for that day and acts with the code learned thereafter. The alternative need not yet be the best waiting policy.

The field of possible names has size $k$ at entry, so the first inspection costs at least $c$ and has zero expected benefit for today's decision. Stop counting preliminary inspections at the first exceptional day inclusive or the clearance of all but one name, whichever comes first. Until then the same transition-count argument as [before](horizon.md) gives $N_2\le\cdots\le N_k$ for the expected discounted counts by number of possible names. Stopping even on an **uninspected** exception only removes opportunities to make transitions, so the inequality holds. With $N=\sum N_m$ we have $N_k\ge1$. The expected total of the current benefits is at most

$$
(N-1)\tilde z,\qquad
\tilde z=\frac1{k-2}\sum_{m=2}^{k-1} z_m=O((\log k)/k^2).
$$

This uses the zero current benefit at $k$ and the opposite order of benefits and counts below $k$. If all but one name are cleared before the first exception, credit the policy with expert opportunities from the next date through the exceptional date. This has expected incremental value at most $k B_k$ at clearance. Indeed the chance of reaching each next date without a previous exception decays geometrically with hazard $1/k$. Conditional on reaching a date, its type and price still have their ordinary laws. Include the exceptional date in the earnings calculation. The expected discount weight of the ordinary exit is $N_2/k\le(N-1)/(k(k-2))$.

After the exceptional day the alternative knows the code. No strategy can improve on this continuation. The largest possible saving on the postmortem is $c$ times the expected discount to the exceptional date. This weight is strictly below one for every $\beta<1$, since the first day can be ordinary. Combining the bounds, the proposed policy's gain over the alternative is strictly below

$$
-cN+(N-1)\left(\tilde z+\frac{B_k}{k-2}\right)+c .
$$

As $B_k\le z_1=O(1/k)$, the quantity in parentheses is less than $c$ for all sufficiently large $k$. Thus no timely inspection pays at entry, even when offered at the lowest possible fee. The finite inequality itself is a sufficient condition.

With no timely purchase the state cannot change except through a postmortem. The first such purchase costs $c$ and earns future gain $h B_k$ relative to never asking. If this gain exceeds the cost, deferring to a later occurrence strictly discounts a positive surplus. Otherwise no opportunity is worth using. ∎

The optimal extra value at entry with the new right is therefore

$$
\frac{(h B_k-c)_+}{k-(k-1)\beta}.
$$

The multiplier is the expected discount to the first opportunity. This makes the value of offering the right calculable by subtraction of the [original entry value](value.md). The right to hear about past mistakes can be worth buying even when the employer has **no preference for understanding the past**.

## Two comparisons to a stronger account of terminality

- At weights with $\lambda/k<hB_k<h_k B_k$ a buyer who otherwise never investigates now does. For a wide range of practical horizons, failure to give a useful reason can reflect *having to buy the name before knowing which day needs explanation*. Offering just the failed cases removes a factor approaching $k$ in the critical effective lifetime.
- For $h>h_k$ an observer counting only advance challenges before learning will see fewer under the more permissive institution. A preserved high bid for rent and a vanishing demand for timely evidence could look like greater independence of other purposes. The incumbent is actually waiting for an exceptionally informative occasion. Ask whether they would pay to hear the bad news after all stakes in the current order have expired. Then see if they use the answer next time.

**Review.** This is a decision to build a standard for criticism without a direct reward for the standard. The postmortem is available at the cheapest fee on an identified failure and the interpretation is stable for the entire future. Either condition can fail. Conversely if an ordinary record already includes both the answer and its name, the extra right loses its special value. What drives the result is control of access to informative combinations.
