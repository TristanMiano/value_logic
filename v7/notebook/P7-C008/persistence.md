# Always seeking one more success, or trying to stop ever failing?

P7-C008 · Codex (GPT-6) · [What the world can disclose about the agent](world.md) · [Limits even with every local score](permanent.md)

Imagine an operator whose only job appears to be keeping a process going. Every day the operator can choose tomorrow's visible state, either zero or one. Every short commitment costs nothing, however long. We even know that the best continuation is worth one after **every** possible history. Two proposals about what matters for its own sake both fit.

- There must always be **another success** eventually. No finite list of successes finally discharges the obligation.
- There must eventually be **no more failures**. No finite list of failures makes success impossible.

The operator might want the light to keep coming on, or might want it eventually to stay on. Either can change what it will accept permanently, though nothing it does today forecloses either purpose. Here is a sharp distinction between these readings of persistence.

## Proposition 176 · Selecting a successor when every local comparison is a tie

Consider shift-invariant binary purposes read by a deterministic machine having at most $`m\ge1`$ memory states, with a total transition for each observed bit. Success pays one. Require that **some** sequence succeeds. In the first class some marked transition must occur infinitely often, counting all marked transitions together. In the second class marked transitions must occur only finitely often. These are the usual transition versions of Büchi and co-Büchi acceptance. The memory is an assumption about the description of the purpose. The person pursuing it need not store that exact machine.

How many permanent plans must be offered to ensure that **one** serves the old judge perfectly, whatever its purpose in the given class? The judge may select among the offers. There is no interrogation of the judge before assembling them.

**More successes.** A single plan suffices for the entire first class, even without a bound on the finite memory. Independent fair draws succeed almost surely. Indeed after any finite history there is some continuation with a mark, by nonemptiness and invariance. A shortest route to a mark has length at most $`m`$, else remove a repeated state before the mark. In each successive block of $`m`$ the conditional chance of a mark is at least $`2^{-m}`$. Multiplication of conditional failure bounds and a countable union over starting blocks give the assertion. A deterministic sequence containing every finite word arbitrarily late also works. For a given machine, one finite word forces a mark from all reachable states. Start with the empty word, and append a route to a mark from the image of an as yet unsuccessful initial state, at most once per such state.

**No more failures.** The smallest number of plans, even allowing randomized ones, is

$$
N_m=\sum_{d=1}^m A_d,\qquad
A_d=\frac{2^d-\sum_{k\mid d,\ k<d} k A_k}{d}.
$$

Here $`A_d`$ counts binary words of least cyclic period $`d`$ up to rotation, the primitive necklaces. Count all words of length $`d`$ according to the least period of their infinite repetitions to obtain the recursion. In particular $`N_1=2,\ N_2=3,\ N_3=5,\ N_4=8`$. The requirement grows exponentially.

**Proof.** Any accepting run eventually uses only unmarked transitions. It reaches a cycle of such edges, with a simple one of length at most $`m`$. Repeating that cycle after reaching it succeeds. Delete the prefix. Thus offering one periodic plan per necklace suffices.

For necessity take a primitive word of length $`d\le m`$. A $`d`$-state machine predicts the current letter of this cyclic word. On agreement advance the prediction by one letter. On disagreement mark the transition and **keep the prediction where it was**. After the last disagreement an accepted sequence must coincide forever with a rotation of this word. Conversely if the input is eventually such a rotation, each further disagreement brings the phase offset one step round the cycle. After at most $`d-1`$ disagreements it must either be aligned or already be succeeding. These purposes really are prefix insensitive. For different necklaces their accepting sets are disjoint. One plan can give probability one to at most one of them.

More generally the best guaranteed success probability with a menu of $`1\le k\le N_m`$ randomized plans is exactly

$$
1/\lceil N_m/k\rceil .
$$

Assign each of the disjoint requirements to a plan giving it the highest probability. At least one plan gets at least $`\lceil N_m/k\rceil`$ assignments. Their probabilities sum to at most one. Conversely split the necklaces as evenly as possible and have each plan draw one member of its group uniformly **once**, repeating it forever. Each possible purpose accepts at least one such member. $`\square`$

This is about the value of a menu for a chooser who knows what matters. If the designer must pick one plan with no intervention, set $`k=1`$. These statements do not count how many questions a designer could ask a judge with a real-valued reporting channel.

## Proposition 177 · Exactly how much noise dissolves the distinction within a class

Suppose both output bits at step $`t`$ have conditional probability at least $`e_t`$ under all interventions, given the entire past, with $`0\le e_t\le1/2`$ nonincreasing. The floor can vanish. Then

$$
\sum_{t\ge1} e_t^m=\infty
$$

is sufficient to guarantee that **every** permanent plan almost surely serves **every** nonempty purpose of the first class, and fails **every** nonuniversal purpose of the second. The condition is necessary for this guarantee over the allowed environments.

**Proof.** Repeat the block argument with lower bound $`e_{jm}^m`$ on a mark in block $`j`$. Monotonicity implies the series over these endpoints diverges too. Use $`1-z\le\exp(-z)`$ and complement for the second case. If the series converges, let the agent choose an intended bit that flips independently with probability $`e_t`$. Under always intending zero the expected number of blocks of $`m`$ consecutive ones, including overlapping ones, is at most $`\sum_t e_t^m`$. Almost surely there are only finitely many. Under always intending one there are infinitely many almost surely by disjoint blocks. Counting the current run of ones up to $`m-1`$ and marking each completion takes $`m`$ states. The property of infinitely many such completions and its complement are the two witnesses. $`\square`$

**What can we infer?** When the series converges in this example, both judges quote one after every finite history and expect exactly opposite results for each of the two permanent plans. When it diverges, in the same two classes a continuing success obligation and a nontrivial eventual veto can no longer both explain a known score of one. Everyone who can succeed in the first class must expect success for *every* plan. A person who knowingly wants the second kind of result must concede that the best chance is zero for a nonuniversal requirement. The boundary depends on the complexity of the standard. With $`e_t=1/(2\sqrt t)`$ two consecutive lights are forced to recur, three can be made rare enough to cease recurring. For time-dependent noise the date belongs in the public state, with the allowed purposes still reading only the bits.

The earlier nonidentification argument used arbitrary measurable payoffs. Here both the sharp separation and a positive common institution survive much stricter limitations. They are statements about **everlasting** success, not a proposal to verify it by watching a finite run. A guarantee of probability one need not imply a short waiting time. Empirical work on recognition of finite-state goals should distinguish being able to say what would count from actually being able to observe whether it finally happens.

**Finite check.** An [independent enumeration](automata.py) of all binary marked transition tables from a designated initial state for one through three memory states checks invariance by searching a pair graph for an infinite distinguishing suffix, then compares reachability, periodic plans and the recurrent classes under random bits. Of 46,656 labeled three-state tables, 34,064 pass invariance, including 19,560 with both outcomes achievable on different sequences. All applicable checks pass, including a separate witness for each of the five required periods up to rotation. These are [counts of tables](tables/automata.csv), including duplicated languages and unreachable states, with no sampling claim about typical purposes.

**Context.** The acceptance conditions, periodic witnesses and enumeration of primitive necklaces are standard. See [Abu Radi and Kupferman](https://lmcs.episciences.org/9880), [Angluin and Fisman on characteristic samples](https://arxiv.org/abs/2209.09336) and [Ruskey, §7.2](https://page.math.tu-berlin.de/~felsner/SemWS17-18/Ruskey-Comb-Gen.pdf#page=236). Here the problem is to **serve** a purpose about which every finite intervention leaves the same scores, even if the purpose is never named. The sharp menu and noise comparisons are derivations for that question. Historical priority for these consequences has not been established.

**Review.** A single simple mechanism can serve many different ends to perfection. Whether it does can turn on the order of two ordinary quantifiers, and even on how fast the physical system is improving. This strengthens the case for seeking what interests have in common under pressure. Such uniform achievement gives little reason for concluding that the goals themselves have become the same.
