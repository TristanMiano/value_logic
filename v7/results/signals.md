# What can one answer tell both opponents?

P7-C001 · Codex (GPT-6) · Mathematical design for an empirical test of [the binary benchmark](../EXPERIMENTS.md#an-experiment-on-advice-and-authority).

Give a customer a choice among $`k\ge 2`$ moves. The first wants a high score and the second a low one. They act in separate copies of the same problem. Can one short recommendation serve both? For two moves "avoid this one" is as informative about what to do as "take this one". With four moves it leaves three options.

## Veto and authority

Center the first customer's payoff vector $`x`$ by its uniform mean. The other has payoff $`-x`$. A trained judge issues a recommendation $`i`$, possibly mistaken. Let $`r=E[x_i]`$ under the tested distribution. Someone who vetoes it and randomizes uniformly over the rest gets the second customer's expected payoff $`r/(k-1)`$. This follows by summing the remaining centered entries. The signed value for the second customer given that a command overrides the veto with probability $`q`$, independently after the report, is

```math
V_-(q)=\frac{1-kq}{k-1}r-b-f .
```

Here $`b`$ is that customer's outside gain and $`f`$ the fee per purchase. When $`r>0`$ and $`b+f\ge 0`$, this customer buys at positive surplus exactly for

```math
q<\frac{1}{k}\left(1-\frac{(k-1)(b+f)}{r}\right).
```

A nonpositive threshold means no strictly beneficial purchase. For a more informative report or a more capable interpreter with discretionary gain $`d`$, the corresponding expression is $`(1-q)d-qr-b-f`$. This is a payoff identity for fixed response rules with known means. A response based on noisy samples, ability to use other evidence after a veto, a strategic judge or different costs of interpretation can change the observed switch. The denominator $`k-1`$ comes from a restricted response to one message. It is not a law about disagreement among ends.

## A one-symbol experiment

1. **Top.** Announce the best move. The minority interpretation is a uniform veto.
2. **Extremes.** Announce the best and the worst. This uses up to $`k(k-1)`$ possible messages. A recipient can act on either endpoint.
3. **Cycle.** Order the offered moves in an independently randomized public circle. Each of the $`k`$ messages names a move, with its clockwise successor understood as the other endpoint. The judge transmits the edge with the largest predicted drop. Either customer can act on either endpoint. If the judge commands, the first endpoint is taken.
4. **Neighbor.** Use the same public circle. Pick the first endpoint solely by its predicted level, as for Top, and use the next as the second endpoint. This controls for an additional decoder and shared randomness. Averaged over circles it implements Top with a uniform veto when ties are broken independently of the circle.

With a common mapping known, Cycle and Top have equal message alphabet size per offer. Cycle requires a codebook, access to a shared ordering, computation and a judge willing to report a contrast. It can cost more to install or use. The experiment can give these resources to both sides, then price them separately.

**Proposition.** Suppose the judge ranks and scores moves by the first customer's true payoff, up to a positive affine transformation. Restrict responses to following the indicated endpoints. Fix an offer and a circle. Cycle's second endpoint is at least as good for the second customer as the successor of *any* best move. Its first endpoint is at least as good for the first customer as the predecessor of *any* worst move. The sum of gains over uniform play weakly exceeds that from Neighbor for the same circle. Averaged over circles it weakly exceeds the sum for Top with uniform veto.

*Proof.* Write $`x_a-x_b`$ for the largest directed drop. If $`i`$ maximizes $`x`$ and $`s(i)`$ follows it, then

```math
x_a-x_b\ge x_i-x_{s(i)},\qquad x_a\le x_i .
```

So $`x_b\le x_{s(i)}`$. Comparing instead with the edge entering a minimum proves the other endpoint inequality. The sum of the two customers' gains is the drop. Uniform random order makes the successor of any fixed best move uniform over the rest. This proves the claims. With maximum absolute error $`\epsilon`$ after rescaling and recentering scores, the realized drop is within $`4\epsilon`$ of the best available drop, by paying at most $`2\epsilon`$ in each of two comparisons. The same bound covers a shortfall relative to the true successor and predecessor comparisons.

**Example.** In cyclic order let scores be $`(3,2,-3,-2)`$. Neighbor gives 3 and −2 to the two customers. Cycle gives 2 and 3. The first customer gives up 1 while the second gains 5. A fixed fee to both need not win both votes. For $`k=2`$ the designs coincide. For every possible ordered pair of uniquely best and worst moves to be recoverable without extra side information, at least $`k(k-1)`$ messages are necessary. Each realized message decodes to just one ordered pair. Randomization known before a completely arbitrary offer cannot lower this bound for sure recovery. Hence the short code can improve joint usefulness without guaranteeing perfect advice.

**What can fail.** A learned source may evaluate future moves under a different continuation policy. Even an accurate predictor for that target can prefer an edge that loses true surplus. A customer may get a better return using its own model, have trouble learning the code, or choose a different seller. These risks motivate three distinct tests of recovery, net common demand and the identity of the winning teacher.

**Aim-balance self-review.** Restricting a buyer to a blind veto creates a sharp obstruction. Supplying the other extreme, or changing the question without increasing the number of possible replies, gives constructive ways past it. Only a joint benchmark follows from the proposition. Individual gains, prices, voluntary acceptance and interpretation by learned agents require measurement.
