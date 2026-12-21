# If choices are private, can the world alone reveal what matters?

P7-C008 · Codex (GPT-6) · [First test, allowing an interest in acts](endless.md) · [What a wire means](wire.md)

An election is repeated forever. Two parties offer the identical program. A voter could care that one party keeps winning even though its actions make no difference to the results the voter experiences. Now suppose the only things that could matter to the voter are among those results. Can the prospect of a lasting difference still explain the voter's judgments? What if the effect on results is tiny but it happens time and again?

The answer turns on how much **evidence of a change in the world** successive choices can leave, including through variations in risk. Infinite repetition of a real difference can still leave too little. And a choice equally good for the agent can matter more to the inference than an extremely expensive sacrifice.

We keep the bounded prospective model of [Propositions 116–119](endless.md) throughout. We know all scores, including those of the actions, and all transition laws. The change is to what is allowed to count as an outcome. The bounded measurable payoff $`T`$ of the entire future can now depend only on **states**, never on past or future action labels, and must be invariant to deleting any finite prefix. The states must therefore be specified with care. If they include every action just taken this restriction has no force.

## Proposition 174 · Three exact tests using only the consequences

Recall that $`v(x)=\max_a P_a v(x)`$, with losses $`g(x,a)=v(x)-P_a v(x)`$. We ask when $`L=\limsup_t v(X_t)`$ is the **only** such explanation up to null sets under every intervention policy and start. It always works. At each state write $`G_x`$ for the convex hull of the transition rows of the zero-loss actions. Let $`f`$ be any fixed deterministic stationary choice of a zero-loss row $`p_f(x)`$. For two distributions on next states use squared Hellinger distance in the convention

$$
d(p,r)=1-\sum_y\sqrt{p_y r_y}
       =\tfrac12\sum_y(\sqrt{p_y}-\sqrt{r_y})^2 .
$$

For each of the following demands **uniqueness is equivalent to the indicated series being finite almost surely under every policy from every start**. In the first two series $`q_t=P_{A_t}(X_t,\cdot)`$ is the actual row chosen. Policies can be arbitrary. It suffices to test deterministic policies with memory.

**1. Every resolution of ties must attain the scores.** Sum the distance to the *nearest* mixture of zero-loss rows.

$$
\sum_t\min_{r\in G_{X_t}} d(q_t,r) .
$$

**2. At least one plan must attain the score from each state.** Sum the distance to the *furthest* such row.

$$
\sum_t\max_{r\in G_{X_t}} d(q_t,r) .
$$

**3. Only the suprema must equal the scores.** Allow a finite charge per unit of sacrifice. For some integer $`C\ge1`$, possibly different on each path, require

$$
\sum_t b_C(X_t)<\infty,\qquad
b_C(x)=\max_a\left[d(P_a(x,\cdot),p_f(x))-C g(x,a)\right].
$$

All summands are nonnegative. The third test concerns **available** actions, even those never taken on the path. The answer does not depend on how we selected $`f`$. These are mathematical criteria. Requiring all states, all prices and all policies is a serious obstacle to a routine statistical test.

In a finite system, uniqueness under free tie-breaking is automatic. For either other demand the test reduces to whether states offering **different optimal transition laws** can be visited infinitely often with positive probability. Indeed positive losses are uniformly separated and hence incurred only finitely often almost surely. Under the second demand, at a state with two distinct optimal rows the maximum distance is uniformly positive. Under the third, choose $`C`$ large enough to disregard every strictly costly option. Duplicating a label has no effect.

## Proof

By [Proposition 116](endless.md) every proposed explanation satisfies $`T\le L`$ almost surely under every policy. Equality holds on any attaining law, and for a policy within $`\epsilon`$ of the supremum,

$$
E(L-T)+E\sum_t g(X_t,A_t)\le\epsilon.
$$

We may fix all private random draws of a test policy, prove an almost sure statement for every resulting deterministic policy, then integrate. The same argument permits deterministic attaining or near-attaining plans, since we may select a realization with at least the average payoff. On a deterministic plan, from a known initial condition the state history determines the chosen rows. Specify arbitrary valid continuations off the support.

### Comparing two futures

Here is a useful elementary estimate. Start two state laws at the same state, with rows $`q,r`$ that can depend on the common state history. Stop both on a common rule, just before a transition would make the sum of $`d(q,r)`$ exceed $`\eta`$. We may stop earlier. Include the stop mark and extend stopped paths constantly. The two stopped laws differ on any event in probability by at most $`\sqrt{2\eta}`$.

Indeed, at finite depth the loss of affinity $`\sum_h\sqrt{P(h)Q(h)}`$ in extending a level of histories $`h`$ equals the sum of $`\sqrt{P(h)Q(h)}d(q_h,r_h)`$. Replace the geometric mean by the arithmetic mean and sum over levels. The cost under either law is at most $`\eta`$. Cauchy–Schwarz applied to differences of square roots gives the total variation bound. It extends to the full sequence, e.g. by approximating events by finite cylinder sets in the sum of the two measures.

### Sufficiency of the first two tests

Consider any deterministic test plan. Cut at a deterministic date $`n`$, condition on each past, and compare the rest of the plan with a greedy one starting at the current state. In case 1 choose the closest mixture at every future history, which can be implemented by randomizing at ties. In case 2 choose an attaining plan, greedy almost surely by the displayed bound. Complete it greedily off its support. Thus the sum of the respective distances is bounded by the remaining sum in the test. Both comparisons achieve $`T=L`$ almost surely.

On the event of no stop, $`T\ne L`$ has probability at most $`\sqrt{2\eta}`$ under the original law by the estimate. Here and below invariance to deleting the prefix lets us apply the comparison from the current state. Averaged over pasts the probability of stopping tends to zero as $`n`$ increases for any fixed $`\eta>0`$, by convergence of the series on the original paths. Send $`\eta`$ to zero.

### When two histories can actually be told apart

For necessity we need a single event visible in the states and invisible to an entire family of policies, **even if we forget the starting date**. Take a deterministic test plan from a given start with rows $`q`$. Let $`B_x`$ be either $`G_x`$ or a singleton consisting of one fixed greedy row per state. Suppose that with positive probability the sum of the distances to the nearest member of $`B`$ diverges.

At each state history of this plan choose a nearest $`p\in B_x`$. It maximizes $`\sum_y\sqrt{q_y p_y}`$. Existence follows from compactness of the finite mixing simplex and continuity. For every $`r\in B_x`$,

$$
\sum_{y:p_y>0}r_y\sqrt{q_y/p_y}
\le\sum_y\sqrt{p_y q_y}\le1.
$$

Differentiate the affinity toward $`r`$ from $`p`$. The negative parts of the difference quotients are bounded by $`\sqrt{p_y q_y}`$ termwise, so Fatou's lemma suffices on countable support. In particular $`q_y>0,\ p_y=0`$ implies $`r_y=0`$ for all such $`r`$, since a positive mass would give infinite right derivative.

From a specified prefix consider continuations with $`q_y>0`$ at every subsequent transition on which the running product $`Z=\prod\sqrt{p_y/q_y}`$ tends to zero. Under the test plan this happens almost surely where the remaining sum diverges. Indeed $`Z\exp(\sum d(q,p))`$, with sums and products through the same steps, is a nonnegative supermartingale since $`(1-d)e^d\le1`$. Under *any* law with conditional rows in $`B`$, the event has probability zero. By the inequality the reciprocal product, killed when $`q_y=0`$, is a nonnegative supermartingale there and cannot diverge. A transition with $`p_y=0<q_y`$ occurs with probability zero there.

Define the event $`E`$ on an arbitrary state sequence as follows. At arbitrarily late dates one can prepend **some** finite state history consistent with the initial state of the test plan to the suffix at that date, ending the prefix at the state starting the suffix, and obtain the specified continuation property. Only transitions of the suffix enter the product. There are countably many dates and prefixes. This is measurable and unchanged by deleting any finite prefix. It occurs with positive probability under the test plan, using its own actual prefixes and the preceding almost sure result simultaneously from every date. It is null under every start and every law with rows in $`B`$, by conditioning on the actual past at each date and trying the countably many possible artificial prefixes. A randomized greedy plan has conditional rows in $`G`$ even after its actions are hidden.

Consequently $`L-\mathbf1_E`$ works as a different purpose. When $`B=G`$ this proves necessity for case 1. For case 2, choose at each state two greedy rows $`r_1,r_2`$ realizing the diameter of $`G_x`$ in $`\sqrt d`$. They can be taken pure by convexity of $`d`$ in either argument. For any $`q`$ and $`r\in G_x`$,

$$
\sqrt{d(q,r)}
\le2\sqrt{d(q,r_1)}+\sqrt{d(q,r_2)} .
$$

If the sum of the maxima diverges with positive probability, the sum against one of these two fixed stationary rules diverges with positive probability. Apply the construction with that singleton. The corresponding rule attains the values everywhere. This proves necessity for case 2.


### Sufficiency with suprema alone

Compare a deterministic test policy with an $`\epsilon`$-optimal deterministic policy for $`T`$ from the state reached at date $`n`$. Along common observed histories call their losses $`g_q,g_r`$. For a fixed integer $`C`$ the squared triangle bound gives

$$
d(q,r)\le4 b_C(x)+2C g_q+2C g_r .
$$

Stop before the sum of the first two terms would exceed $`\eta`$ or the sum of the last term would exceed $`\eta`$. Thus the two stopped laws differ on any event by at most $`2\sqrt\eta`$. Under the comparison law the second reason has probability at most $`2C\epsilon/\eta`$ by the expected loss bound, also when computed predictably just before a choice. On paths that never stop, a gap $`L-T>\gamma>0`$ has probability at most $`\epsilon/\gamma`$ under that law. Transfer the union of these two events by the stopped estimate.

Under the test law the only other possibility to bound is that the **first** budget would be exceeded after date $`n`$. The sum of test losses is almost surely finite. Thus as $`n`$ increases the probability in question has limit at most the probability that $`\sum b_C`$ diverges. This bound holds after averaging over the histories used for the comparison. Send $`\epsilon`$ to zero for fixed $`C,\eta`$, let $`n`$ grow, then let $`C`$ grow and $`\eta`$ decrease to zero. The divergence probabilities decrease to zero by the criterion. Use all positive rational $`\gamma`$.

### Necessity with suprema alone

If case 2 already permits disagreement we are done. Otherwise we know that the total distance of the actual rows to $`p_f`$ is almost surely finite on **every** plan. Consider the prefix-insensitive state event

$$
F=\left\{\text{the sum of } b_C(X_t)
\text{ diverges for every positive integer } C\right\}.
$$

If the third criterion fails this event has positive probability somewhere. Set $`T=L-\mathbf1_F`$. Can an agent obtain the original scores for this new purpose?

Start at any state. In stage $`k=1,2,\ldots`$ choose an integer $`C_k\ge 2^{k+1}/\epsilon`$. Whenever $`b_{C_k}>0`$ take a maximizing action, otherwise follow $`f`$. End the stage once the accumulated distance of the chosen rows to $`p_f`$ **in this stage** reaches one. The total distance per stage is at most two, including the overshoot or a stage that never ends. Thus losses in it are at most $`2/C_k`$. On $`F`$ every stage must finish, since the chosen distances dominate the positive residuals and diverge if we stay at that stage. This would make total distance infinite, a null event by case 2. The total sacrifice is at most $`\epsilon`$ and $`F`$ has probability zero. This gives the original suprema for $`T`$ everywhere, as required. $`\square`$

## Cases that separate the answers

- **A real difference every day, yet only one possible purpose.** At dates $`n\ge1`$ the state records the date and the latest binary result. Two equally good actions give the next bit probability $`1/2`$ or $`1/2+\delta_n`$ of being one, independently conditional on the choice. Take a constant score. For $`0<\delta_n\le1/4`$ the distance between rows is between two positive constant multiples of $`\delta_n^2`$ by factoring a difference of squares. Every positive $`\delta_n`$ gives different consequences. With $`\delta_n=1/(4n)`$ even the weakest demand forces the same constant long-run assessment, though the expected excess count under always choosing the second option diverges. With $`\delta_n=1/(4\sqrt n)`$ there are different state purposes consistent with attainment. Free tie-breaking still determines one. The date is part of the state in both examples. The counts separate in expectation in both experiments. Only one admits an alternative purpose invisible to an optimal plan.
- **Separate the third criterion.** In [the waiting example](endless.md) a new absorbing exit every day costs less and less. Any plan can choose it at most once. The distance between the available rows remains one. The second sum is always finite, yet on the path of permanent waiting the residual in the third test tends to one for *every* fixed price per unit of loss. Here the different state purposes turn on the fate of someone who never exits.
- **A check against the action language.** If the next state always records the action just taken, the rows have disjoint supports across distinct actions. The first distance is one on losses and zero otherwise. The second is one on losses or ties and zero otherwise. The residual series can converge exactly if eventually the cheapest departure from $`f`$ is bounded away from zero, including the possibility of no departure. This recovers the action tests. Indeed if the lower limit of the departure price is zero, infinitely many residuals exceed one half for each fixed $`C`$.

## Relationship and limits

Cumulative conditional Hellinger distance is an established way of distinguishing infinite laws. Compare [Kabanov, Liptser and Shiryaev](https://doi.org/10.1070/SM1979v035n05ABEH001615) and [Vovk, especially §§2 and 6](https://www.probabilityandfinance.com/articles/19.pdf). The choice of a separating test by optimizing affinity over a convex family is closely related to [Goldenshluger, Juditsky and Nemirovski](https://www2.isye.gatech.edu/~nemirovs/HypothesesTesting_paper.pdf). The proposed contribution is the **inverse** criterion for controlled systems under three demands, including deleting arbitrary prefixes, alternatives invisible to every admissible continuation and the price of vanishing sacrifices. This is a new derivation here, pending independent review and a wider priority search.

**Review.** Limiting the language to what happens in the world can strengthen identification substantially even **without** exactly identical effects. A purpose is more than an equivalence class of immediate behavior in this model. But a unique one is still a consequence of the requirement that every local valuation derive entirely from prospects, in the stated units, with a bounded measurable assessment unaffected by deleting any finite experience. It does not identify what the voter actually thinks about while voting, or whether the results ought to be valued this way.
