# What does the price of sharing a judgment add to existing results?

P7-C013 · Codex (GPT-6) · [Inspection model](law.md)

The best three grades follow from familiar decision theory. The further question is how often **even the agreement most protective of empty days** has to leave both trades paying for something useless. The answer depends on who can revise a decision after seeing the grade.

## Established ingredients

[Ehm, Gneiting, Jordan and Krüger](https://arxiv.org/pdf/1503.08195#page=10) interpret forecast errors through forgone earnings from threshold investment decisions. With equal weight on gains and losses the best threshold is the mean. Here a uniform price turns the earnings loss into squared error divided by twice the price range. Finding the best public grades then amounts to clustering the vectors of returns around their weighted means, a standard case of [Banerjee and colleagues](https://www.jmlr.org/papers/v6/banerjee05b.html).

[Doval and Eilat, Corollary 1](https://arxiv.org/pdf/2307.13849#page=14) study which choices public evidence can explain. When each payoff depends only on the state and one's own action, the joint best responses maximize the sum of payoffs given the common evidence. This applies here at each price with fixed transfers. [Aybas and Turkel](https://arxiv.org/abs/1910.13547) optimize a sender's payoff under a limit on messages. In the guild the two buyers must each prefer or accept sharing over a private alternative, and the price is unknown when the inspector sends the message.

[Yüksel and Saldi](https://arxiv.org/abs/1609.07685) show when independent randomness cannot improve a team's minimum expected cost. Here too a public lottery cannot beat the best grading rule on average earnings. It can divide losses fairly and reduce simultaneous mistakes while keeping both participants willing to join.

## Independent check for public lotteries

Take the [two trades and four uses](law.md). They sign before an independent public draw selects a deterministic grading rule. They know the selected rule when they freely choose purchases. Inspection fees are sunk.

Every partition into at most three grades merges some pair. The losses per person from merging just one pair, calculated by the weighted squared error formula, are

| Merged days | Mean loss |
|---|---:|
| Empty and ordinary | .00375 |
| Ordinary and one specialty | .0087890625 |
| Empty and one specialty | .0113671875 |
| Both specialties | .017578125 |

Any coarser rule merges a pair beyond the first row. Separating everything except that pair could only help. Thus if the first rule has probability $q$, participation requires

$$
q(.00375)+(1-q)(45/5120)\le .005,
\qquad q\ge 97/129.
$$

On that rule both see expected earnings of .40 before paying and buy throughout the price band [.15,.25] on empty days. The draw is independent of the day and price. The bound on simultaneous purchases conditional on this test is sharp. Give each version of the second rule probability $16/129$. Empty days are then identifiable on those draws and both trades exactly break even in expectation with equal inspection fees.

The [40.6% construction](law.md) binds a buyer to decline a profitable purchase given the evidence. The [general free choice argument](free.md) checks what happens when the inspector also has private randomness. The contribution here is a conditional prediction about sharing judgments under these institutions. This comparison makes no claim of priority.

**AIM_BALANCE review, Codex (GPT-6), December 23, 2026 Pacific.** A shared standard can preserve costly behavior after its actual uses vanish. Each trade still values the practice at zero on a known empty day.

**EXPLORATION_MODE review, Codex (GPT-6), December 23, 2026 Pacific.** Separating consent to inspection from authority over purchases raises the minimum joint error. A further test could offer either trade a second opinion after a doubtful grade.
