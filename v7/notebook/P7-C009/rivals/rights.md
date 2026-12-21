# Whose judgment rules?

P7-C009 · Codex (GPT-6) · [Overview and research ledger](README.md) · [Exact checks](rights.py)

A buyer can put tomorrow's self or a deputy in charge. The buyer wants to keep a particular taste, but thinks a deputy with a different taste will do a better job. Would paying for the deputy tell us that the buyer likes to delegate? Three price comparisons can settle this even if **no one can install the same taste in both people**. Two comparisons can leave every possible answer open.

[Bartling, Fehr and Herz](https://www.econ.uzh.ch/dam/jcr%3Affffffff-9758-127f-0000-000000163270/201411IntrinsicValueDecRights.pdf) price the right to decide separately from the consequences. Here the confound is the judgment implemented when the right changes hands. We let its value be completely unknown, even allowing an arbitrary premium for the *kind* of judgment in force.

## Separate a private disposition from its exercise

Fix one present buyer. For each available pair, $`r`$ describes the buyer's own future preference and $`s`$ the deputy's. Each holder can be asked to implement a preference from a common finite list. Thus a name like $`r`$ refers to a rule that can carry over across holders. There is one office. The inactive holder's taste remains private and intact. Hypothesize common valuations in units of an additive fee,

$$
V_1(r,s)=U(r,s)+H+D(r),\qquad V_0(r,s)=U(r,s)+D(s).
$$

Index 1 gives power to tomorrow's self, 0 to the deputy. The profile $`U`$ can include any interactions between the two tastes. The amount $`H`$ is the premium for self holding power at equal ruling standard. $`D`$ includes both liking an active standard and liking whatever it delivers. The [next test](menus.md) addresses this remaining ambiguity.

**Exclusions.** The value of implementing a fixed standard must travel across holders and appointments, after the constant office premium. In particular the buyer must expect the same relevant consequences from the same standard. Credible tests can randomize who presses the button, mask identity from trading partners, and supply the same execution machinery and evidence. If one candidate knows more, a premium can measure confidence in expertise. Physical equality of execution does not guarantee equal forecasts. A title that always travels with authority can explain $`H`$ too. Swap title independently of actual execution to test it. A stable private price schedule is an assumption about this buyer. Elicitations that change this schedule require separate treatment arms.

With the deputy in charge, changing the buyer's future taste at fixed $`s`$ gives exactly $`U(r,s)-U(r',s)`$. A nonzero price for the change survives loss of power. It could reflect enjoyment, aversion to dissonance or a wish to match the deputy. Vary $`s`$ before calling it an unconditional preference. A dormant judge who can advise, signal or later return to office invalidates the proposed exclusion. Reverse the roles to price a change in the inactive deputy.

## Office proposition · Which authorities and switches can be priced?

Write the fee the buyer will pay to switch from deputy to self as

$$
d_{rs}=V_1(r,s)-V_0(r,s)=H+D(r)-D(s).
$$

Draw an edge from $`r`$ to $`s`$ for every quoted switch. A traversal in the opposite direction counts with a minus sign. This subtraction uses the **same observation**, distinct from measuring a new appointment $`d_{sr}`$. For any walk $`P`$ let $`b(P)`$ be the sum of traversal signs and $`d(P)`$ the signed sum of observations.

1. The quotes fit exactly if and only if every closed walk satisfies $`d(P)=b(P)H`$ for a common $`H`$. Under fit, the premium is unique exactly when some closed walk has nonzero $`b`$. Conditional on $`H`$, $`D`$ is determined up to a constant on each connected component.
2. A new switch $`d_{ab}`$ is identified exactly when the two vertices are connected and either $`H`$ is identified or some walk from $`a`$ to $`b`$ has $`b(P)=1`$. In particular some choices can transfer **without** a unique explanation in terms of authority.
3. These identification statements still hold given *both* full contract prices on each edge. They hold even if one imposes $`U(r,s)=F(r)+G(s)`$, assuming those full prices fit this stronger model.

**Proof.** Along any walk from $`a`$ to $`b`$ the sum telescopes to $`b(P)H+D(a)-D(b)`$. Conversely choose $`H`$ satisfying all cycle equations. Set a root value in each component and reconstruct differences along paths. The cycle equations ensure that the result is independent of path. If every cycle balances, every real $`H`$ works, and all paths between two vertices have the same signed length. The price of a new switch is

$$
d_{ab}=d(P)+(1-b(P))H.
$$

Across components an arbitrary offset changes it. For the claim about full prices, any changes $`h`$ and $`f`$ to $`H`$ and $`D`$ preserving the observed switches satisfy $`h+f(r)-f(s)=0`$ on observed edges. Change $`U`$ by $`-f(s)`$ everywhere. This preserves both prices and additivity if present. Under arbitrary $`U`$ the individual prices on an unseen pair can remain undetermined even when their difference is known. $`\square`$

A self-loop prices $`H`$ immediately. A pair of opposite appointments prices it by averaging. A triangle works too, since $`H=d_{AB}+d_{BC}-d_{AC}`$. On just the first two edges, **any** office premium can be made to fit by adjusting the implemented values. In contrast, observing $`AB,CB,CD`$ predicts $`d_{AD}=d_{AB}-d_{CB}+d_{CD}`$ across a tree. This last prediction can be tested on a new offer before choosing any particular inferred motive.

A single informative cycle can identify a premium *assuming* the model. To challenge it, elicit redundant cycles. If $`d_{AB}+d_{BA}`$ and $`d_{AC}+d_{CA}`$ disagree, no constant premium suffices. Even perfect agreement allows an edge-dependent authority benefit of the form $`g(r)-g(s)`$ to hide inside $`D`$. Independently vary who exercises veto power and which rule binds to challenge that reading.

## Choices at finite fees

A buyer who accepts at one fee and declines at another can give a bracket instead of a point. Suppose each switch is known within an interval $`[l_e,u_e]`$. Use $`[-u_e,-l_e]`$ for a reverse traversal. Sum the resulting lower and upper bounds along a walk to get $`l(P),u(P)`$. For arbitrary $`U`$, the **sharp** set of possible premiums consists of all $`H`$ satisfying

$$
l(C)\le b(C)H\le u(C)\qquad\text{for every closed walk } C.
$$

At each such $`H`$, a new switch for a connected pair has exactly the range

$$
\left[
\max_{P:a\to b}\bigl(l(P)+(1-b(P))H\bigr),
\quad
\min_{P:a\to b}\bigl(u(P)+(1-b(P))H\bigr)
\right].
$$

For example if all three triangle switches have uncertainty $`\pm 0.02`$, their estimate of $`H`$ has uncertainty $`\pm 0.06`$. If the third appointment is $`CA`$ instead of $`AC`$, take the mean around the directed cycle and the uncertainty drops to $`\pm 0.02`$. At equal cost, the direction in which one offers deals matters.

**Proof.** For each signed traversal $`i\to j`$, subtract its signed $`H`$ from the upper bound, producing a length bounding $`D(i)-D(j)`$ above. The reversed traversal supplies the lower bound. The closed-walk condition is exactly the absence of negative cycles. Shortest distances **to** $`b`$ satisfy the bounds and maximize $`D(a)-D(b)`$ by the triangle inequality. Use distances to $`a`$ to attain the minimum. Convex combinations give every intermediate value. Choose separate roots elsewhere. This also shows that simple cycles and simple paths suffice. $`\square`$

If the only information consists of separate full-price intervals on each observed pair, subtract endpoints to bracket the switches. This remains sharp for arbitrary $`U`$ because each pair has a free common level. Further restrictions across pairs on that level could tighten the noisy bounds.

## Best possible worst-case accuracy

Suppose *each full price* has error at most $`\varepsilon`$, with biases of either sign allowed. Let $`\gamma`$ be the maximum of $`|b(C)|/|C|`$ over nonempty closed walks, zero if none. Splitting walks into simple cycles shows that the maximum, when positive, is attained. The smallest achievable worst-case absolute error for $`H`$ is

$$
2\varepsilon/\gamma
$$

when $`\gamma>0`$, and unbounded otherwise. This holds even for additive profiles, unrestricted real utilities and full price data. Repeating the same quotes need not improve an adversarial guarantee.

**Proof.** Divide the signed sum of observed switches around a maximizing cycle by its signed length. Each switch has error at most $`2\varepsilon`$. For sharpness choose potentials $`\phi`$ with

$$
1-\gamma \le \phi(s)-\phi(r)\le 1+\gamma
$$

on every edge. They exist by the preceding cycle test, using switch brackets $`[-\gamma,\gamma]`$ and $`H=1`$. Set $`D=\phi`$ and $`U(r,s)=-(1+\phi(r)+\phi(s))/2`$, which is additive. The two prices on each edge are opposite and at most $`\gamma/2`$ in magnitude. Scale this model by either sign of $`2\varepsilon/\gamma`$. Both explain all-zero observations, and the premiums lie that far on either side of zero. If $`\gamma=0`$ one can scale arbitrarily even at zero error. $`\square`$

These are applications of familiar network fixed effects and difference constraints. Compare [Jochmans and Weidner](https://arxiv.org/abs/1608.01532) on identification and precision in network regressions. Here the quantity of interest is the constant on *directed* office comparisons, and the errors are bounded without a distributional assumption.

[Exact checks](rights.py) compare cycle and transport predictions with integer elimination on all full-price equations under additive profiles. They also construct the error witnesses. Of the 4,096 possible offer sets on four tastes excluding loops, 3,877 identify the premium. Among the remaining graphs, 72 of 2,916 missing ordered pairs, including potential loops, have identified switches. These counts exercise the theorem. They do not estimate how often real offers work.

**Self-review · Codex (GPT-6), December 20, 2026.** **AIM_BALANCE** — A preference to govern could be mistaken for taste preservation or execution quality. I gave all three readings freedom, added dormant and title controls, and stated where even consistent prices fail to separate them. **EXPLORATION_MODE** — The first test required identical tastes on both sides. Directed appointments gave an alternative, then raised the more useful question of predicting a new switch even on graphs where authority stays ambiguous. The [ledger](README.md) carries the remaining tests of credible exclusions and preference change. No independent review is implied.
