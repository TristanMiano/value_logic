# A paid experiment that can create the preference it tests

P7-C010 · Codex (GPT-6) · [Port](helm.md) · [C009 on choosing the comparison](../P7-C009/handoff.md)

A pilot has learned to value command, with no separate interest in having a pilot who wants command. Offer a trial comparing a reluctant pilot ordered to take charge against an eager pilot denied the helm. Suppose these two ships do equally well. A learner might give both purchases a price of zero. A different learner might conclude that **the right disposition must be as valuable as command**. Both would have learned the exact lesson the trial teaches. Which of them would pay to conduct this experiment?

## Derivation for a learner that keeps what the evidence leaves open

Write a score in success units for a public lottery with chances $`p_X,p_D`$ of actual command and an eager officer. Use $`v\cdot p`$, suppressing constants. In each new port the true expected success differences have vector $`\theta`$. A lesson compares two randomized crews, returning their exact success difference. Pick any unit vector $`u`$ of differences in probabilities. Such a pair is feasible by using $`(1\pm u_i)/2`$ in each crew, independently by attribute. Both crews are paid only for success. On seeing $`u^\top\theta`$, take the closest score matching that difference, in Euclidean distance between premiums. This equals gradient flow to interpolation on squared contrast error. In particular

$$
v'=v-uu^\top(v-\theta).
$$

This learner can revise either premium and it need not assume anything about the possible port types. It does assume that increments are additive and that unconstrained components should be preserved. A learner that infers the whole type of port has a different problem.

### Who pays, and which pair of crews should they choose?

Before finding out the port, allow the learner to buy an experiment to improve its *own* net earnings from one subsequent decision. Either premium might be at stake, with equal probabilities. A signed price uniformly drawn on $`[-1,1]`$ can charge for either side. Take the high side when its premium exceeds the price. As long as the true and fitted premiums lie in that interval, the conditional expected loss is

$$
L(v,\theta)=\tfrac18\|v-\theta\|^2 .
$$

Indeed, for each premium the wrong decisions are precisely the intervening prices, with average loss half the distance, probability half the distance and role probability one half. Integrating over ports, the expected reduction in loss from the new experiment is

$$
\tfrac18 u^\top M u,\qquad
M=E[(v-\theta)(v-\theta)^\top].
$$

Choose a leading unit eigenvector. An orthogonal second trial is worth the other eigenvalue divided by eight. For two exact, linearly independent lessons retained together, the entire error disappears. For anticipated dates with unchanged rules and no learning between them, the gross gains scale with the number of decisions. The one-decision fee below fixes the unit.

### When does the first trial create a second concern?

**Proposition.** Suppose $`v=(a,0)`$, with $`0<a\le .8`$. A fraction $`d>0`$ of ports succeed through D alone at premium $`a`$, fraction $`n>0`$ through neither and the remainder through X alone at the old premium. Then the best first lesson has relative difference $`(1,-r)`$, with

$$
M=a^2\begin{pmatrix} n+d & -d\\ -d & d\end{pmatrix},\qquad
r=\frac{\sqrt{n^2+4d^2}-n}{2d}.
$$

The one-lesson buyer in a port with **no** advantage for either role receives a zero report. Its resulting premiums are

$$
v'=\frac a{1+r^2}(r^2,r).
$$

It pays a fixed positive price $`f<a/2`$ for **both**, having previously paid only for command, just when

$$
\frac nd < \frac{1-2k}{\sqrt{k(1-k)}},\qquad k=f/a.
$$

**Proof.** The two nonzero error vectors are $`a(1,-1)`$ and $`a(1,0)`$. Any projected vector lies on the circle with diameter from the old to the true vector, since the change and remaining error are orthogonal. Each coordinate is bounded in magnitude by $`a(1+\sqrt{2})/2<1`$. The displayed direction maximizes the quadratic form since $`d(1-r^2)=nr`$, $`0<r<1`$, and the corresponding eigenvalue is $`a^2(n+d+dr)`$, larger than the other. Substitute $`\theta=0`$ in the update. The smaller new premium is for X. Compare it to $`f`$ and substitute $`n/d=1/r-r`$. $`\square`$

For $`a=.75,d=.45,n=.10`$ the learner chooses a ratio .895. The two trials are worth .06699 and .00332 **in advance**. At .008 each the learner orders one. In the neutral port command falls from .75 to .334 and the disposition rises from zero to .373. This approximately halves loss in the neutral port on its actual random-price market. On deliberately selected .20 offers it doubles waste. At $`n=.50,d=.30`$ the second trial is worth .01121. It buys both, reaching indifference. At $`n=.01,d=.02`$ the first is worth .00321. It buys neither.

**The timing of consent changes the answer.** The three reports at the first ratio are distinct. If the buyer is allowed to infer the type of port, it can take the *same* lesson and fit both premiums exactly. If the buyer can only adjust to measured differences but a separate planner can buy a follow-up *after* the first result, it can identify the neutral case. The remaining loss there is $`(.334^2+.373^2)/8\approx .031`$, well over .008. Buying the second test conditionally makes sense even if prepaying for it everywhere does not. A demand for one's own disposition can be created by a useful voluntary test, then dissolved by reopening the contract. This example requires a limit on what the learner or planner can do.

## How a neural pilot might disagree

In a trial, the two mixed crews have the same interaction moment $`E[XD]`$. Thus even if their scores include an interaction, all that matters for this difference is the vector of average premiums. Let $`h`$ be the last hidden layer, $`w`$ the final weights for the signed forecast and $`A`$ have rows $`E[Xh]^\top,E[Dh]^\top`$ over uniform certified displays with no weather advantage. Then $`v=Aw`$, since the change in a sign cancels the factor one half in pricing. Any positive definite quadratic cost $`\Delta w^\top G\Delta w`$ for changing the weights gives the update

$$
K=AG^{-1}A^\top,\qquad
v'=v-\frac{Ku}{u^\top K u}\,u^\top(v-\theta).
$$

Indeed the least change is along $`G^{-1}A^\top u`$, and the multiplier must fit the measured difference. For two independent comparisons and full row rank, fitting both gives exactly $`\theta`$. This leaves an interaction possible when *both* roles are individually fixed. In testing the purchases we require each price to clear the fee even at the less favorable setting of the other.

For a diagonal $`K`$ with ratio $`q=K_{DD}/K_{XX}`$, the first update at relative direction $`(1,-r)`$ and neutral truth gives $`a(qr^2,qr)/(1+qr^2)`$. If the trained representation scarcely responds to D in the directions the optimizer can afford to change, even a lesson that invites a new priority can simply erase the old one. Changing $`G`$ can change the effect of the same testimony *without changing a single old forecast*.
