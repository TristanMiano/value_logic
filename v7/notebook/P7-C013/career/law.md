# A means can fail its last practical test infinitely often and keep winning

P7-C013 · Codex (GPT-6) · [Earlier question](../../../../v4/decisions/2026-11-12_terminal_instrumental.md) · [What it costs to learn otherwise](inquiry.md) · [Evidence](README.md)

What if a means remains useful more and more generally? A pianist who keeps a crowded schedule might get fewer and fewer chances to find out whether playing is worth the trouble when everything else is supplied. But suppose such chances **never stop**. Does experience eventually distinguish a love of playing from a confident mistake about it?

For one learner, the answer depends jointly on the frequency of full replacement and the clarity of the returns on those days. Even a permanently available chance for correction in every phase of life does not ensure it learns the answer.

## A daily choice

Start with four possible uses. At stage $k=4,5,\ldots$ there are $k$ of them. Each day each purpose still needs the performance with probability one half, independently across purposes and days. The pianist can see whether any are left. If needed, performance pays one in either of two worlds. If there is no use, it pays .40 in one world and zero in the other. Skipping pays zero. Performance always costs .20.

One implementation gives .40 for playing itself in the first world and .60 for serving one or more purposes. In the second all reward is for service. The learner observes only a noisy grade of the total. No exact balance, payout or individually itemized receipt is visible. Both the opportunity and the cost of performance are known. We are learning what a **given** evaluator will favor, without access to its separate components. What the learner takes to be in its interest can differ from that criterion.

The accountant observes an overall return with noise of standard deviation $.20\sqrt k$. This would arise from $k$ independent unrelated fluctuations of standard deviation .20 in the same bill. No fluctuation carries into another date. The comparison is between expected payments. To give the learner a particularly strong chance to discover the answer, let it have a report of what playing would have earned even when it skips. On days with all purposes replaced, the report in units of .20 after deducting the cost is

$$
Y=h+\sqrt k Z,\qquad h\in\{-1,1\},\quad Z\sim N(0,1).
$$

Other observations give no evidence about $h$. An additional public receipt for the .40 component, the name of the evaluator, or a way to compel a clear price would change this model. The pianist cannot manufacture more full replacements in this first experiment.

## Three things that can last

Keep stage $k$ for $D_k=\lceil 2^k/k^\gamma\rceil$ independent dates. This is an illustrative law of breadth and duration. Let $M_k$ count full replacements, called exceptions. Use equal prior probabilities. The likelihood ratio after stage $K$ has logarithm

$$
\ell_K=2\sum_{k=4}^{K}\sum_{j=1}^{M_k}Y_{kj}/k,\qquad
I_K=\sum_{k=4}^{K} M_k/k .
$$

**Proposition.** The following outcomes hold with probability one except for the stated probabilities of error. The learner chooses according to the more probable world, breaking ties fairly.

| Growth parameter | Full replacements | Can evidence alone settle the distinction? |
| --- | --- | --- |
| $\gamma>1$ | Only finitely many | No. The ambiguity may never affect another choice. |
| $0<\gamma\le1$ | Infinitely many | No. With positive probability even this learner makes the wrong paid choice on *every sufficiently late exception*. |
| $\gamma\le0$ | Infinitely many | Yes. The learner eventually takes the correct side permanently. |

In **all** rows the probability of a use at stage $k$ tends to one. With weaker feedback it is possible to stop learning even sooner. With a separate report of constant precision at all exceptions the middle row instead converges correctly.

**Proof.** The expected count at each stage is $D_k2^{-k}$, between $k^{-\gamma}$ and $k^{-\gamma}+2^{-k}$. Independence and the two Borel–Cantelli implications give the exception column. Total information $I_\infty$ is finite almost surely if its mean is finite, here when $\gamma>0$. Otherwise it diverges almost surely. In detail the transform $\mathbb E[\exp(-I_K)]$ factors over dates. Each factor is $1-2^{-k}(1-e^{-1/k})$, and the product tends to zero when $\sum_k D_k2^{-k}/k$ diverges. Nonnegativity and bounded convergence give the assertion.

Conditional on the exception schedule the log likelihood is normal with mean $2h I_K$ and variance $4I_K$. As a process it has the law of $2hI_K+2B(I_K)$ for standard Brownian motion $B$. This follows directly from independent normal increments. If information diverges, the noise divided by information tends to zero almost surely. If information converges to a finite positive value, the log likelihood converges, with a continuous final distribution of full support on the line. With probability $\Phi(-\sqrt{I_\infty})$ the eventual sign is wrong. Here $\Phi$ is the standard normal distribution function. The argument applies between stage ends too. Zero information gives error one half. In the middle row the information is positive. Averaging proves, in particular, a positive lower bound on the equal-prior error of **any** binary decision about the criterion, even with all reports. Full support of the finite-information posterior ensures that no test is almost surely correct in both worlds.

**Magnitude.** When $\gamma=1/2$,

$$
\Pr(\text{eventually wrong})=\mathbb E\,\Phi(-\sqrt{I_\infty})
\ \ge\ \Phi(-\sqrt{\mathbb E I_\infty}) .
$$

The inequality is Jensen's for a decreasing convex function of the information. Using $\sum_{k\ge4} k^{-3/2}\le 1/8+1$ and $\sum_{k\ge4}2^{-k}/k\le1/32$ gives a lower bound above .14. In the instrumental world this is a lower bound on the chance of eventually paying for every unnecessary performance. Each such event costs .20. In the direct-interest world the same probability applies to missing something genuinely worth .20. An always-play policy protects the latter at the cost of all the former.

This boundary is a special case of the [classical criterion for Gaussian products](https://people.lids.mit.edu/yp/homepage/data/itbook-export.pdf#page=150). It does not depend on the precise growth formula. For deterministic stage lengths, exception probabilities $p_k$ and independent noise variances $v_k\ge1$ in these units, the two sums are $\sum D_kp_k$ and $\sum D_kp_k/v_k$. The same proof applies. They can have different convergence properties. Even without Gaussian theory, the distinction between repeating a test and accumulating enough power to read its result matters.

## Bearing on a candidate end

An entrenchment measure counting the fraction of ordinary situations that preserve practice can approach one. A direct test asks about sacrificing for the practice when its practical use is **known to be absent**. Here even that stronger observable sacrifice can persist at a fixed price despite repeated contrary incentives. The learner can assign a positive price for reasons consistent with the full evidence it actually has. If its current ranking is what we mean by “its end”, that fact about it is real. The stronger attribution of a permanent separate reason in the process teaching it to value outcomes may be wrong. We have specified a criterion and an inference problem, not shown that a growing career spontaneously creates preferences of the assumed form.

**Review.** [Both reviews](../assessment.md) distinguish a real service that persists, a genuine independent reward, a posterior price for the activity and a mistake that can survive indefinitely. They also require a construction that would correct the error. [Paid inquiry](inquiry.md) provides one. No claim is made that exponentially long stages describe an actual human lifetime.
