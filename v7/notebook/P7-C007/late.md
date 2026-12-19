# When can one reply do the work of two?

P7-C007 · Codex (GPT-6) · [First calculation](inquiry.md)

The same person can rely on a purpose on Tuesday and on the available means on Wednesday without requesting information on **both** days about **both** issues. This creates a particularly sharp challenge for inferring the organization of a decision maker from the number of channels it uses.

## Proposition 88 · One conditional inquiry reproduces a pair

Use the two independent inquiries of [Propositions 85–86](inquiry.md), based on a possibly imperfect model obeying the same reversal symmetry, with ties decided by fair coin. The model-based optimal decision for each offer given the replies is the sign of

```math
t_1 b_1(x)+t_2 b_2(x),\qquad
b_j(x)=\mathbb E_{\rm model}[T_jY(x)].
```

If the final offer is seen before asking, **exactly one** of those inquiries suffices to reproduce this decision in distribution for every fixed offer and every potential reply pair. No change to the two learned rules, employers, competence or decision model is necessary. This holds even on a new distribution that violates model assumptions, provided the replies that would be observed are unaffected by the choice of inquiry. It does not assert optimality there.

**Proof.** The unnormalized expected gain is one quarter of the displayed score by the same reversal argument. Follow the sign-adjusted reply of the larger absolute coefficient. On equal positive magnitudes choose the channel uniformly at random. The two decisions now agree when the adjusted replies agree and agree *in law* when they differ. At two zeros simply guess. The same argument applies to any odd binary decision rule of two bits, since its values on (+,+) and (+,−) determine the other two, giving just projections and their negatives in the deterministic case. The distribution assertion concerns single decisions. It need not preserve joint correlations across a series of choices with shared replies.

Suppose obtaining one answer costs $`p>0`$ regardless of use. With these two alternatives and the offer visible, the model should ask just the strongest available one when $`\max_j |b_j|>p`$ and otherwise it can decline. The best two-answer **nonadaptive** program cannot pay for the extra answer. If the offer is concealed, the value of arranging two different answers before the offer can be strictly positive. In raw model units the difference between two arranged and the better single arranged reply is

```math
\mathbb E\max(|b_1|,|b_2|)-\max(\mathbb E|b_1|,\mathbb E|b_2|).
```

It is positive exactly when each strictly dominates on a positive fraction of offers. The value of this particular kind of separation can therefore be a value of **timing**. For many upcoming decisions about the same employer, asking once about each issue in advance can still be cheaper.

## Change what the student already knows

Reveal the controller and leave a fair unknown purpose. Suppose on one decision the payoff difference is +2 or −1 according to the purpose. Each of two inquiries reports the purpose independently with accuracy .75. One reply makes it optimal to follow that reply, earning .75 on average. With two replies choose the second move only if both votes are negative. A positive purpose then earns $`2(1-2/16)=1.75`$ in expectation and a negative purpose $`2(9/16)-1=.125`$, giving .9375 overall. Even the best possible use of just one of these replies loses .1875. Neither reply is interrogating a second unknown issue.

Thus it is possible to ask one question where both distinctions are useful across decisions and to need two where **only one** is uncertain. The proof with a fair pair used the absence of a shared payoff bias. This example preserves fair replies across cases but violates that premise. It also shows why rationally paying extra for another independent check need not imply another end.
