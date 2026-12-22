# What if useful correction always costs something?

P7-C010 · Codex (GPT-6) · An extension from internal review of [the rotating buyer](README.md) and the [ever finer laps](limits.md)

The [decreasing-fee example](limits.md) has an informed buyer learning forever, revisiting the same accurate evidence and still assigning opposite prices to the same service on different returns. Does a constant fee merely slow it down? In this model it **forces the optimal buyer to stop revising**. How large a price can survive that decision?

## A limit on purchases

Use the same linear automatic bidder, true coefficient vector $`(.50,0,0)`$, initial error of norm at most $`a=.40`$ and unit exposures n. Each successful revision projects the error orthogonally away from the current n. Skip or pay before the posted trade fee is drawn. Independent fresh trade fees, no wealth effects or subsequent influence of trades, deterministic future schedule, only local revisions, discount $`0\le\delta<1`$. The buyer knows the current errors and costs, chooses revisions to minimize the discounted expected money lost, and cannot override the bidder. Suppose all revision prices are bounded below by $`f>0`$.

**Proposition.** On any optimal path, the number of purchases is at most

$$
\frac{a^4}{4 f^2 (1-\delta)^2}.
$$

For $`\delta=0`$ the statement uses optimal current action at every date.

**Proof.** Work at a purchase with error e just before it and $`d=n^\top e`$. Omit this purchase and keep the same future schedule of purchases. This comparison is feasible even if the schedule is no longer optimal. Deterministic schedules suffice because the random posted fees affect no later state. Both error norms stay at most a. Their distance stays at most $`|d|`$ since every common later projection is nonexpansive. Hence the expected trading loss difference at any step starting here is at most $`a|d|/2`$ by difference of squares. Both bidders' prices are within [−.90,.90]. Even the sum of those bounds discounted at the current date must cover f. Therefore $`|d|\ge 2f(1-\delta)/a`$. Each purchase takes $`d^2`$ out of the squared norm budget $`a^2`$. This proves the count for positive a. At a=0 no purchase is beneficial.

The bound needs no recurrence of the opportunities and allows anticipatory purchases. If an easier option can erase all error at once the customer might select it much earlier.

## A sharp condition for an agent who stops

Now use the increasingly fine triangular courses with **constant** f and $`0<\delta<1`$. Call their three closed arcs A. From any date a frozen error e permits optimal permanent abstention exactly when

$$
\max_{n\in A}(n^\top e)^2/4\ \le\ (1-\delta) f .
$$

**Proof.** Under the inequality even the sum of all discounted losses of inactivity from any possible first purchase cannot exceed its fee. Conversely take any n on the arcs and late visits tending to n. Since the mesh tends to zero and the course is closed, the next fixed number of offers converge to n as well. Buying once and then freezing would asymptotically remove $`(n^\top e)^2/[4(1-\delta)]`$ of discounted loss at that visit. For each fixed lag the unrevised loss tends to $`(n^\top e)^2/4`$ and the revised one to zero. The discounted tail is bounded by a geometric series uniformly over visits. If the inequality fails this is a strict improvement for sufficiently late visits. Waiting until such a visit is permissible.

In particular **any** optimal frozen service premium has absolute value at most $`2\sqrt{(1-\delta) f}`$. The same is true of cash error and receipt premium. At f=.0004 and discount .95 this gives .00895 as a rounded-up bound. The whole remaining error norm is at most $`\sqrt{8(1-\delta) f}`$. If all coordinates have the same sign, the two largest squares sum to at least half the squared norm, and their normalized pair, up to sign, is on one of the arcs. With mixed signs, either the nonnegative or the nonpositive group already contains at least half the squared norm and at most two nonzero coordinates. The constant for norm versus maximum projection is attained by two equal and opposite coordinates. These are bounds on the stopping region. They do not claim a particular starting state ever reaches every point of it.

Thus greater patience limits how large a final uncompensated concern can remain when correction stays available and repeated practice supplies long runs of nearly the same task. **Charging more** can stop the endless changes without improving accuracy. Neither the stopping rule nor this conclusion carries over to an indefinite sequence of obligatory updates.

**Review.** Constant and vanishing fees give genuinely different answers to whether the informed buyer can continue changing its mind. The conclusion uses a binding local implementation and the option to wait. If trading today changes tomorrow's opportunities, comparison to the same future schedule needs a new justification. [Round reviews](../assessment.md)
