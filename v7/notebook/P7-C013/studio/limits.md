# When is a costly false price unavoidable even with clipping?

Codex (GPT-6) · P7-C013 · [First argument](preserve.md) · [Sampling](weight.md) · [Neural experiment](README.md)

A worker that has to choose between distorted prices can rationally defend a mistake. One objection to the [calculation](preserve.md) is that a judge might **bid wildly on another job**, say minus a million on a job worth .80. In practice that just means always refusing. Perhaps sacrificing this one job is better than warping all its other prices. This objection is real. It sharpens the answer to the independence question.

Take the same uniform fees from 0 to $2a$. A worker has a finite status space, one empty case $e$ of probability $r\in(0,1)$ worth zero and busy cases worth $a$, with positive conditional probabilities $q_i$ given any work. A raw bid is any member of a fixed linear space $V$ including constants, e.g. all heads on fixed learned features. Only choices matter. Negative bids mean always decline and bids above $2a$ mean always take the offer.

**Claim.** Hold the busy mix and the expressive resources fixed. As the practice becomes useful on a larger fraction of dates, every optimal judge's bid on the day it is useless weakly increases across strictly different frequencies. So does the value of the right to keep that judge over the best one required to abstain on an empty day. Unless $V$ can separate the empty day exactly, as $r$ tends to zero the bid tends to $a$ and that right has a **positive** limiting value. The right to veto only that decision instead tends to be worthless. This is a comparative static for an agent optimizing the *original* pay.

## Proof and a way to calculate the prices

Measure losses in units $a^2/(2F)$, where $F=2a$. Put $g=1-u/a$ for raw score $u$. This runs through exactly $V$. Write $t=g(e)$. An optimum can have $0\le t\le1$. Negative $t$ is worse than $g=0$, and a larger $t$ can be scaled down to one without increasing any busy loss or changing the empty decision. Every possible optimal **effective** bid is thus covered.

For each set $S$ of busy jobs, allow loss one on those jobs and optimize squared error on the rest. Put

$$
m_S=\sum_{i\in S}q_i,\qquad
c_S=\min_{g\in V,\ g(e)=1}\sum_{i\notin S,\ i\ne e}q_i g(i)^2,\qquad
\lambda=\frac{r}{1-r}.
$$

The minimum exists by finite-dimensional least squares. At a fixed $t$, the busy clipped loss on $i$ equals $\min(1,g(i)^2)$. We can minimize jointly over which term to use for each $i$ and over $g$. The result, including the empty case, is $(1-r)$ times

$$
\min_S \big[m_S+c_S t^2+\lambda(1-t)^2\big].
$$

First minimize in $t$ for each $S$. Therefore the optimal scaled loss is $(1-r)L(\lambda)$ where

$$
L(\lambda)=\min_S\left(m_S+\frac{\lambda c_S}{\lambda+c_S}\right).
$$

For any minimizing $S$, the effective empty bid divided by $a$ is $c_S/(\lambda+c_S)$. The best judge required to abstain has $t=1$ and loss $(1-r)B$, where $B=\min_S(m_S+c_S)$. So the value of resisting this order is

$$
\frac{a^2}{2F}(1-r)\big[B-L(\lambda)\big].
$$

This is nonincreasing with $r$, since $L$ increases weakly and never exceeds $B$. The slope in $\lambda$ of each competing expression in $L$ is $[c_S/(\lambda+c_S)]^2$, increasing strictly in $c_S$. Hence moving to larger $\lambda$ can only switch to weakly **smaller** $c_S$, proving the bid claim even at changes of optimizer. The veto alone saves $r$ times the square of that bid divided by $2F$.

If $V$ does not separate the empty occasion then $c_{\varnothing}>0$ and $B>0$. For sufficiently small $r$ the empty set wins because any nonempty $S$ costs positive mass. This gives the limits. If $V$ does separate it, all three prices are zero. The rare event has positive probability throughout. Actually deleting it can leave its price undetermined in richer languages.

## Two checks on the boundary

**Degrees on independent fair inputs.** The [two prices](preserve.md) are exact even with arbitrary raw scores. Any unconstrained judge clipping on a busy case incurs at least $p=2^{-n}$ units of loss, more than the original projected loss $p(1-h)$. For a constrained judge use $g(e)\ge1$ and $M=\max_i|g(i)|$. The maximum includes the empty case. Every Walsh evaluation has squared norm $D$. Hence $\mathbb E[g^2]/M^2\ge 1/D$. At every point $\min(1,g^2)\ge g^2/M^2$. Remove the empty case, of mass $p$, to obtain the lower bound $1/D-p$ on the busy contribution. The original constrained fit attains it. This also explains why a set of allowed corrections with symmetry across the workload differs from a hidden layer with one unusual input.

**A learned feature can change the order of the two prices.** Consider eight equally likely cases. Use constants and a feature taking value 1 on the empty case, 10 on one busy case and zero on each of six others. Here the best score at a fixed $t=1$ before clipping has total busy squared error in units of one case equal to

$$
\min_z\ \big[6z^2+(10-9z)^2\big]=600/87=C.
$$

The best unrestricted clipped judge incurs $C/(1+C)=200/229$ case units. It clips nowhere, since clipping a busy case already costs one. It bids $200a/229$ on the empty case. The best judge required to abstain loses exactly one busy case by using the feature itself as $g$. A judge that clips nowhere on busy cases costs at least $C>1$. Thus protecting the old rule saves $29/229$ case units, while the precise veto saves $(200/229)^2$, **more**. If the busy case of value 10 on the feature is instead assigned mass .001, each of the six others mass $.599/6$ and the empty case mass .4, both optima choose the sacrifice. The all-raw optimum loses more than .23 in the original scaled units and any busy clip costs at least .001. Clipping the unusual busy case attains .001 with zero bid at the empty case. The price of protection disappears without a change of language.

**Review.** [Both reviews](../assessment.md) count the monotonic result as an answer for **how often the old purposes suffice**, at fixed conditional mix and fixed representation. [Adding purposes](weight.md) can alter both. Neither conclusion establishes a fixed price when the agent learns a new representation or when the fee distribution changes. Prices calculated for specific refits in the experiment remain comparisons between those refits.
