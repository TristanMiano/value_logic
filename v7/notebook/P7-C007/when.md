# What if the end is not settled when the agent has to choose?

P7-C007 · Codex (GPT-6) · [Earlier game result](../P7-C005/power.md) · [Exact game solver](later.py)

An opponent will choose a row of a table. You will then choose an entry from that row. The game pays the entry **or its negative**, equally likely. When should the two of you find out which?

| Row | Game A | Game B |
|---|---|---|
| 1 | −2, 0 | −2, 0 |
| 2 | 0, 2 | 0, 2 |
| 3 | −1, 0 | −1, 1 |
| 4 | 0, 1 | 0, 0 |

The possible payoffs, multiplicities and numbers of choices are identical. If the sign is public from the start, you can secure zero in both games. If it is never disclosed the value is again zero. But a public announcement **between turns** is worth .5 in A and zero in B. After choosing a row the opponent can no longer prevent you getting half its range in expectation. The minimum range is one in A and zero in B.

There are well-established reasons to value flexibility ([Kreps](https://www.isid.ac.in/~dmishra/reading/kreps.pdf)), preserve the ability to achieve other rewards ([Turner, Hadfield-Menell and Tadepalli](https://arxiv.org/abs/1902.09725)), and consider which side acquires information in a game ([Pęski](https://marcinpeski.github.io/files/zs.pdf), [Gossner and Mertens](https://gossner.me/papers/the-value-of-information-in-zero-sum-games.html)). [C005](../P7-C005/power.md) used two opposite purposes to measure strategic control of an outcome. Here the new question is how much useful structure in the distinction between an end and its means is *lost in that comparison*. A system that has evaluated both possible ends could still be unable to price the very same announcement as a means.

## Proposition 74 · Even the whole competence curve can miss the value of timing

Suppose independently at every turn each player chooses optimally with probability $`q`$ and uniformly otherwise, anticipating the same future law. The two tables have the same informed value for either sign for **every** $`0\le q\le1`$. They still differ when the announcement is delayed one turn at full competence.

**Proof.** With a known sign the second player's row value is the signed mean plus $`q`$ times the half-range. The minimum is $`-1+q`$ in both games. The average of the four row values is $`3q/4`$. Thus the informed value in each is

```math
q(-1+q)+(1-q)3q/4=-q(1-q)/4.
```

The between-turn values follow from the ranges. In particular even taking both directions, arbitrary derivatives in competence, the uniform outcome distribution and the choice counts together would leave a strictly profitable decision unresolved at a price of .25 for the announcement.

## Proposition 75 · Whose next turn makes an end worth settling?

On a finite alternating tree after a candidate move let $`W_d`$ be the value to the initial player if the fair sign is disclosed publicly after $`d`$ further turns. No earlier observation or decision carries information about the sign. Assume fully informed optimal play after disclosure and optimal play on conditional expectations before it. Count a pass as a turn. Stop after depth $`H`$ by padding shorter paths with inaction.

```math
W_0=\tfrac12\big(V(f)+V(-f)\big),\qquad W_H=0.
```

Let $`p_d`$ be +1 for the initial player's turn and −1 for the rival's, counting from zero. Then

```math
L_d=p_d(W_d-W_{d+1})\ge 0,\qquad
W_0=\sum_{d=0}^{H-1}p_d L_d,\qquad G=\sum_{d=0}^{H-1} L_d.
```

**Proof.** At depth $`d`$ the earlier announcement lets just that mover choose differently depending on the sign. Conditional expectations of maxima dominate maxima of expectations. The inequality reverses for minima. Propagate the inequality to the root by monotonicity of the intervening max and min operators. They need not keep selecting the same path. The signed sum telescopes. With no announcement all terminal scores have zero conditional mean.

Thus $`W_0`$ measures a **balance**, while $`G`$ measures total variation in the public-timing curve. $`(G+W_0)/2`$ is the sum of gains for turns controlled by the initial player. $`(G-W_0)/2`$ is the counterpart for the rival. Neither sum is a payoff from a single schedule. These quantities can be learned targets. Some roles are predicted simply by who moves next. Predicting *how much* the timing affects a decision, or predicting the better action at a specific deadline, may need far more.

This is exogenous uncertainty about the criterion that will govern both parties, not voluntary goal invention. Replacing the announcement by private information, differentially informed rivals, strategic signaling, acquisition of new preferences in response to events or a change in the dynamics itself would change the problem.


## Proposition 76 · How many possible outcomes does it take to overturn a shared judgment?

Suppose both informed purposes **strictly** favor A over B. A fair sign will be drawn. Can postponing public disclosure until after the next move make B strictly better? In a deterministic perfect-information zero-sum game with optimal play as above, **four** distinct terminal scores are necessary and sufficient for this possibility when the next mover is the rival. If both the rival and the player first move blind, the minimum is **three**. Count the alphabet of the unsigned task $`f`$ (its values before choosing which direction to pursue), over both subgames. Allow forced turns.

**Proof.** Let $`l,h`$ be the least and greatest scores. The informed values $`U_+,U_-`$ for any candidate are a score and a negative score, by backward induction. At **any** disclosure time the rival can use a strategy minimizing the positive purpose, whether or not it turns out to be right. It guarantees at most $`U_+`$ under that purpose and at most $`-l`$ under the other one. Arguing likewise for the other sign, and letting the player use the corresponding securing strategies, gives

```math
\frac12\max(U_+-h,\ U_-+l)
\le W_d\le
\frac12\min(U_+-l,\ U_-+h).
```

The values refer to the same candidate throughout this display.

With two scores, strict preference forces A to achieve the two favorable extremes and B the two unfavorable extremes. The bounds put A at or above zero and B at or below, whatever the delay.

With three scores $`l<m<h`$ and the rival moving first, A has informed values at least $`m,-m`$, hence $`W_1(A)\ge W_0(A)\ge0`$. If B has either unfavorable extreme, the upper bound gives $`W_1(B)\le0`$. Otherwise B must have the two middle values. Then A has the favorable extremes and already attains the largest possible mean at disclosure zero.

With **four** scores $`l<a<b<h`$, choose between two ways to give the rival a decision. In A the rival must wait until its second turn to choose between $`a,b`$. In B it must choose $`l`$ or $`h`$ on its first turn. All other actions are forced. Informed A offers $`a,-b`$, strictly better than $`l,-h`$. But reveal after one turn and A yields $`(a-b)/2<0`$ while B yields zero. Even when either fixed purpose prefers to limit the opponent's powers, an agent with unsettled purposes may want the opponent to have **more power earlier**.

With **three** scores $`-1,0,1`$ keep B's immediate choice between the extremes. In A, after a forced first move the player chooses which pair the rival will select from on its next turn, either $`\{-1,0\}`$ or $`\{0,1\}`$. When informed the player secures zero for either purpose, beating B. If the choice of pair comes before disclosure and the rival's final choice afterwards, either pair yields $`-.5`$ in expectation. B yields zero. Inserting forced turns before disclosure extends the example to any fixed delay of at least two turns.

These thresholds concern **possibility**, with opposed purposes and a fair public draw. They do not follow merely from an increase in the number of squares on a board. Randomized transitions, partial competence, continuous approximations to the values and unequal priors do not automatically share the result.
