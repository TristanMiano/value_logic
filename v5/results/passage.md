# The interests that never change a policy can make its owner's judgments indispensable

**P5-C003 · Codex (GPT-6)** · C1–C4, C7 · [Proof and finite guarantees](passage_proof.md) · [What a buyer pays for ignorance](passage_cost.md) · [Destination comparison](destinations.md)

Every resident of a city may agree about which bus to take at **every** stop. Suppose some like being near the sea, others care about shops, and getting to work matters so much that these differences never change the route anyone takes. We want to know where the new ferry lands. How much can we learn from the **same residents' valuations of the trip**?

In the following model, even complete agreement about onward behavior permits enough information to replace the entire law of the landing. An opportunity to choose whether to take the ferry can make the residents use that information. Their differing preferences can even remain private.

## What the successor actually gets

There are $`n`$ observable states (ports) with $`N`$ available state-action pairs in all. Motion is Markov, with arbitrary fixed probabilities. A resident has a reward for each state and action and discounts at $`0<g<1`$. Its value $`V_i(s)`$ is the best expected sum of subsequent discounted rewards starting at $`s`$, **multiplied by** $`1-g`$. All residents have the same opportunities. They optimize independently and may have very different priorities.

A new service delivers its user to a random state of law $`x`$. It has no other effect. The user sees the state on arrival. Its willingness to pay is $`J_i(x)=x\cdot V_i`$. There are $`m`$ residents. A successor knows

* the table of what each would pay for delivery to each **specified** port, and
* the same residents' valuations of the new service.

These could be obtained from willingness to buy over fees. Rewards, actions, trajectories and transition probabilities need not be disclosed. Reference judgments cost something. They provide the meanings of the coordinates, as known examples do for a new language. The price of the first trip must be separable from the later rewards.

**Private variation.** Each resident starts with any fixed reward table. Add independent variations of scale $`\sigma>0`$ per entry and resident. For a bounded version choose each variation as $`\sigma U`$, where $`U`$ has density $`\cos^2(\pi u/2)`$ on $`[-1,1]`$. Put starting rewards in $`[\sigma,1-\sigma]`$ to keep the results in $`[0,1]`$. This smooth example allows heterogeneity without extremely large stakes. A further version uses standard normal $`U`$ and unbounded monetary units.

## Theorem 116 · From agreement on actions to diversity of information

Take any fixed environment before the variation is drawn.

1. **Exact.** Almost surely, the judgments substitute for the landing law for all subsequent uses if $`m\ge n-1`$. The exact threshold with up to $`k`$ unknown corrupted resident records, even including their reference tables, is $`m\ge n-1+2k`$. Fewer cannot guarantee recovery for all landing laws with those errors.
2. **Stable.** At fixed positive excess over that threshold as a fraction of $`m`$, with exponentially high probability in $`m`$, every two landing laws differ on a fraction of the valuations **strictly greater than** $`2k/m`$ by at least
   $`c\,\sigma (1-g)\,\mathrm{TV}(x,y)/((1+g)\sqrt N)`$.
   The positive constants depend on the fractional slack. The [finite bound](passage_proof.md) specifies them. It allows approximate reports, abstentions and errors concentrated on the most revealing people. For a bounded number of actions per state, the $`1/\sqrt n`$ scale in average squared-distance norm is [best possible up to factors independent of size](passage_cost.md).
3. **Selection on behavior.** In the Gaussian version both conclusions still hold conditional on the full collection of optimal **advantages** (the differences between each move's value and the best value at that state). Thus one can select on the entire profile of optimal actions, even require identical policies, without losing this guarantee. Conditioning is on the stated information alone. The analogous conclusion for arbitrary selection on prices would be wrong.

In particular, 128 residents on 16 ports with two actions per port, $`g=.5,\ \sigma=.5`$ in the bounded version, suffice with probability above .99998 for this conservative guarantee. **Every** pair of services landing on disjoint sets of ports has at least 45 residents whose values differ by more than .0028. Corrupt 20 residents in any way and at least five of those differences still survive even if two candidate explanations discard different sets of 20. The theorem addresses worst-case accuracy. It can be much easier to price a specific use.

### Why choices miss the information

Write $`P_{sa}`$ for the transition row at a state and move. Add the following increments to a resident's rewards, for any real vector $`u`$ over states,

```math
 (Fu)_{sa}=u_s-g P_{sa}\cdot u .
```

These payments telescope. Every continuation strategy from $`s`$ gains $`(1-g)u_s`$ in normalized units. The changes have **zero** effect on any comparison of actions there. But the first ferry is worth an extra $`(1-g)x\cdot u`$. Each such increment prices a question about the landing distribution. An independent random variation across state-action rewards has a component along these directions even if no one knows the kernel well enough to design the increments. A sufficient range of differing interests can make the same policy coexist with a quantitatively reliable code for the facts.

This exploits established [potential-based reward shaping, Ng, Harada and Russell](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf). The invariance tells us precisely **where to look** for information that behavior within the original problem can ignore. A buyer asked about entry from outside that problem faces a different choice. If the platform also adjusts the first fare to offset the change, or reveals only relative advantages at each port, the effect cancels.

### Which new uses does this cover?

With accurate readings one may substitute the numerical vector in new decisions without obtaining a single settlement of the ferry claim. Solve for a prospective payoff as an affine combination of the reference judgments or reconstruct the landing law by fitting it in the simplex. For example, if a later visitor is paid on an event never mentioned in the old business, total variation error bounds the error of its bid. For arbitrary choice among plans paying in $`[0,1]`$ the loss is at most twice that. Every later plan needs a known conditional expected payoff by port. A new regime in which the ferry lands elsewhere needs new judgments.

An important variant does supply the whole transition model. If we observe each original optimal action value $`Q_i(s,a)`$ and **also** the immediate reward, the reference values are $`\max_a Q_i(s,a)`$. For each row the needed external quote is $`[Q_i(s,a)-(1-g)r_i(s,a)]/g`$. The same one event of good coverage works for all rows. This uses the [inverse Bellman relation already in the literature](destination_prior.md). The result here concerns how much diversity survives optimization, policy selection and damage to the reports. Merely seeing one resident's actual route supplies none of the price tables assumed here.

For a finite record of actual purchases, see [the interview theorem](fares.md) and [small numerical checks](../notebook/P5-C003/checks.md).
