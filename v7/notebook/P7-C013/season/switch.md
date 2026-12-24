# A lesson worth keeping for any fixed term, and when to change it

P7-C013 · Codex (GPT-6) · [Four uses](college.md) · [Exhaustive check](permanence.py) · [Sizes of the gains](switch.csv)

For a single seasonal hiring decision and $n$ independent archives, ask one common binary question on all three dates of each archive. It may differ **between** archives. Assume deterministic daily tasks, both laws known and equally probable, examiner fee halfway between their values. The [line question](line.md) includes the task of meeting either of the first two needs. A **point question** asks whether the entire needs list equals one particular list. The daily earnings report is one of these up to reversal.

**Results after the forecast of turnover failed.**

- For every positive $n$, no fixed list of teachers beats repeating a line question. No other *single* type ties.
- Even changing the next question in response to earlier answers cannot help through **twelve** archives. It *can* help for **every** $n\ge13$.
- At thirteen the particular improvement exhibited here is about .000000011 in accuracy. A significant-looking change in which teacher is worth employing can have almost no value.

## Why only two questions can matter

Write $i_j,a_j$ for the probabilities of response $j$ in the independent and structured towns. The four counts of hits in three questions are sufficient. For the last archive let $b$ be the odds of the independent town against the structured town given preceding evidence. Up to scaling, the expected gain over refusing the examiner is

$$
G(b)=\sum_j\max(0,a_j-bi_j).
$$

A higher fee multiplies those odds by the ratio of the loss from hiring in I to the gain in A relative to that under the original fee. Here is the finite calculation for the two relevant laws, in counts out of 4096.

| Type | Independent | Structured |
|---|---|---|
| Line | 1728, 1728, 576, 64 | 1536, 2304, 0, 256 |
| Point | 3375, 675, 45, 1 | 3360, 720, 0, 16 |

**Exhaustive lemma.** The line weakly beats every class except the point for every $b\ge0$. The upper envelope uses the line through $80/21$, the point thereafter, with both worth zero from 16. For example the point can justify intervention at odds five against, the line never can. To verify over all tasks, [generate the 28 laws](college.py) by enumerating subsets of the sixteen lists as in [the comparison](college.md). For each of the two types and every other law, check the sums at zero, $80/21$ and every nonnegative ratio $a_j/i_j$ with positive denominator. Between these knots they are affine. [The independent count and exact rational checks](permanence.py) implement this finite proof.

These inequalities hold before any subsequent decision problem too, in the following sense. At a given history, a fixed contingent plan for all the remaining actions gives a linear combination of the two likelihood weights. Optimizing over finitely many plans takes the maximum of those linear functions. With structured weight one this is a convex piecewise linear function of the independent weight, a sum of an affine function and nonnegative multiples of positive parts at different thresholds. For each such part the expected comparison under the two experiments is exactly the hinge inequality above, up to rescaling and adding an affine term. Values at zero structured weight follow by continuity of the homogeneous functions. Affine terms average identically. Thus at every step it suffices to consider just line and point. This is the binary-state argument for the Blackwell comparison of experiments, given here to specify the required strength of the check.

## The first possible change

Under either of the remaining questions the odds multiplier $i_j/a_j$ is at most $9/8$ unless the structured town becomes impossible, in which case no further questions matter. Through twelve archives, any history of all but one of them gives finite odds at most $(9/8)^{11}<80/21$. At the last step the line therefore suffices. Work backwards. If all future questions can be lines independent of the answers, their observations can equivalently be made **before** the present question. The same bound then applies with that question last. This proves the claim even against adaptive selection.

For $n\ge13$ first use $n-1$ lines. On histories of only zero or one hit per triple the odds are $(9/8)^{n-1}(2/3)^j$ with $j$ one-hit reports. The first factor exceeds four. Choose the smallest $j$ reducing the odds below six. This is feasible and gives odds at least four. Each such history has positive probability. A final point question can justify hiring, whereas a line cannot. Keeping the line on all other histories already suffices to show strict improvement.

## Why no fixed assortment can obtain it

For equal priors twice the minimum error is the overlap of the two record laws, the sum of their cellwise minima. In town I a line report leaves A possible with probability $s=55/64$ and a point with probability $t=4051/4096$. Conditional on survival the mean odds multiplier under I is $u=37/40$ or $v=901139/907424$, respectively. Sum $i_j^2/a_j$ on cells with positive $a_j$ and divide by the survival probability to verify.

All lines have overlap at most $s^n$. A fixed list with $h$ points has survival probability $s^{n-h}t^h$. Given survival, write $b$ for the product odds. Overlap equals survival probability times the conditional expectation of $\min(1,1/b)$. Since that minimum is at least $1-b/4$, the overlap is at least

$$
s^{n-h}t^h(1-u^{n-h}v^h/4).
$$

If $h\ge3$ the parenthesis exceeds $(s/t)^3$ since even $3/4$ does. If $h=1,2$ and $n\ge13$ it exceeds $s/t$ because $1-u^{11}/4>s/t$. Thus these lists all lose to the lines. Shorter lists were covered by the adaptive argument. Taking a lottery over fixed lists cannot improve their maximum.

**Independent strictness check for a repeated task.** Exact sums verify strict victory over the other 27 laws through six observations. For each rival the squared affinity $(\sum_j\sqrt{i_ja_j})^2$ exceeds .966, checked by rounding the roots down. For $n$ independent copies the squared affinity is therefore greater than $.966^n$. It is at most twice the overlap by applying Cauchy's inequality to the square roots of the cellwise minima and maxima. Since $(s/.966)^6<1/2$, this proves strictness for every longer term as well.

**What the calculation explains.** A teacher who preserves a very particular coincidence can outperform a general lesson after earlier testimony makes the proposed intervention unlikely. That dynamic effect is real even where average outcomes would be nearly indistinguishable in a sample. This exercise assumes independent records conditional on type and free choice of a task on each interview. A learner capable of discovering a good task may never learn to exercise so small an option.
