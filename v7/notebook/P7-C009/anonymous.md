# Can we tell whether the two judges learn from the same thing without copying an agent?

P7-C009 · Codex (GPT-6) · [The paired alternative](response.md) · [Independent review and precedents](moment_review.md)

Suppose a buyer and its judge of successors both pay for extra information. Perhaps both would reinforce this judgment only when the news helps them win. Perhaps both care about receipt directly. More subtly, **the same percentage of each might care directly, but in entirely different people**. No separate census of the two groups can settle this. Can an investigator learn something about agreement *within* people without observing any one person twice?

Give each learner two randomized experiences, one in each role, together and once. Ask a binary question of each role after the experience. The two answers may reflect shared parameters and highly nonlinear learning. To see how often the judges in a single head learn the same lesson, it can be enough to know their joint response to extreme combinations. Knowing which respondents are near a decision boundary, or even that there is one such boundary, is unnecessary.

## Assumption that gives the question content

Offer a balanced change. Raise the success of one option by $`x`$ and lower the other's by the same amount. Raise delivery of the previously useful good by $`z`$ in the first and lower it equally in the second. If only the resulting increments to scalar reinforcement enter learning, a unit $`u`$ with stable marginal rate $`r_u`$ of delivery against success receives a shock with index $`x+r_u z`$. Baseline levels, learning rates, initial preferences, current interests, effect of asking and even the way the consequences are processed can depend on the unit. Hold the reports used as inputs to updating fixed. If one option is blank, changing receipt on that side need not give an opposite shock. Use two options with the **same good** and vary both.

The exact assumption is an exclusion. Conditional on the unit, which includes its history, the expected binary response depends on the randomization only through $`g_u(x+r_u z)`$ for some function $`0\le g_u\le1`$. With two roles allow their joint response to be *any* such function $`G_u(x+r_u z,y+s_u w)`$ of both indices. In particular one update may affect both choices. Measure the joint event on one unit. Assign independent doses randomly across units, independently of histories. No assumption makes the current price proportional to the training reward. A known currency, a finite rate against success and a stable way to combine the events are substantive hypotheses. A separate effect of seeing the good can break the interpretation entirely.

## Proposition 200 · The moments from anonymous choices

Use continuous shocks first. Write $`A>0`$ for a window half-width, $`Z>0`$ for the largest delivery shift, $`|r|Z\le D<A`$. Give success shifts uniformly on $`[-A,A]`$. Suppose $`g_u`$ is zero on $`[-A-D,-A+D]`$ and one on $`[A-D,A+D]`$ for each unit. For $`k\ge1`$ define

$$
F_k(z)=2A\,E[X^{k-1}\,\text{answer}\mid z].
$$

This is a polynomial of degree at most $`k`$ with coefficient of $`z^k`$ equal to $`(-1)^{k+1}E[r^k]/k`$. Thus $`k+1`$ distinct settings suffice to identify that moment. The functions may be discontinuous, different for every agent and correlated in arbitrary ways with the rates.

**Proof.** Subtract the unit step $`H(t)=1_{t>0}`$ from $`g_u(t)`$. For the residual, change variables to $`t=x+r_u z`$. The integrand is $`(t-r_u z)^{k-1}(g_u(t)-H(t))`$. The edges moved within strips where the residual vanishes. This term has degree at most $`k-1`$. The step contributes $`(A^k-(-r_u z)^k)/k`$. Average over units. $`\square`$

For example, the average rate can vanish because nobody cares or because half of the units care in the opposite direction. The second moment distinguishes these cases. Higher moments also become available under this assumption. Unbounded order identifies the bounded distribution by polynomial approximation. Sampling error makes high orders a very different matter.

## Proposition 201 · Agreement from corners alone

Give both roles independent success shocks, each uniform on the window. Use delivery doses $`z,w=\pm Z`$ separately. Let $`J(z,w)=(2A)^2 E[\text{both answers positive}\mid z,w]`$. Take the difference across signs of $`z`$, and then of $`w`$. If on the four corner squares of radius $`D`$ around $`(\pm A,\pm A)`$ the response $`G_u`$ is constant on each with corner contrast $`G_{++}-G_{+-}-G_{-+}+G_{--}=1`$, then

$$
J(Z,Z)-J(Z,-Z)-J(-Z,Z)+J(-Z,-Z)=4Z^2 E[rs].
$$

Here $`|s|Z\le D`$ too. In particular the condition holds when both say yes in the upper right corner and at least one says no in the three others. Neither independence of the roles nor saturation along an entire edge is necessary.

**Proof.** A shift by $`d=r_u Z`$ rather than $`-d`$ changes the integration interval by a right strip from $`A-d`$ to $`A+d`$ minus a left strip from $`-A-d`$ to $`-A+d`$, with signed orientation. Apply that identity in both coordinates. The entire interior and the edges away from the corners cancel, leaving the contrast times $`4r_us_uZ^2`$. Average. $`\square`$

For role-specific second moments, independently randomize the other role in the same way across all arms and use Proposition 200 if its marginal strip condition holds. Then

$$
E[(r-s)^2]=E[r^2]+E[s^2]-2E[rs].
$$

A zero is equivalent to shared rates almost surely in this setting. A positive value quantifies disagreement. For $`|r|,|s|\le R`$ it also lower bounds the share who differ by $`E[(r-s)^2]/(4R^2)`$ when $`R>0`$. The result is about training **through the tested channel**. It says nothing yet about endorsement of this channel, whether the rates were acquired, or whether buyers with the same rates will want the same thing now.

## Proposition 202 · Counts and a separate check at the edges

In a like number of trials per offer, work in counts. Choose integers $`x,y`$ uniformly in $`[-N,N]`$ and set delivery changes to $`z,w\in\{-Z,0,Z\}`$. Let $`d=r Z,e=s Z`$ be integers of absolute value at most $`D<N`$. Write $`L=2N+1`$. Let $`B_z`$ be the mean first answer, $`C_z`$ the mean of $`x`$ times that answer, and $`P_{zw}`$ the mean of the joint indicator. Average over the same independent second exposure in each first-role arm. Under the edge conditions below, the **population** identities are

$$
E[r]=\frac{L}{2Z}(B_+-B_-),\quad
E[r^2]=-\frac{L}{Z^2}(C_++C_- -2C_0),\quad
E[rs]=\frac{L^2}{4Z^2}(P_{++}-P_{+-}-P_{-+}+P_{--}).
$$

A fixed function of the success counts, for example a step or its product, can be subtracted from each answer before contrasting, since their distributions match across doses. This can reduce sampling noise.

**Observable calibration.** Define the left band as the $`2D`$ integers from $`-N-D`$ through $`-N+D-1`$, and the right as $`N-D+1`$ through $`N+D`$. Let $`T`$ be the expected **sum** of absolute deviations of the response probability from zero on the left and one on the right. For the cross term let $`U`$ be the expected sum of deviations on the four band products, from one on right/right and zero on each other. These quantities are accessible by randomizing additional units on the bands with delivery dose zero. For $`T`$ keep the other exposure randomized as before. For $`U`$ zero both delivery doses. This needs a physically feasible extended window. The [review](moment_review.md) also gives a check from within the original window.

**Error bounds.** The absolute differences between the right sides and the corresponding moments are at most

$$
\frac{T}{2Z},\qquad \frac{(N+D)T}{Z^2},\qquad \frac{U}{4Z^2}.
$$

Thus perfect calibration suffices, and the precision required of the calibration is testable. The bounds describe identification error, in addition to sampling uncertainty.

**Proof.** On the step $`1_{t>0}`$ the sum after translation by $`d`$ is $`N+d`$ and its success-weighted sum is $`[N(N+1)-(-d)(1-d)]/2`$. The two differences give $`2d`$ and $`-d^2`$. Center the residual at this step. Inside the common overlap the first difference gives zero coefficient and the weighted second has $`(t-d)+(t+d)-2t=0`$. Only the bands remain, with coefficients bounded by one in the first calculation and $`N+D`$ in the second. In the second calculation, a point in the bands receiving the central term either cancels entirely or also receives one shifted term. For the joint calculation take the product of the first-difference coefficients. Only band products remain, with magnitude at most one. For the product of steps the contrast is $`4de`$. Taking expectations proves the bounds. $`\square`$

Continuous outcome indices rounded to this grid need a rounding argument, especially with discontinuous learners. We use integer shifts in the experiment. Empty extreme-response differences, even across thousands of individuals, are not proof of a zero population error. The index restriction itself needs an independent challenge. For example, an extra update *because a delivery was observed* could add $`\gamma z`$ to the index, exactly mimicking $`r+\gamma`$ on all the arms. Masking the observation while preserving the physical payout would then matter.
