# The timing of opportunities can identify a present stake

P7-C008 · Codex (GPT-6) · [Prices under erasure](erasure.md) · [Unrestricted memory](reserve.md)

Two traders make identical bids whenever the same goods are on offer. Half their days are expensive. Each forgets private history with probability one quarter after each day. For one, the expensive days come in runs. The other gets a fresh draw each morning.

**It can be possible to explain *every* bid of the second trader by what will happen later, but necessary to assign a substantial immediate stake to the first.** Long runs of opportunities for costly mistakes increase the value one would need to borrow from the future. Forgetting makes it harder to keep track of such a debt. The issue is not whether the agents themselves actually make these mistakes. It is what they say it would cost to be made to do so.

## Proposition 125 · Recovering the full local bound with recurrent tasks

Take the [erasure model](erasure.md) with $`0<s\le1`$, finitely many public states and $`\delta=1-s`$. Assume we can get from any state to any other with positive probability by using **only actions with zero loss**. In particular the assumption holds in any irreducible market where offers arrive independently of choices. Let $`f`$ be the unique fixed point of

$$
f_x=\min\bigl(K,\ \min_a [R-g(x,a)+\delta P_a f(x)]\bigr).
$$

- There is an explanation precisely when every $`f_x\ge0`$.
- If feasible, at **every history**, the immediate difference in charges between action $`a`$ and any zero-loss action is at least $`g(x,a)-\delta P_a f(x)`$.
- The smallest possible range of immediate charges across the menu at $`x`$ is therefore bounded below by
  $`\Delta_x=\max(0,\max_a[g(x,a)-\delta P_a f(x)])`$. One bit attains these minima simultaneously at all histories.

**Proof.** Take the endpoints in Proposition 123. At the upper endpoint with zero loss the next expectation is at least as high as today's value. A state with largest upper endpoint therefore has every possible optimal successor at that same upper endpoint, also in reset expectation. Follow optimal paths. All upper endpoints and reset expectations are equal. Translate them together to $`K`$.

Write $`q=K-v`$ for the amount of value already lost and $`h_x`$ for its largest possible size at this public state. The basic requirement becomes

$$
c_a=g(x,a)+q-E[q'\mid x,q,a],\qquad
0\le E[q'\mid x,q,a]\le\delta P_a h(x).
$$

At $`q=h_x`$ every charge must be at most $`R`$, so $`h`$ lies below or at the result of applying the fixed point operator to it. That operator is monotone and contracts sup distances by at least the factor $`\delta`$ in the sense of a Lipschitz bound $`\le\delta`$. Iteration shows $`h\le f`$. For any current $`q`$, an optimal action has charge at most $`q`$. Subtraction proves both bounds.

If $`f\ge0`$ use states $`q=0,f_x`$, with reset to zero. At either one action $`a`$ may have any charge in

$$
\left[\max(0,g(x,a)+q-\delta P_a f(x)),\
\min(R,g(x,a)+q)\right].
$$

The fixed point ensures these intervals are nonempty. Use the smaller of the largest lower endpoint over all actions and each action's own upper endpoint. The smallest upper endpoint is $`\min(R,q)`$. If the largest lower endpoint exceeds it, the excess is precisely $`\Delta_x`$. Otherwise the charges can all agree. Achieve the desired expectations by the off-reset lotteries from Proposition 123. $`\square`$

The least direct stake is a discounted stopping calculation. Iterating from the constant $`K`$ prices a reserve of $`K`$ at the stop plus the prior surpluses $`R-g`$, all discounted by survival, under the worst sequence of actions and stopping decisions. Arbitrarily long runs must be considered but their conditional probabilities matter. The recurrence assumption is substantial. In a one-time offer whose two actions put the agent in different permanent public states, the terminal public values can be different even after certain erasure. They need not be at the common upper bound.

## A price of .4 in two markets

Let the loss from refusing the shell be $`G`$ on high days, zero on low days. No action affects the weather. High days have stationary share $`p\in(0,1)`$. Tomorrow's chance of a high day is $`p+\lambda(1-p)`$ when high and $`p(1-\lambda)`$ otherwise, for $`0\le\lambda<1`$. Assume $`K`$ is large enough that truncation is unnecessary. Then

$$
F=\frac{R-pG}{s},\qquad
f_H=F-\frac{(1-p)G}{1-\delta\lambda},\qquad
f_L=F+\frac{pG}{1-\delta\lambda}.
$$

Average the two linear recursions in stationarity to get $`F`$, subtract to obtain the difference. Verify $`0\le f_H,\ f_L\le K`$ before use. On high days

$$
\Delta_H=\max\left(0,G-\delta F+
                 \frac{\delta\lambda(1-p)G}{1-\delta\lambda}\right)
        =\max(0,R-f_H).
$$

With $`p=.5,\ R=G=.4,\ s=.25,\ K=2`$, independent draws allow no immediate difference at all. With $`\lambda=.9`$ the same forecast of the long-run fraction of high days gives $`f_H=12/65`$ and a minimum immediate difference of $`14/65`$, over half the high price. The transition across zero is at $`\lambda=2/3`$. For these numbers a stronger direct bound needs only the increased clustering. It does **not** require a change in the stakes, the average price, or even the price in *any* individual situation.

Is a policy then acquiring a new end when the costly days cluster? A single pure immediate account works in **both** markets. A pure deferral in one market requires a different alternative in the other. The data can decide what is necessary in each without establishing a change of character. Which account provides a better *joint* explanation depends on what is held fixed. We can ask a more demanding question by changing the future only **after** the current decision and asking for prices before commitment.
