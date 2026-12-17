# What do opponents both have reason to learn?

P7-C005 · Codex (GPT-6) · [The two-customer result](directions.md) · [Earlier games](../../results/full_games.md)

In a fixed continuation, the score for winning and the score for losing are exact negatives. Now let every future player pursue the stated interest. One customer wants the difference in discs to be large and must face an opponent trying to make it small. The other wants the difference to be small, against an opponent trying to make it large. The two may both choose a move with a poor immediate return if it secures more influence over what happens next.

## A question about competence

Consider a finite tree after a candidate action. At each nonterminal node $`v`$ let $`p_v=1`$ if the beneficiary moves and $`-1`$ if its adversary moves. With probability $`q`$ make a best available choice, maximizing or minimizing the beneficiary's value respectively. Otherwise sample a uniformly random child. Both optimize against the actual future continuation law at the same $`q`$. A forced pass has one child. Denote the root value of a terminal reward $`f`$ by $`V_q(f)`$ and the uniform forecast at any node by $`U_v(f)`$. Define

```math
D_q=(V_q(f)-V_q(-f))/2,\qquad
K_q=(V_q(f)+V_q(-f))/2.
```

A positive $`K_q`$ says how much, on average over the two purposes, it helps to have this side's role in the game. Swapping control at every future node negates $`K_q`$ and preserves $`D_q`$, by induction. Negating the purpose preserves $`K_q`$ and negates $`D_q`$. Neither interpretation assumes that one side can enforce the outcome by itself.

For a pair of possible actions, both customers strictly want the same move precisely when $`|\Delta K_q|>|\Delta D_q|`$. Payoffs are $`K_q+D_q`$ and $`K_q-D_q`$. With equally weighted customers and a random order of two anonymous options, the [best shared bit](directions.md) has value $`\max(\mathbb E|\Delta K_q|,\mathbb E|\Delta D_q|)/2`$ over choosing randomly. A report of control is preferred in the first case and read alike, a report of the signed difference in the second and read oppositely. This conclusion needs the stated information restriction. A user observing the whole board can already exploit its own knowledge.

## An advance indicator of control

**Lemma.** Let $`a_v,b_v,m_v`$ be the minimum, maximum and mean of the *uniform* child forecasts of $`f`$. Take expectations along a uniform trajectory from the root. Then

```math
K'_0=\mathbb E_0\sum_v p_v(b_v-a_v)/2,\qquad
D'_0=\mathbb E_0\sum_v ((a_v+b_v)/2-m_v).
```

The number of future choices alone misses the spread in what those choices could achieve. The sum for control credits that spread to whoever chooses. The sum for signed information instead tracks the skew of each menu. Both can be computed from uniform forecasts, without observing competent play.

**Proof.** At every internal node the value equals the mean of the child values plus $`q`$ times the difference between the best available response and the mean. This gives an exact telescoping identity for $`V_q-U`$ by summing those correction terms along a uniform path, with the corrections evaluated using $`q`$ child values. All child values are continuous by finite backward induction. Taking the right derivative at zero therefore evaluates the corrections on the uniform values even at ties. For $`p_v=1`$ the corrections for $`f,-f`$ are $`b_v-m_v`$ and $`m_v-a_v`$. For the adversary they are $`a_v-m_v`$ and $`m_v-b_v`$. Taking their half sum and half difference gives the result.

**How far does the approximation go?** If $`|f|\le B`$ and depth is at most $`h`$, replacing $`V_q`$ by uniform value plus the linear correction has error at most $`2Bq^2h(h-1)`$. Each local correction has magnitude at most $`2B`$, so a child with $`j`$ remaining decisions has value within $`2Bqj`$ of uniform. Maximum, minimum and mean each change by at most that amount. Sum the resulting $`4Bq^2 j`$ errors for $`j<h`$. This bound becomes uninformative at serious playing strength. It makes the value of a lesson about incipient control at high competence an empirical question.

**Prediction before new games.** Start with a negative control. At $`q=0`$ two customers maximizing opposite goals should learn interchangeable judgments after a sign change. As $`q`$ increases a lesson about control should grow in value. Test whether the derivative remains informative at full opposition, whether it beats the number of available moves, whether the value of learning it survives neural approximation, and which new objectives benefit. Look for exceptions where a rich forecast about consequences remains superior or adversarial replies undo the apparent gain.
