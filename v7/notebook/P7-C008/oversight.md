# Who most wants honest supervision?

P7-C008 · Codex (GPT-6) · [The parent and the reviewer](motive.md) · [Prior work](antecedents.md)

An agent spends real resources on a judge who will tell it how its choices turned out. It helps more often as a result. Doesn't it thereby show it cared about the result all along? Consider a parent who chooses to be held accountable.

- Before knowing a cost the parent chooses an inspection rate $`s\in[0,1]`$ at price $`\lambda s`$, with $`\lambda>0`$.
- The parent privately learns the cost $`C`$ of rescuing its hatchling. It can save the hatchling for sure or leave it to die. Write $`X`$ for survival.
- Independently with probability $`s`$, the reviewer observes $`X`$. Otherwise the file is blank. The reviewer never sees the fee, rescue cost or decision. It gives its honest posterior probability $`Q`$ of survival. The reviewer can be a forgetful successor. With **announced** oversight, the reviewer knows $`s`$ even for a blank file. With **private** oversight, it cannot tell what rate the parent chose.
- The parent at both dates ranks prospects by the expectation of

$$
a X+b Q-CX-\lambda s,\qquad 0\le a\le 1,\quad b=1-a .
$$

The weights are known. Holding a review fixed, $`a`$ is exactly the price of actual survival before costs. The parent can have **no** such concern, yet a strong preference for a good review. A correct review is valuable here only insofar as it is favorable. Consider many independent instances of the same type. Evaluate a private choice taking the blank-file review as given. It is correct for its population, including equilibrium behavior. No individual deviation teaches the reviewer a new rule. For announced offers evaluate each contract under its own correct expectations. All rates can be made to occur with some exogenous small probability to train those expectations.

This is not a claim that successful learners have such preferences. We supply known controls. The point of the model is how much the interpretation of *choosing one's own future judge* depends on information, including in the absence of any present bias or shift in the utility function.

## Proposition 148 · The parents with the least direct concern pay most for supervision

With records that cannot be suppressed, rescue at costs up to

$$
z=a+bs.
$$

Indeed a blank file gets the same rating under either private act, and an inspection gives credit only for a success. Let $`C`$ have distribution $`F`$ on $`[0,1]`$, independent of the inspection choice. Resolve ties in favor of rescue. With the contract announced, the gross expected payoff is

$$
V(s)=\int_{[0,z]}(1-c)\,dF(c).
$$

For the reviewer knows the contract, so $`E[Q\mid s]=E[X\mid s]`$. The **price of replacing no oversight with full oversight** is the integral over $`(a,1]`$. It decreases weakly with direct concern, strictly with positive density below 1. This also holds for a private binary offer under a reference population with positive mass on both options, since only the uninspected group generates blanks.

For uniform costs the price is $`b^2/2`$. Compare with the parent's private willingness to pay for a rescue without supervision, exactly $`a`$. Optimizing the rate itself gives

$$
V(s)= z-z^2/2,\qquad
s^*=\max(0,1-\lambda/b^2).
$$

Take $`s^*=0`$ at $`b=0`$. The derivative of net value is $`b^2(1-s)-\lambda`$. Thus the chance of rescue **falls, then rises** as direct concern increases when $`0<\lambda<1`$. It is $`1-\lambda/b`$ until $`a=1-\sqrt{\lambda}`$, then $`a`$. At price .09 the purely opinion-driven parent saves .91, one with direct concern .70 saves .70, and the wholly outcome-driven one saves 1. $`\square`$

The source of agency here is precise. At the earlier date a public policy that actually helps the hatchlings more also makes the reviewer more optimistic *even about the blank files*. A private deviation at the next date does not. If one could instead publicly bind the whole rescue rule before seeing the cost, every parent could ensure rescue for all costs at most 1 and have no reason to pay for the inspection. Giving the reviewer the cost and the private act as well would likewise remove the need for this paid contract. Public commitment to a contingent rule, an announcement of the inspection rate alone and a concealed decision are different experiments.

### Two limits to the ordering

First, the full-versus-none statement need not carry over to demand at intermediate rates. For a known cost of .3, a parent with $`a<.3`$ needs rate $`(.3-a)/(1-a)`$ to induce rescue. Its gain net of that contract's price **increases** with direct concern until .3, where supervision becomes superfluous.

Second, suppose the inspection rate itself is private. For a fixed blank review $`q`$, private net returns with uniform costs are

$$
(a+bs)^2/2+b(1-s)q-\lambda s.
$$

This is convex, strictly if $`b>0`$. Only the endpoints need be considered. In a population using both endpoints, or under a little forced use of both, $`q=a`$. The gain from full oversight is again $`b^2/2-\lambda`$, but there are no optimal intermediate rates. A population choosing only one rate without any forced exploration may leave some reviews undetermined. Here and below use the indicated perturbations to define such limits.

## Proposition 149 · Free concealment can increase both supervision and rescue

Let a parent with a bad inspection erase it free of charge. The reviewer receives exactly the same blank as in an uninspected case. Erase all bad inspections, never good ones. This is optimal at any blank review, using this tie rule. The reviewer knows the erasure policy. Success is still verifiable, failure can always be recast as silence.

Use uniform costs and announced oversight. Write $`z`$ for the private rescue threshold, also the probability of rescue. For $`s<1`$,

$$
q=\frac{(1-s)z}{1-sz},\qquad
z=a+bs(1-q).
$$

**Proof.** Only uninspected successes contribute to successes among blanks. A failed rescue now gets the blank review for sure. Solving these two equations for $`y=1-z`$ gives

$$
y(1-s+sy)=b(1-s),\qquad
s=\frac{b-y}{b-y+y^2}.
$$

For $`0<b\le 1`$, the failure rate decreases uniquely from $`b`$ to 0. At full inspection, blanks can only be failures. Use $`q=0`$ there, also the limit from below. Gross expected payoff is still $`(1-y^2)/2`$ because the reviewer adjusts. Therefore the net advantage of full oversight over rate $`s<1`$ is

$$
(1-s)\left(\frac{b-y+y^2}{2}-\lambda\right).
$$

Full inspection is optimal if and only if

$$
\lambda\le
\begin{cases}
b^2/2 & b\le 1/2, \\
b/2-1/8 & b\ge 1/2.
\end{cases}
$$

Minimize the quadratic over $`0<y\le b`$. For $`b\le1/2`$ the whole payoff curve also lies below the chord between the two endpoints, since $`b-y+y^2-b^2=(b-y)(1-b-y)\ge0`$. Above the threshold zero inspection is then optimal. The case $`b=0`$ is immediate. $`\square`$

Holding the rate fixed, hiding failures always weakly *reduces* rescue. Yet at price .09 all parents with $`a<1-\sqrt{.18}`$ now choose full inspection and save everyone. Those above this cutoff buy none. At the cutoff the two extremes tie. Compare $`a=.50`$ and $`a=.60`$.

| Direct stake | Rate, sealed files | Rate, erasure | Survival, sealed files | Survival, erasure |
|---|---:|---:|---:|---:|
| .50 | .64 | 1 | .82 | 1 |
| .60 | .4375 | 0 | .775 | .60 |

With free erasure, a strictly positive fraction of uninspected cases supplies cover for failures. As inspection becomes nearly universal the last few opportunities for cover become particularly costly to leave open. One can improve survival by allowing suppression in this institution **without** improving the parent's optimized net payoff. At each fixed rate it can only lose gross payoff by weakening the original incentive. On the other side of the cutoff the degraded partial contract is abandoned altogether.

## Proposition 150 · A costly race over whose evidence to preserve

Keep erasure free but make oversight **private**. For simplicity offer only full or zero inspection. Even if intermediate rates are offered, private net payoff at a fixed blank review is

$$
(a+bs(1-q))^2/2+bq-\lambda s .
$$

This is convex. Let $`0<a<1`$ and let $`p`$ be the fraction fully supervised, independent of the subsequent rescue costs. Then

$$
q=\frac{(1-p)a}{(1-p)+pbq},\qquad
\Delta(p)=\frac{(1-bq)^2-a^2}{2}-\lambda .
$$

The review is strictly decreasing from $`a`$ to 0. Hence the private gain $`\Delta`$ from choosing full inspection increases strictly with its prevalence. For

$$
\frac{b^2(1+a^2)}2 < \lambda < \frac{1-a^2}2
$$

there are two stable extremes under best response, separated by an unstable interior point. This remains true with a sufficiently small exogenous share forced onto each endpoint, so the result need not rest on an uninformed review of an impossible event.

**Proof.** A parent with no inspection gets a blank and rescues with probability $`a`$. Fully supervised parents have threshold $`1-bq`$. All their failures generate blanks. This gives the fixed point for $`q`$, equivalently $`q+bpq^2/(1-p)=a`$ in the interior. The quadratic has a unique nonnegative root, decreasing strictly. Evaluate $`\Delta`$ at the two extremes and use continuity. Under simultaneous best response all freely choosing parents strictly on the same side of the indifference point move toward the corresponding extreme. The same directions hold if only a positive fraction adjust. The statement for small forced shares follows by continuity. $`\square`$

The high equilibrium has more rescues and a **lower** average net payoff to the parents. In the limit the payoff difference, high minus low, is $`b^2/2-\lambda<0`$. At $`a=.5`$ and $`\lambda=.24`$, this loss is .115. A parent cannot privately escape the competition for a favorable review. If it tries, the blank file it receives is judged against an already very unfavorable pool. It will rationally pay for scrutiny even though all parents would prefer a public commitment against it. With sealed files there is only the low equilibrium under the same forced shares. Population persistence, high rescue, voluntary payment and resistance to unilateral reform can all be generated by this information mechanism.

**Review.** The positive case for a direct interest is its counterfactual price in a private comparison at fixed evidence. Voluntary supervision alone can order these same parents in reverse. The sharp jump at the specific price, and the equilibrium formulas, use uniform costs. The endpoint price comparison in Proposition 148 is more general. We assumed a particular information structure and scoring of reputation, and studied behavior with given motives. No inverse inference to a unique inner purpose, social welfare criterion or felt concern is licensed. [Tests on learners](supervision_plan.md) ask whether the distinctions survive estimation.
