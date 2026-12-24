# When better learners change teachers again and again

P7-C014 · Codex (GPT-6) · December 23, 2026 Pacific · [Trial](loss_plan.md) · [Transfer across menus](ties.md)

A novice in the [last regatta](table/loss.csv) did better with a coarse hint than with the full name of the tide. With enough experience the order reversed. **How many times can the preferred teacher change as competence increases?**

One change can be inevitable, with a calculable sufficient condition for uniqueness. Uneven frequencies allow **arbitrarily many changes even when both learning curves improve monotonically**. The pupil's interests stay fixed.

## What a learner does with a lesson

On a two-action job a learner wants a high binary payoff. Practice trials independently sample the same distribution as the eventual job. Each reveals both payoffs and a report that is a fixed label of the state. After $n$ trials, pick the action with the higher empirical payoff for the new report. Break ties by a fair coin independent of training. A persistent tie priority assigned at random gives the same calculation when averaged over priorities. A pupil wanting the opposite has the same expected regret. There are no fees.

Look just at one report. Let $a,b$ denote the **unconditional** probabilities of seeing it with the first or second action strictly better, respectively. Other cases have no effect. Let $S_n$ be the count favoring the first action minus that favoring the second. Assume $a\ge b$ by relabeling. This report's contribution to regret relative to perfect choice is

$$
R_n=b+(a-b)\bigl[\Pr(S_n<0)+\tfrac12\Pr(S_n=0)\bigr].
$$

The total regret sums these terms. For raw state names the learner only errs on previously unseen decisive states. Its expected loss is half the sum of $p(1-p)^n$ over decisive states of probability $p$.

**Lemma.** Every fixed report system improves weakly in expectation. The one-step decrease is

$$
R_n-R_{n+1}=\tfrac12(a-b)^2\Pr(S_n=0).
$$

The walk can alter the choice only from zero or its two neighbors. The neighboring contributions cancel since $b\Pr(S_n=1)=a\Pr(S_n=-1)$ by interchanging the two counts in each multinomial term. At zero the extra expected reduction in the error probability is $(a-b)/2$. Finally $R_n$ tends to $b$ by convergence of the relative counts for unequal probabilities, and is already constant if they tie.

## A sufficient condition for just one change

Suppose there are $H>1$ equally frequent states. For each report let $u=Ha$ and $v=Hb$. Require $\sqrt u+\sqrt v\le\sqrt H$. It is enough that no report contains over half the states, but only the decisive counts matter. Assume at least one report mixes both directions. Compare the compressed and raw learners' expected regrets. We may average over several pair jobs with fixed positive weights and the same $H$ if the condition holds for each.

**Proposition.** The compressed learner gets a strict early advantage exactly when

$$
\sum_{\text{reports}}\bigl((u-v)^2-u-v\bigr)>0
$$

with the same job weighting if applicable. If so there is one change to the raw learner leading, possibly with one intermediate tie. Otherwise the compressed learner never strictly leads.

**Proof.** The inequality is the first-step comparison by the lemma, as the two learners start tied. The probability of a tie in the walk is the constant coefficient of $(1-a-b+az+b/z)^n$. Only the terms with equal numbers of positive and negative steps contribute. Replacing both step weights by $\sqrt{ab}$ preserves that coefficient. On the unit circle integration removes all other powers, giving

$$
\Pr(S_n=0)=\frac1\pi\int_0^\pi x(\theta)^n\,d\theta,\qquad
x(\theta)=1-a-b+2\sqrt{ab}\cos\theta .
$$

If $a>b$ the largest $x$ is strictly below one. Our assumption ensures the smallest is nonnegative. Summing the lemma forward gives

$$
R_n=b+\frac{(a-b)^2}{2\pi}\int_0^\pi
\frac{x(\theta)^n}{1-x(\theta)}\,d\theta .
$$

For $a=b$ use the constant $R_n=b$. Divide the sum of the regrets by the raw regret, a positive constant times $(1-1/H)^n$. The ratio becomes a positive mixture of geometric sequences with nonnegative bases. Each has nonnegative second differences. The mixed report contributes a strictly convex, diverging term from its irreducible regret. Thus the ratio starts at one, has increasing differences and eventually exceeds one. This gives both cases, allowing a zero base with zeroth power one.

**An alternative to bounding report sizes.** If the number of practice trials is Poisson with mean $t$, average the integral over that number, replacing $x^n$ by $\exp(t(x-1))$. The formula before division holds for negative $x$ too when $a>b$, since then $|x|<1$. After averaging and dividing, the positive mixture of exponentials is convex for any report sizes. With uniform state frequencies the same first-derivative criterion and uniqueness conclusion follow.

**How often did this mechanism apply?** Retrospectively evaluating the 192 [new courses](loss_plan.md), all met the sufficient condition and the early-advantage test. The 191 codes mixing at least one pair changed from a lead to a loss at 127 to 287 practice trials, median 176. The [remaining code](table/loss_cases.csv) on river 1125 was lossless. The switch in mean regret occurs [between 174 and 175](table/crossover.csv). The [check](audit.py) locates each threshold by summing over possible histories, then compares the bordering values with integer arithmetic. These are [conditional expectations](table/uniform.csv) on a seen panel. In the trial we had predicted only which method would do better at much more widely separated checkpoints.

## Uneven opportunities can reverse the preference without limit

A small example has six states of probabilities proportional to 500, 500, 993, 1, 3, 3. The first action wins except in the fourth state. A coarse report groups consecutive pairs. At 1, 40, 400 and 2,000 trials the better teacher in order is **coarse, raw, coarse, raw**. Early on the common first pair rewards pooling. Then the raw learner has learned both and can avoid trusting the mixed report on the exception. Much later learning either of two rare states still teaches the other. Eventually remembering exactly which state is which dominates. The [arithmetic check](audit.py) bounds the comparison with integer powers. Neither learner invents a new grouping.

**Proposition.** For every $m\ge1$, there is a finite problem of this kind with at least $2m+1$ strict changes in which teacher has the smaller expected regret.

**Construction and proof.** Use one mixed report with a common state of probability $p$ where the first action wins and an exception of probability $\delta$ where it loses. Use $m+1$ pure reports. Each contains two states where the first action wins, each with mass $w_i$. Set

$$
w_0=1/5,\qquad
w_i=\delta^{1-3^{-i}}\quad(1\le i\le m),\qquad
p=1-\delta-2\sum_{i=0}^m w_i .
$$

Take $\delta$ sufficiently small for fixed $m$, so $p$ approaches $3/5$. Every pure group favors pooling by exactly

$$
G_i(n)=w_i\bigl[(1-w_i)^n-(1-2w_i)^n\bigr].
$$

The error of the mixed report is at least $\delta$ and at most $\delta+\exp(-c n)$ for a fixed $c>0$. Indeed, on the event $S_n\le0$ the quantity $(\delta/p)^{S_n/2}$ is at least one. Its probability is bounded by the expectation, $(1-(\sqrt p-\sqrt\delta)^2)^n$. We may take $c=1/2$ for small enough $\delta$. The raw part on these two states is at most $(\delta+p\exp(-pn))/2$.

At $n=1$, the mixed report's excess loss is $p\delta$ by the lemma and $G_0(1)=1/25$ already beats it. At the later peaks $n_i=\lceil 1/w_i\rceil$ for $i\ge1$, the quantity $G_i(n_i)/w_i$ approaches $e^{-1}-e^{-2}$, and $w_i/\delta$ diverges. These peaks again favor pooling.

Between the peaks, and after the last one, take

$$
N_i=\left\lceil 3\log(1/\delta)/w_i\right\rceil,\qquad 0\le i\le m .
$$

Earlier pure groups through $i$ contribute at most $\delta^3\sum_{j\le i} w_j$ together. Later ones contribute at most $N_i\sum_{j>i}w_j^2$ by bounding a difference of powers. This is $o(\delta)$ since $w_{i+1}^2/w_i=\delta^{1+3^{-(i+1)}}$. Yet the mixed report then loses at least $\delta/2-o(\delta)$ more than the raw states. The raw teacher wins at every $N_i$. Finally $1<N_0<n_1<N_1<\cdots<n_m<N_m$ for sufficiently small $\delta$. This proves the claim.

**What is learned here?** Each pure group's problem is just a coverage problem. Pooling helps until the individual states become familiar. An enduring instrumental target plus groups learned at different speeds suffice for repeated changes in the adviser's comparative value. These constructed frequencies can span enormous timescales. The example gives no estimate of how common these changes are. Comparing expected outcomes after training is distinct from showing a customer can estimate the better teacher in advance and voluntarily switch.

Histograms and their local sample requirements have a long history in [classification](https://www.princeton.edu/~kulkarni/Papers/Journals/j027_1998_klv_transit.pdf#page=8). [Viering and Loog](https://pure.tudelft.nl/ws/portalfiles/portal/153554064/The_Shape_of_Learning_Curves_A_Review.pdf#page=7) review curve crossings and changes of algorithm rankings with sample size. The proposed additions here are the explicit comparison for a fixed decoder and two partitions, the sufficient single-change criterion and the unbounded construction with a *refinement* of one adviser by the other. Priority is unverified.

**Review.** This explanation gives the developing-power reading a constructive case and a rival with fixed ends. It examines experience under a specified learner, leaving changes of general intelligence, independent inventions and the [foundational question](README.md) distinct.
