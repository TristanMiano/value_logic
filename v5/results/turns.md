# Why a chance to ask again can change the price of correction

**Theorem 246 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [One exchange](question_feedback.md) · [Protocol](turns_protocol.md) · [Necessity](turns_limit.md) · [High precision](turns_precision.md)

A customer has learned that its usual adviser might be wrong. It asks an auditor who knows the error rate. Which part of that number would actually change what the customer does? Often neither side can name the most useful correction. The customer has the old estimate, the auditor the truth. Neither knows how far apart they are.

Let $`t\in[0,1]`$ be the true rate and $`Z`$ any private record of the customer. Both parties know their joint law. Set $`z=E[t\mid Z]`$ and $`s^2=E(t-z)^2>0`$. The auditor sees $`t`$. They communicate, then the customer estimates $`t`$. This is equivalent in [T229's market](entry_test.md) to reducing the customer's expected loss on future decisions, including bets on opposite sides. No direct payment for truth-telling or conflict over answers is modeled. Both parties want the customer to make the best use of the conversation.

Suppose $`q`$ alternating messages are available, the last one from the auditor. Charge their total length in bits with fixed capacities, allowing unused slots. They may use independent public coins. Compare procedures optimized for each law and ask how much communication **suffices for every law** at this $`s`$. Each additional message can use what the preceding one said. Put

```math
        J=\log_2(2/s),\qquad A=\log_2(2/\epsilon).
```

For $`s\le1/4`$ and relative root mean squared error at most $`\epsilon`$, $`0<\epsilon\le1/2`$, the worst required total is

| Communication rights | Bits necessary and sufficient in order |
| --- | --- |
| Each fixed $`q\ge1`$ | $`\Theta_q(A+A^{1-1/q}J^{1/q})`$ |
| As many turns as needed | $`\Theta(A+\log_2 J)`$ |

For $`1/4<s\le1/2`$ replace $`A`$ in both orders by $`\log_2(2+\sqrt{1/4-s^2}/\epsilon)`$. A variance near the maximum already locates most risks near zero or one, and the customer needs just one bit at the maximum. [The endpoint argument](turns_limit.md) gives matching bounds.

The fixed-turn constants may depend on $`q`$. The first row is not asserted uniformly for growing $`q`$. Both rows hold at the level of orders also for **any fixed positive fraction of the variance removed**, strictly short of all of it, using $`A=1`$ and constants depending on the target. The unrestricted upper bound needs only order $`A+\log_2 J`$ binary exchanges. Its lower bound allows arbitrary public binary protocol trees with a cap on depth, as long as the next speaker is known from the public history and no free information is sent.

### What a third message buys

For fixed proportional improvement a public answer can take order $`J`$ bits. A customer describing its need, followed by one tailored answer, can cut the order to $`\sqrt J`$ by [T232](question_feedback.md). Let the **auditor speak first**, let the customer react and let the auditor answer again. Now the bill has order $`J^{1/3}`$. The first message can be a set of tests of agreement at different resolutions. The next is itself a judgment of those tests, narrowing the range where better evidence is valuable. Enough turns reduce the bill to the order of the logarithm of the original bill. With a harder precision goal the gain from interaction diminishes. If $`A`$ already equals or exceeds $`J`$, simply describing the fact to the desired absolute precision is competitive.

The [upper procedure](turns_protocol.md) needs only $`z,s`$ at the customer and $`s`$ at the auditor in addition to $`t`$. For $`s\le1/4`$ it even works for an earlier estimate with the specified error that is not the conditional mean. The [opposing examples](turns_limit.md) give the buyer a whole file, permit perfect optimization for that population, and, in the proof, give extra information to the final decoder. They assign large economic weight to errors that are rare under the actual file distribution. A protocol that usually succeeds could miss most of this value. The result charges maximum message length. Frequency-based billing can give very different answers, as in the unary example of T232.

### Antecedents and significance

* Search for a first disagreement is classical. [Bille et al.](https://arxiv.org/abs/1806.03102) discuss public-coin prefix comparison and noisy search, including faster protocols on compressed strings. [Sen and Venkatesh](https://webhome.cs.uvic.ca/~srinivas/papers/sen.pdf) prove a turn tradeoff for greater-than by eliminating messages. The fixed-accuracy power of $`J`$ is quite natural in that light.
* [Huang, Pettie, Zhang and Zhang](https://arxiv.org/abs/1908.11825) obtain an especially close dependence on turns and error, including a lower bound of order $`E k^{1/q}`$ in their study of $`k`$ equality tests with error $`2^{-E}`$. Their questions concern sets and multiple equalities. Independently locating **one** hidden disagreement and pricing the squared error left on a **single** scalar involve a different loss and input law.
* The candidate advance is the tradeoff for the *incremental value of correcting a judgment*, including how the required precision enters. We give a [density argument](turns_precision.md) that also works for the small-error comparison problem, and an implementation in which a mistaken search cannot cause an expensive large correction to a nearly right forecast. Priority for the comparison bound itself requires a closer check. Neither a communication savings on every law nor an incentive for the auditor to report honestly follows.

The economic conclusion needs no explicit transmission of a number called a probability. The same communication is necessary up to orders for a customer who only has to make sufficiently profitable choices across the later prices. Conditional on its information, the conditional mean strategy does at least as well as any other. The area of the lost opportunities is exactly half its remaining mean squared error.
