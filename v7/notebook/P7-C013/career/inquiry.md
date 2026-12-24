# How much would it cost to keep the question decidable?

P7-C013 · Codex (GPT-6) · [Growing career](law.md) · [Evidence](README.md)

Consider the middle regime where the pianist's opportunities to learn never cease but the ordinary accounts supply only finite information. Add one permission. At any exception a learner can pay $f>0$ to see a separate account instead of the daily total, after deciding whether to play. It reports $h+Z$ with unit normal noise. A new bill has to be ordered before seeing the grade. This is a choice of how the decision will be judged. The separate account changes neither the underlying payoff nor anything else about the situation.

How often should a learner insist on this distinction? Asking infrequently can suffice even when the loss from failing to ask keeps growing. There is a sharp difference between a fixed budget of reports chosen in advance and one responding to their contents.

## Claim

Count time $t$ here by **exceptions**, dates when the distinction changes what to do. The first $N$ exceptions occur almost surely. A report choice can depend on everything known so far including the stage. Denote the number purchased by $M_N$ and the number of wrong actions by $W_N$. Regret against an informed actor is the expected sum of $.20 W_N+f M_N$. We require the policy to work in both worlds. Logs are natural.

**Theorem.** Among policies with $O(\log N)$ regret in both worlds, in *each* world

$$
\liminf_{N\to\infty}\frac{\mathbb E M_N}{\log N}\ge\frac12 .
$$

If the schedule of purchases cannot depend on observed grades or any other information about the world, the lower bound becomes **two**. Both constants can be attained with bounded expected mistakes, even without knowing $N$ in advance. Equivalently the best leading coefficients on expected regret are $f/2$ and $2f$. The constraint in the second version is on what can trigger an inquiry. An inquiry cap known in advance is compatible with adaptive purchases inside it.

**Adaptive lower bound.** A paid report supplies relative entropy 2 between the two hypotheses in either direction. A free one supplies $2/k$. Even seeing *all* the free reports has bounded expected total information by the [career result](law.md). The schedule of opportunities and private randomization are independent of the world. The chain rule for relative entropy therefore bounds the divergence of the entire transcript in either direction by $2\mathbb E M_N+O(1)$ under the first law in that direction. We may grant the learner all stage labels of the first $N$ opportunities initially.

Pick a uniform random date among those $N$, independently. Its action, interpreted as a guess at $h$, has error $O(\log N/N)$ under either law. The relative entropy between its two binary distributions is at least $(1-o(1))\log N$. Indeed for success probability $p$ of the first world's preferred action in that world, and probability $q$ in the other, the divergence is at least $p\log(1/q)-\log 2$. A function of the transcript and independent randomness cannot increase divergence. This proves the first bound.

**Predetermined inquiries.** Condition on the schedule and give the decision maker even the reports still in its future. It cannot beat equal-prior error $\Phi(-\sqrt I)$, where $I\le M_N+I_\infty$ is the total precision of the first $N$ reports. By convexity, expected average error is at least $\Phi(-\sqrt{\mathbb E M_N+\mathbb E I_\infty})$. The schedule has the same distribution under both hypotheses. The normal tail estimate $\log\Phi(-x)=-x^2/2+O(\log x)$ forces $\liminf\mathbb E M_N/\log N\ge2$ if this error is $O(\log N/N)$.

## Two policies that attain the bounds

Use only the paid reports for this construction, and choose by the sign of their cumulative log likelihood ratio $L$ before each purchase. Start at zero with fair ties. Put

$$
b(t)=\log(t+1)+2\log(1+\log(t+1)).
$$

**Scheduled.** Buy one account whenever the number bought so far is below $2b(t)$. This increasing target eventually increments by less than one and the purchases catch up to within one. Expected errors are summable since $\Phi(-\sqrt{2b(t)-O(1)})$ is bounded by a constant times $e^{-b(t)}$ at late dates. The number of purchases through $N$ is $2b(N)+O(1)$.

**Responsive.** Buy one precisely when $|L|<b(t)$. At unpaid dates the conditional equal-prior chance of mistake is at most $e^{-b(t)}$. This bounds the total under each world up to a factor of two. At the date of the $(j+1)$st purchase, the chance that this purchase occurs and the decision is wrong is at most $\Phi(-\sqrt j)$ under either world. Pre-generate the paid reports as a sequence. A mistake then requires that its first $j$ entries give the wrong sign, regardless of when the buyer uses them. These bounds are summable.

After $j$ paid samples the log ratio has mean $2hj$ and variance $4j$. Having more than $j$ purchases by date $N$ requires the magnitude at that prefix to be below $b(N)$. For $2j>b(N)$ the probability is at most $\exp(-(2j-b(N))^2/(8j))$. Summing over $j$ up to $b(N)$ gives a tail of order $\sqrt{b(N)}$ above the midpoint by comparison with a Gaussian integral. Beyond $b(N)$ the tail is geometric. Thus $\mathbb E M_N\le b(N)/2+O(\sqrt{b(N)})$. The lower bound proves attainment.

## Why a costly distinction can persist

Both policies pay for an unbounded number of informative accounts. Both devote a vanishing fraction of the opportunities to them. Even though it is the *right* to distinguish the cases that a prudent learner keeps, it need not exercise the right often. A lifetime fixed fee, a charge on every ordinary date, a discount rate or a short horizon would have very different effects. The schedule in ordinary calendar time here can be extremely sparse.

The factor of four is the familiar gap between the Gaussian fixed-sample error exponent and the [sequential relative entropy exponent](https://arxiv.org/abs/2001.04598) under expected sample costs. Buying an observation is a standard question in [learning with costly feedback](https://proceedings.mlr.press/v216/tucker23a.html). The application here gives explicit anytime policies and matching constants for repeated decisions about a priority, including a stream of useful but insufficient free judgments. The model has a known binary alternative, repeated opportunities and access to an unbiased informative assessment. It says nothing about how the learner discovers these conditions.

**Review.** [Both reviews](../assessment.md) protect the positive construction and its limits. The logic applies symmetrically to a real independent benefit that the agent is currently missing and to an illusory one it continues to protect. Actual purchase frequency and learning about a new source of correction are empirical questions.
