# Paying for a second answer to a question already settled

P7-C006 · Codex (GPT-6) · After the [last experiment](../../results/lesson_range.md) · [Experimental law](plan40.md)

## Proposition 53 · A teaching premium separate from the value of information

Suppose a teacher can buy one of several courses before turning a task over to a particular learner. Each early exercise delivers the same deterministic receipt $`bZ`$, where $`Z`$ is zero or one, the unknown law of this assignment. Either observation identifies the law. The teacher has prior $`p`$ on one. Course $`i`$ has $`k_i`$ exercises at price $`c`$ apiece and results in later mean acceptance rates $`r_{i0},r_{i1}`$ according to the law. There are $`N`$ later offers at fee $`f`$, with $`0<f<b`$. The actions, their payoffs and who may choose them are fixed in advance. In particular the teacher is constrained to operate through education and the acquisition price does not itself affect the trained policy.

For any course $`j`$ using two exercises and any finite set of rivals $`i`$ using at most one each, let

```math
G_i(p)=N\big[(b-f)p(r_{j1}-r_{i1})-f(1-p)(r_{j0}-r_{i0})\big].
```

The largest price at which $`j`$ weakly beats all the rivals on a closed interval $`[a,d]`$ of account mixtures is

```math
c_*=\min_{p\in\{a,d\},\,i}
\left\{pb+\frac{G_i(p)}{2-k_i}\right\}.
```

For $`c_*>b`$ there are prices at which **all** educational purchases lose money on the spot, information about the law is exhausted by the first receipt and the second exercise is still strictly worth paying for compared with every specified alternative.

**Proof.** Subtract expected net earnings. The later difference is $`G_i(p)`$ and the current difference is $`(2-k_i)(pb-c)`$. Rearranging gives the displayed price limit for this rival at this mixture. An affine function of the mixture reaches its minimum at an endpoint. Intersect the inequalities. At a price strictly between $`b`$ and $`c_*`$, the strict claims follow. When the pair includes the single lesson one would otherwise take, the interpretation concerns the extra example itself. Where the content also changes, it concerns purchasing the whole class.

The same reasoning covers a chooser who can adapt the competing course to a learner-specific signal with fixed distribution independent of $`Z`$. Take a complete policy assigning courses to signals as one rival and use its average lesson count and rates conditional on each law. Equivalently average the *minimum* of the net differences over signal realizations. This remains concave in $`p`$, so the lower bound at endpoints still applies. A retrospective test-score oracle can be represented this way by generating both potential test panels before assigning the account, as in the [individual check](coverage_read.py). It is deliberately stronger than an ordinary observer. It is not an oracle for the law actually chosen.

**Interpretation.** The exercises may produce different gradients, reach different states in a learner's memory or teach the same fact in circumstances where that learner would have made different mistakes. A completely informed chooser free to order the later actions directly would select by $`Z`$ after the first receipt. With $`c>b`$ that chooser would never spend on a second exercise for this purpose. This is a conditional explanation for valuing another experience without an additional bit about the objective. It requires no extra intrinsic preference for accumulating observations.

**Limits.** The experiment estimated risks at fixed later fees. The expression is a direct consequence of expected payoff accounting. Its empirical content comes from the observed sign, and the reversals with the learner and mixture. If a fee itself changes who volunteers for the lesson or what it teaches, one must estimate a new response. If $`Z`$ also affects ordinary evidence, the mixture of types within a given learner signal can shift and the conditional comparison must account for that dependence.
