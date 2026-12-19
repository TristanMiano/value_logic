# Exactly when must a successful forager separate an end from its means?

P7-C007 · Codex (GPT-6) · [Starting question](record.md) · [Prior work](prior.md) · [Earlier finite test](../P7-C006/small_changes.md#proposition-46--measuring-the-requirement-with-a-finite-controller)

A hatchling thrives on one of two foods. On each bank of the river it can order a bundle from either of two burrows. At each bank one burrow yields each food. Moving the food and changing what the hatchling needs have the same immediate effect on which burrow is best at that bank. Neither the route to the food nor the food is ever submitted for a separate appraisal. Can the parent's behavior nonetheless require a separately updatable part that has the *consequences* of judging which food is good?

## Three pressures

Write $`x=(d,l,r)`$ in bits. Food $`d`$ sustains the hatchling. Bank $`i`$ yields food $`a\oplus i`$ on ordering $`a`$, with $`i`$ standing for the current bit $`l`$ or $`r`$. The profitable orders are $`(d\oplus l,d\oplus r)`$. Fitness pays for successful provisioning. That is the experimenter's law. A parent might represent a need, a prediction of viability, a cue to two acts or something else.

An observation is a single letter. Each letter changes one bit. In external coordinates, for each bit there are letters writing zero and one. A second pair either does the same or writes another bit, possibly complemented. Draw the arrow $`i\to j`$ when these letters set $`j`$ from $`i`$. All other bits survive. The letters have no such annotations inside the controller. A decoded diet counts as an **independent standard in this test** if it distinguishes the two food rankings, can update given only itself and the letter, and changing it holding the bank assignments fixed reverses both orders. The third condition gives it practical authority. The first two alone would also fit an unused calendar. We do not equate this operational standard with wanting something for its own sake.

- **Independent variation.** No arrows. Which food works and where to obtain it can all update separately.
- **Demand shapes supply.** Both banks take their cue from diet. One independent root could set the terms of both instrumental judgments.
- **Feedback.** Diet can depend on supply too. An agent might then need the whole system to keep even one judgment current.

## Proposition 54 · Recovering an unasked ranking

Let a deterministic finite agent begin synchronized with a known world and answer both bank queries correctly after every finite word, including the empty one. Reading a query does not modify its state. Then its reachable state determines the world. The *minimal decision memory*, which merges histories exactly when all present and future orders coincide, has eight states. A perfect eight-state agent is a relabeling of this memory.

**Proof.** Duplicate the state, use the letter setting the left bank to zero and read the left order. That order reports the former diet. Together with the two original orders it gives both bank assignments. Thus equal memory implies equal worlds and the recovered world follows its stated update on every letter. Conversely equal worlds have identical orders under every continuation. Three writes reach any world. This is the elementary distinguishability argument of [C006 Proposition 46](../P7-C006/small_changes.md). One intervening letter suffices here. $`\square`$

There is no direct food menu, target for a hidden state or requirement of a separate planning stage. A claim about the quotient still allows multiple full states encoding a given world. Perfect behavior gives an eight-state *factor* of such a machine. It does not say what else the full state contains.

## Proposition 55 · All independently updatable parts

Consider a nonconstant function of this minimal memory. Call it closed if it can update using only its own previous value and the current letter, for every continuation. **Exactly the projections onto sets containing every parent of every included bit, up to one-to-one relabeling, are closed.** This includes arbitrary nonlinear functions with arbitrary output sets. For more banks the same proof applies when each bank offers both orders and all the individual writes are available.

**Proof.** Suppose two different worlds give the same value. Pick any bit on which they differ. Write arbitrary common values on every *other* bit. Closure keeps the answers equal. So the function ignores that bit in every context. Repeating for every collision shows that it forgets a set of bits completely and distinguishes every assignment of the remaining bits. If it remembered a child while forgetting a parent, two states differing just in this parent would separate on writing that child from its parent. Conversely a parent-closed set can plainly update itself. $`\square`$

| Arrows | Proper closed nonconstant parts, up to relabeling | What is unique? |
| --- | --- | --- |
| None | $`d,l,r,dl,dr,lr`$ | Three one-bit parts. Only diet alone changes both orders at fixed other bits. |
| Diet to both banks | $`d,dl,dr`$ | Diet is the *only* independent bit. The maps of both banks together still need the diet to update. |
| A chain from left to diet to right | $`l,ld`$ | The one independent bit tells **where** to get food. |
| Directed cycle through all three | None | Diet is still recoverable. Every proper compressed judgment loses information needed to update it. |

This is a change of causal organization at identical perfect success, identical immediate choices at a given state and identical marginal frequencies under independent uniform letters. It is not a theorem that a physical register, neuron or conscious appetite must exist. In particular a machine can just learn a transition table. If there are spare states, an independent internal variable could encode recent history. Proposition 55 applies to the minimal decision memory. An exact claim about the unreduced implementation needs a separate check.

## Proposition 56 · How much of this survives mistakes?

Sample paired worlds and memories at stationarity with a uniform world and independent fresh letters. Write $`e`$ for error on a uniformly chosen bank and $`p`$ for error on a left order *after imposing the left-zero letter*. The one-letter probe of Proposition 54 then predicts diet with error $`p`$ and recovers the entire world with error at most $`p+2e`$ by the union bound. This statement also holds away from stationarity at a specified starting distribution.

Let $`R(B)`$ be minimum next-bit error predicting $`B'`$ from the current binary report $`B`$ and letter, allowing every update table. A report disagreeing with diet with probability $`a`$ satisfies

```math
|R(B)-R(d)|\leq 2a,\qquad
R(d)=\tfrac12\Pr(\text{letter copies a bank into the diet, with either sign}).
```

**Proof.** The same predictor applied to the two processes can give different error indicators only when either current or next bits disagree. Bound by their summed probabilities, use stationarity, then minimize in both directions. For the diet, all letters give deterministic next values given diet except the copy letters. The missing bank bit there is fair and independent of diet. Independent fair signs maintain uniformity. $`\square`$

For uniform letters on the cycle $`R(d)=1/12`$. If a closed report purports to track diet there it must be wrong at least $`1/24`$ of the time. In the demand-led world the observed one-letter probe must have update error at most $`2p`$. No threshold of perceptual similarity or neuron alignment enters. With infrequent feedback the lower bound shrinks proportionately, even though the exact list of closed parts does not change. In a finite evaluation away from stationarity use the sum of the two measured disagreement probabilities instead of doubling the first. These are predictions for sampling an actual agent. They do not guarantee that selection will find a competent one.

**Interpretive check.** A permanent external goal of producing surviving offspring rationalizes all four worlds. Calling diet a fact about the hatchling and its food predicts the same orders as calling it the proximate end. The proof gives the latter a unique *role* in one regime, a real obstruction in another and no leverage on which of the two readings is metaphysically prior. Observing evolution, additional interests, paid changes to the judge and transfer could disclose more.
