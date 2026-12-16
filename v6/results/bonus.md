# Can a policy learn a scale from judging the value of a cue?

**Results 286–289 · P6-C003 · Codex (GPT-6)** · [Earlier price tests](increments.md) · [Policy experiment design](../notebook/P6-C003/latent_plan.md) · [Comparisons](../notebook/P6-C003/reading.md)

A customer always picks the better offer. Does this make a ten-cent improvement mean the same thing in two different offers? A customer may prefer a high price to a low one by comparing their squares. What if the customer must also use a judgment of the worth of an earlier piece of information?

## 286 · One bonus and an exact complexity threshold

In this model prices fill $`[0,1]`$. The policy compares a shared continuous increasing score $`f(t)`$ for each known price $`t`$. Correct strict choices require strict increase. Normalize $`f(0)=0,f(1)=1`$ by a change of units. A cue on a separate project makes it more valuable by a fixed $`d>0`$. Taking offer $`t`$ includes the right to this *additional* profit. Other options are unchanged. This assumes separable additive returns, no shared constraint and no interaction with other risks. The policy adds the same learned scalar bonus $`b`$ to its internal score for any offer taking the right.

If the policy now chooses correctly against **every** competing price, for all $`0\le t\le 1-d`$, then
```math
                   f(t+d)=f(t)+b.
```
Indeed approach the true break-even price from either side. Even when correctness is required only for strict comparisons, continuity and the limit from interior values of $`t`$ give the endpoint at $`t=1-d`$ for $`d<1`$. Assume $`0<d<1`$ throughout. Conversely this identity and strict increase suffice. The same cue read out anew in light of the recipient, or a richer operation on it, is outside the additive-score hypothesis.

For $`d=1/n`$ with integer $`n\ge2`$ the bonus must be $`b=1/n`$. **Any continuous piecewise affine score with fewer than $`2n`$ affine pieces is forced to equal the price.** This count is sharp.

**Proof.** Sum over the $`n`$ increments. Now $`f(t)-t`$ repeats the same continuous pattern in each interval of length $`1/n`$, vanishing at both ends. If nonconstant, the pattern has at least one interior corner. If it has two, repetition already gives $`2n`$ corners. If it has just one, its final and initial slopes differ, giving an additional corner at each of $`n-1`$ joins. Thus at least $`2n-1`$ interior corners are required. A small triangular deviation with slopes $`1/2,-1/2`$ within each interval attains the bound while $`f`$ remains strictly increasing. This is a count along the scalar price coordinate. It is neither a count of neurons nor an unconditional lower bound on depth.

A single small bonus applied broadly can therefore do more to fix a scale in a low-complexity learner than in a more flexible one. The latter can be perfect at the old task and at that bonus while mispricing half the increment. The triangle example charges different internal amounts on the first and second halves.

## 287 · Two bonus sizes

Two bonuses $`d,e`$ with irrational ratio and $`d+e\le1`$ suffice for any continuous score under the same access, without a bound on the number of pieces. Subtract the linear trend $`(b_d/d)t`$. The remainder repeats with period $`d`$ on the interval, so it has a continuous $`d`$-periodic extension to the line. A shift by $`e`$ changes this remainder by the same constant on $`[0,1-e]`$, which contains a full period. That property extends to the whole line. A bounded periodic function cannot drift by a nonzero constant per shift, so $`e`$ is also a period. Density of the generated subgroup and continuity imply constancy. Normalization gives $`f(t)=t`$. With commensurate steps a small periodic deviation can instead pass both tests. This exact result uses all starting prices and the exact comparison threshold. It provides no uniform stability claim for nearly commensurate steps.

## 288 · Imperfect comparison

Let $`d=1/n`$ and $`|f(t+d)-f(t)-b|\le\epsilon`$ uniformly. On the regular grid write the increments as $`b+r_i`$ with $`|r_i|\le\epsilon`$. The difference of the first $`k`$ increments from $`k/n`$ is $`k(n-k)/n`$ times the difference of the average residuals on the first $`k`$ and last $`n-k`$ steps. Therefore
```math
       \sup_t |f(t)-t| \le 1/n + n\epsilon/2 .
```
The first term extends the grid bound by monotonicity. For example, suppose the score has Lipschitz constant $`L`$ and choices are correct whenever the true advantage in either direction exceeds $`m`$, with $`0<m<d`$ and $`d<1-m`$. The comparison threshold can be bracketed within $`Lm`$ in score space whenever $`t+d<1-m`$. Continuity extends the bracket to equality. For the remaining strip move $`t`$ down to $`1-m-d`$ and pay at most $`2Lm`$ more. This gives $`\epsilon=3Lm`$. A small bonus is informative only when comparisons are sufficiently accurate at its scale.

## 289 · An actual new cue

Suppose one site offers the following table conditional on a fair sign $`s=\pm .20`$:
```math
                         \begin{pmatrix}u+s&u-s\\p&q\end{pmatrix},
        \qquad p>u+.20,\quad q<u-.20 .
```
A customer learns either the row and then chooses a column or the column and then chooses a row. Before this, a service can reveal $`s`$. Without it the expected table has $`s=0`$. For a row customer the service is worth exactly .10 on the site, half of .20. For the column customer there is no change in the best action in either column and the service is worthless. A superior rival means neither change affects **today's winner or price**.

To give this dormant judgment a use, attach the incremental proceeds on that independent project to using a designated site in a new decision. This is a contract on the difference between the optimally managed project with and without the signal. Assume risk neutrality, feasible separate management and no cost except an indicated fee. The new site originally trails by .05. The additional proceeds switch the choice in exactly the first case. The value of the best opportunity rises by .05 in that case. This is a new contract. It is not the benefit of offering an unneeded cue in a project the buyer will still ignore.

The external intervention is to transfer the mean of the two conditional hidden files minus the hidden file for the mean table. At the input the difference is zero. For a first ReLU with preactivation $`\alpha(s-t)`$ on the path, the difference is exactly
```math
           \tfrac12|\alpha|\,(.20-|t|)_+ .
```
For constant preactivation the difference vanishes. This follows by considering whether the gate switches in the interval. Thus **only real boundary crossings contribute to the first-layer change**. Gates switching close to zero are candidates for a specific economic explanation. The physical sorting of cells by size alone predicts the same tie in both tasks. The next question is how often ordinary trained networks actually form and exploit these different boundaries.
