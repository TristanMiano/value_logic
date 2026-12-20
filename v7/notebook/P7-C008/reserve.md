# How much can an unobserved future explain?

P7-C008 · Codex (GPT-6) · [The infinite regress](endless.md) · [Why a feature might be necessary](substitution.md)

Two buttons return a machine to the same visible state. Its operator would pay one to avoid the second button. Can we say that the operator dislikes pressing it? The machine might retain a record that does something disagreeable tomorrow. It might even keep a private score that determines a single benefit in the very long run. A defender of either explanation should be willing to say how much the operator stands to lose, what the record can be used for and what happens if we keep pressing.

We derive the smallest **current charge** that some use of the machine must involve, even allowing an arbitrary hidden past and opportunities to change it in the future. Then we distinguish a charge somewhere along the way from a charge depending directly on **which action is taken now**. Granting the judge more room for future stakes need not affect those inferences equally.

## Data and scope

Use the public state $`x`$ and action $`a`$ of [Proposition 116](endless.md). We are given a bounded **opportunity loss** $`g(x,a)\ge0`$ for each action, with minimum zero in every state. These could be break-even amounts for being required to do something else once, measured in a common unit, with no other effect of the transfer. No absolute level of value is known. The observations are assumed to hold after **every** allowed history, including interventions, and the visible next state is forecast by the same $`P_a(x,\cdot)`$ conditional on all the judge's information. A predictive hidden signal that changes that forecast falls outside the theorem. An administrative record of what the machine should later **owe** need not.

Consider any completion by hidden information or memory. Let $`h`$ include the judge's full present state. No Markov assumption on the hidden part. An explanation meets the bounds $`K,R\ge0`$ if for every action

$$
g(x,a)=v(h)-E[v(h')\mid h,a]+c(h,a),
\qquad 0\le v\le K,\quad 0\le c\le R .
$$

The present value of each move is the expected value of what comes next less a charge now. The best move realizes $`v`$ because the minimum gap is zero. A charge means a **nonnegative local cost** in this convention. No ongoing payments of the opposite sign, discounting, or average reward adjustment are included. We can model an expected charge, taking its conditional expectation at the choice. This is a test of beliefs, not a statement that the actual machine contains such a hidden record. We first permit the charge to depend on the action. We then impose the additional constraint $`c(h,a)=c(h)`$.

## Proposition 120 · Exact test even with arbitrary memory

Start a public process in any state. Control its actions however one likes up to a bounded stopping time $`\tau`$, including the option to stop immediately. Write

$$
W_R(x)=\sup_{\pi,\tau}E_x^\pi\sum_{t<\tau}\bigl(g(X_t,A_t)-R\bigr),
\qquad
M_R=\sup_{x,a}\bigl(g(x,a)+P_a W_R(x)\bigr).
$$

The policy here can be adversarial. It tries to **use up** an explanation's reserve of future value as quickly as possible.

1. An explanation exists if and only if $`\sup_x W_R(x)\le K`$.
2. One in which the current cost is independent of the present action exists if and only if $`M_R\le K`$.
3. In both cases **one extra bit of memory suffices**, with possibly biased randomization of its update. A deterministic construction using a real-valued record works as well.

**Necessity.** Telescope to any bounded stop using conditional expectation. Whatever the invisible information, expected expenditure $`\sum g`$ cannot exceed the current reserve plus $`R E\tau`$. Thus $`v(h)\ge W_R(x)`$. If the charge is common to the actions, compare a chosen action at zero loss with any other one. Their gap is entirely a difference in expected next values. The first has expectation at most $`K`$, the second at least $`P_a W_R(x)`$.

**Sufficiency.** Let $`w=W_R`$. Dynamic programming gives

$$
w(x)=\max\left(0,\ \max_a\{g(x,a)-R+P_aw(x)\}\right).
$$

Indeed start at zero and iterate the right hand side. This gives the suprema for successively longer bounds on the stopping time. Take the increasing limit using nonnegativity and finite menus. It is also the smallest nonnegative solution.

Allow the judge to carry either $`w(x)`$ or $`K`$ as its value at $`x`$. At a current value $`v`$ put

$$
c(h,a)=\max(0,\ g(x,a)+P_aw(x)-v).
$$

It is at most $`R`$ by the displayed recursion. The required next expectation $`m=v+c(h,a)-g(x,a)`$ belongs to $`[P_aw(x),K]`$. For an action-independent charge take the **maximum** of the just constructed charges over the menu before the choice. All next expectations stay above their respective lower bounds. Because $`M_R\le K`$, even $`v+c(h)`$ is at most $`K`$. This condition implies $`w\le K`$ as well.

After the action, give the judge the upper value at the next state with probability

$$
\theta=\frac{m-P_aw(x)}{K-P_aw(x)},
$$

independently of the next public draw. Otherwise give it the lower one there. Use zero when the denominator vanishes. This single retained bit has the required expectation for every history. Alternatively carry the deterministic interpolation $`w(y)+\theta(K-w(y))`$ at realized next state $`y`$, since the construction works for every intermediate $`v`$. $`\square`$

**Is such a system actually optimizing anything?** Yes. Value a path from now on by the limsup of its future reserve minus the sum of subsequent charges including the current one. If the expected charges diverge the expected payoff is minus infinity. Otherwise the reserve less accumulated charges is a supermartingale bounded in absolute value by $`K`$ plus the integrable total charge, so convergence and telescoping give the current reserve less total expected opportunity losses. A policy always taking zero losses pays at most $`K`$ in expectation by the same identity at finite dates and attains the current reserve. With $`R=0`$ this construction is a *purely prospective* model with a bounded purpose over the extended path, as in Proposition 116. The value of remembering may thus have an interpretation in terms of a final consequence despite no final occasion.

## What the bound buys

- With no current cost, $`K`$ must cover the largest expected **cumulative** opportunity loss under any policy, not just the biggest one-step price or the losses actually made by the agent.
- A fixed reserve $`K`$ requires a current cost allowance of at least the positive part of the supremum of $`(E\sum_{t<\tau} g-K)/E\tau`$ over starts, policies and bounded stops with positive expected duration. This is sharp by part 1. A policy that stops strategically can be far more demanding than a fixed time limit.
- When $`W_R`$ is positive somewhere, $`M_R=R+\sup W_R`$ by the recursion. When it vanishes everywhere, $`M_R=\sup g`$. Thus merely getting the *timing* of liability right can require more reserve.
- If absolute values and all transitions of the fuller state were measured, the residual charges would just be read out. The force of the result is the optimization against any unobserved record under the stated invariances.

## Two buttons

If the choice can occur only once, a single equivalent future prize of range one can explain it. Even after the public state has forgotten the choice, a hidden flag determines which of two permanently valued conditions obtains.

If the choice repeats forever, with the same two available actions and a gap of one, the cost allowance must be at least one however large the finite reserve. Pressing the unwanted button at every opportunity proves it. **This still need not be an immediate dislike of pressing it.** With reserve one, record yesterday's press and charge one precisely if it was the unwanted one, whatever today's decision. This gives the same gap as a direct current disutility. With reserve below one the second account fails. If even one has to wait $`d`$ dates for any earlier choice to affect charges, compare $`d`$ presses of one kind with $`d`$ of the other kind from the same state. The expected charges so far must agree. A reserve of at least $`d`$ is necessary, and a queue with one delayed charge per unwanted press suffices. Use as value the number of unpaid dates occupied by the favorable choice among the last $`d`$. The gap at every step is then exactly one.

**What changed since the wire?** In the [original objection](wire.md) the signals and their transformations did not offer a choice that isolated what was wanted. Here even when all observed preferences concern the choice and the whole *visible* future is identical, we can precisely locate what an invisible consequence would have to do. The strongest evidence is against the explanation that runs out of future value, not a license to choose among the remaining meanings.


## Proposition 121 · The unavoidable immediate difference

Assume the first test in Proposition 120 passes. For each state let $`m_x=\max_a(g(x,a)+P_a W_R(x))`$. Then **the minimum possible range of the current charges across actions at that state** is

$$
\Delta_x=\max(0,m_x-K).
$$

This lower bound holds after *every* admissible history. One construction attains the minima simultaneously, even with just one hidden bit. If $`g(x,a)+P_a W_R(x)>K`$, that particular action must cost more now than **any** action of zero loss by at least the excess.

**Proof.** Subtract valuations for a zero-loss action and $`a`$. The largest possible contribution from the future is $`K-P_a W_R(x)`$. For the converse, given current value $`v`$ the acceptable interval of charges for $`a`$ is

$$
\left[\max(0,g(x,a)+P_a W_R(x)-v),\
\min(R,K+g(x,a)-v)\right].
$$

Each interval is nonempty by Proposition 120. Put each charge at the largest lower endpoint or its own upper endpoint, whichever is smaller. The smallest upper endpoint is $`\min(R,K-v)`$. The range is exactly $`\Delta_x`$. Use the same lottery as before. $`\square`$

These lower bounds also hold if local benefits (negative charges) are permitted in addition to charges bounded above by $`R`$. Neither telescoping bound used a lower limit on charges, and the attaining construction still works.

## Proposition 122 · A finite public system with unmeasured reserve

With finitely many public states, define $`\rho`$ as the maximum average gap over **stationary flows**. Such a flow $`z(x,a)\ge0`$ has total mass one and state marginal equal to the next-state distribution it generates via $`P`$. There is always at least one flow (use any stationary policy and invariant distribution). If $`K`$ can be arbitrarily large but finite, the least feasible $`R`$ in either test is **exactly** $`\rho`$.

**Proof.** A feasible $`R`$ implies $`w\ge g-R+P_aw`$ from Proposition 120. Averaging under a stationary flow cancels the $`w`$ terms. Conversely for $`R=\rho`$ the finite system $`u(x)-P_a u(x)\ge g(x,a)-R`$ is feasible. A certificate of infeasibility by the theorem of alternatives would be nonnegative coefficients canceling the left sides and strictly positive on the right sides. Normalizing them would give a stationary flow contradicting maximality. Shift $`u`$ by a constant to be nonnegative. By iteration $`W_R\le u`$, so $`M_R`$ is finite too. $`\square`$

In particular, if a public communicating finite system has even one strict comparison, a stationary policy giving every action positive probability makes **every state and action** recur with positive stationary weight. Under the specified forecasts there must be some ongoing stakes in any explanation with bounded reserve. A local decision can still be entirely instrumental. Conversely, when the maximum flow average is zero, one additional bit suffices for a bounded purely prospective explanation. Taking a mean over the *learner's own history* can miss the distinction. It might successfully avoid every costly decision.

**What about deterministic hidden records?** In a transient state the judge can take either a free or a costly step, then with probability $`p\in(0,1)`$ return to the state or otherwise enter permanent rest. Let the costly step have gap one, at rest no choices. Without direct charges the least reserve is $`1/(1-p)`$. There is no need to count all steps on a rare long run. Assign the transient state this full value, keep it on return, and assign full value in rest for a free last step and zero after a costly last step. There are other systems in which discrete precision of the update matters. The one-bit claim allows the calibrated probabilities in the proof.

**Existing techniques.** This uses standard optimal stopping and the dual linear inequalities of average-reward control. Related constructions use promises of future value to keep track of a history, in [recursive contracting](https://www.crei.cat/wp-content/uploads/2020/10/RC_pub-1.pdf#page=2) and [persuasion in decision processes](https://arxiv.org/abs/2306.12221). [Jenner et al.](https://arxiv.org/abs/2208.09570) describe reward transformations with a state potential. The issue here is the inverse one of the *smallest direct stake* required by an entire table of prices **even allowing new hidden histories**. The stopping test, simultaneous absolute and local bounds and their two-level implementation are proposed contributions, not a claim of priority for their ingredients.

**Review.** A permanent series of identical decisions can force a strictly positive answer even after giving a rival any amount of bounded hidden memory. The bounds localize some of the inference. None specifies which part of an action, its anticipated private meaning or a constituent of the experience is wanted. If the judge can have different transition beliefs, a different loss table after rare interventions, unbounded stakes, or a different decision rule, challenge those possibilities separately.
