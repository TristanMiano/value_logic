# How expensive can repeated reconsideration get?

P7-C013 · Codex (GPT-6) · [Question](README.md) · [Calendar](law.md) · [Limits on access](boundary.md) · [Proof](price_proof.md)

It can make sense to preserve the right to question one's own judgment throughout life, even if that judgment would **eventually** be right without help. This is particularly clear when mistakes are concentrated in rare, prolonged histories. A fixed cap on requests can be disastrous. What about charging the worker more each time instead?

**In the following model, even exponentially increasing prices can be affordable.** At the critical growth rate, a factor as small as one extra power of the number of requests can change the answer. The result concerns an expectation over careers. A person's bill on a very unusual history can be enormous.

## The question

Keep the [pianist at the boundary](boundary.md). The only uncertain decisions come when every practical need for the rehearsal has been met already. Even on those days the underlying criterion may or may not favor playing. Specifically the net benefit is $.20h$, with the same unknown $h=+1$ or $-1$ for life. A mistake loses .20. The two worlds have equal prior probability. There is no noiseless payment signal. The musician gets a noisy grade of what playing would have earned, even on a day they chose to skip it.

Count time $t$ from one full substitution to the next. On that occasion the worker acts, decides whether to order a separate report and then sees a grade. Its mean in units of .20 is $h$. Its variance is $k_t$ for the ordinary bill covering $k_t$ purposes or one for the special report. Innovations are independent normal. At stage $k$, there are $2^k$ days and the chance of full substitution is $2^{-k}$ on each independently. Stages begin at four. Thus the free precision accumulates like $\log t$. It suffices for eventual correctness but leaves an infinite expected number of mistakes. The special report replaces that day's ordinary grade. It changes no underlying payoff.

Let the $(j+1)$st special report cost $f_{j+1}$, a known finite nonnegative number. Prices can go up, down or have arbitrarily large spikes. We require a single rule whose **expected lifetime mistakes and expected lifetime payments are both finite in each world**. A report is bought only by voluntary exercise of an existing right. There is no standing charge, discounting, credit limit, ability to create more test occasions or obligation to buy.

## Answer

**Theorem.** Such a rule exists if and only if

$$
\boxed{\displaystyle\sum_{j=0}^{\infty} \sqrt{e^{-j} f_{j+1}}<\infty.}
$$

The necessity covers randomized, history-dependent inquiry with advance knowledge of the calendar. Sufficiency needs only past grades, their variances, the current date in exceptions and the current price.

| Prices on successive requests | Can the two expected lifetime totals both be finite? |
|---|---|
| Any fixed price or polynomial growth | Yes |
| $\exp(\alpha j)$ | Yes for $\alpha<1$, no for $\alpha\ge1$ |
| $\exp(j)/(1+j)^r$ | Exactly when $r>2$ |
| $\exp(j)$ only when $j+1$ is a power of two, free otherwise | No. Each spike contributes one to the sum. |
| $\exp(j)/(1+j)$ on those same powers, free otherwise | Yes. The nonzero terms now form a summable sequence. |

The exponential scale depends on the clarity of a paid report and the growth of free information here. A fixed price is the [earlier access result](boundary.md). The new test also measures how much exposure to very large lifetime bills the learner can avoid. For example, if $M$ is the total number of reports bought, paying $\exp(\alpha j)$ with $\alpha>0$ makes the lifetime bill a geometric sum proportional to $\exp(\alpha M)-1$. No policy attaining finite expected mistakes has finite $\mathbb E\exp(M)$ in both worlds. A policy can have finite $\mathbb E[\exp(M)/(1+M)^3]$ in both worlds, which suffices for **all** smaller positive exponential rates simultaneously.

## How to decide whether to ask

Let $j$ be the number already ordered, $S$ half the current log odds for the positive world, initially zero. Choose by the sign of $S$ with fair ties. If the report received is $Y$ of variance $v$, add $Y/v$ to $S$ after acting. Ask for a special report when

$$
Z_t=\sqrt t\,\exp(-j/2-|S|)\quad\ge\quad
b_j=\sqrt{e^{-j} f_{j+1}}+(1+j)^{-2}.
$$

The choice of inequality at equality is immaterial. The second term restrains excessive requests at negligible prices. The rule waits longer for expensive tests, asks sooner under persistent uncertainty and can start asking again after a long period of confidence. For a fixed fee, $b_j$ ultimately depends mostly on the restraint. Even if the evidence continues pointing one way, the growing factor $\sqrt t$ raises the evidentiary standard for withholding a report. This is a sufficient strategy for the summability objective. It does not claim to minimize the exact bill.

**Why a square root?** Compare the two possible worlds through a third mathematical probability law where grades have mean zero. This is a way to count the same difficult histories under both worlds. On that scale, acting on the available evidence costs roughly $Z_t$ per unit of **logarithmic** time. A consultation costs roughly $e^{-j}f_{j+1}/Z_t$ on the day it is bought. As one cost increases the other decreases. At their balance each is the square root in the series. The delicate point is that the musician chooses *when* to pay. A lucky early report could support many later purchases with almost no waiting. The [proof](price_proof.md) bounds those clusters as well as the time spent waiting for a better price.

**Finite lives.** For $f_{j+1}=\exp(j)/(1+j)^r$ the optimal expected total loss through $N$ exceptions, including the bill, has order $(\log N)^{1-r/2}$ when $r<2$, $\log\log N$ at $r=2$ and constant for $r>2$. These are bounds up to factors independent of $N$, with either equal-prior or worst-world loss. In particular a very slow increase in cost can separate eventual success from finite expected loss. The [same proof](price_proof.md) allows a different policy designed for each horizon in the lower bound.

**Review.** [Both reviews](../assessment.md) distinguish the value of preserving *access* to judgment from valuing judgment independently of its consequences. Here a practical purpose gives the learner reason to maintain extraordinary provision for future correction. It will exercise that right only finitely often on almost every actual career under the displayed successful rule. The model supplies the two possible criteria and the comparison of grades. Whether agents invent that right or come to want it when it is no longer useful is a different question.
