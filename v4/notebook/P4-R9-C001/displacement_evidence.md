# Which measurements distinguish a neutral revision from an apparent return?

### A single midpoint can hide substantial local pressure

Let a verified private price occupy a grade $i$ between 0 and $n$. At each grade an editable holder can move up with probability $p_i>0$, down with $q_i>0$, or stay. Observe it until it first reaches an endpoint. Let $h_i$ be the probability of hitting $n$ first after a displacement to $i$, with $h_0=0,h_n=1$. Conditioning on the first step gives

```math
\frac{q_i}{p_i}=\frac{h_{i+1}-h_i}{h_i-h_{i-1}}.
```

The increments are strictly positive: their ratios are positive and their sum is one. Thus a linear exit profile at **all** the interior grades is equivalent to equal up and down tendencies at every grade. Holding probabilities cancel. If every $h_i$ is within $\delta<1/(2n)$ of $i/n$, every adjacent directional odds ratio is between $1/K$ and $K$, where $K=(1+2n\delta)/(1-2n\delta)$. Bound each increment by $1/n\pm2\delta$. This is a certificate *conditional on the accuracy of the exit profile*, not a finite-sample confidence statement.

For four steps, ratios $(1,1,1)$ give exit probabilities $(0,.25,.50,.75,1)$. Ratios $(4,1/4,4)$ give $(0,.10,.50,.60,1)$. Both pass an exact midpoint-to-either-end neutrality test. Displacing to a second grade detects the second process, and the full profile identifies where the pressures act. On this same grid, a profile uniformly within .01 of linear limits the odds ratio to about 1.174 either way. These first-step identities are standard for a birth–death chain. Their use here distinguishes scarcity of *revision opportunities* from signed *restoring pressure*. If some grades can be jumped, the simple inverse requires a revised transition model. [Exact reconstruction and 125 small-chain checks](assays.py)

### An action can reveal an old end as well as change it

Suppose each person already has a fixed private orientation, equally often red or blue. Two ratings independently misreport it with probability $e$. A separate consequential choice agrees with it with probability $a$, independently conditional on orientation. Select only those people whose first rating disagrees with their choice. The probability their next rating agrees with their choice is then

```math
\frac{e(1-e)}{ae+(1-a)(1-e)}.
```

The denominator counts the two ways the first rating and choice can differ. For the numerator, the next rating must agree with the choice in each case. With $a=.90$ and $e=.25$, **five eighths** of the selected people appear to have moved toward the chosen end even when nobody revised. Chen and Risen identified this selection problem for the free-choice paradigm. Sharot, Velasquez and Dolan used a blind choice of purported vacation alternatives and reported a change in later ratings of personally selected items versus a computer-assignment control. Their positive result concerns this procedure and ratings; it supplies a reason to test genuine revision too. [Chen and Risen](https://doi.org/10.1037/a0020217) · [Sharot et al.](https://doi.org/10.1177/0956797610379235)

A complementary design independently assigns an experience of either sign. After withdrawal, retest a priced choice on a fresh physical instance with the presentation side counterbalanced. If the true red shares after the two assignments are $u,v$, a symmetric nondifferential measurement error $e<1/2$ yields an observed difference $(1-2e)(u-v)$. For $u=.70,v=.40,e=.10$ the observed difference is .24. The fraction who would become red under the positive assignment and blue under the negative is between $\max(0,u-v)$ and $\min(u,1-v)$, here .30–.60, by the sharp two-event intersection bounds. Different people receive different assignments. An individual's two counterfactuals cannot both be supplied merely by retesting them later if the first exposure can durably change the preference. The design identifies a population effect on paid choices at the specified delay; interpreting a latent preference update still requires comparable measurements and genuine availability of alternatives.

A displacer can force a movement of the hand without moving the end. A stable rating can also hide a change when it follows a different person's report or a different meaning of “red.” In the [finite register test](../../results/R9_pressure.md) the immediate signed-price change can be checked directly. In people or animals, transferring the preference to new actions and charging to express it after the pressure is gone gives the stronger evidence.

### Can most populations agree even under a pressure away from unanimity?

In a population of $N$ replace a uniformly selected incumbent at each step. A successor copies a uniformly selected parent, except that with probability $m$ it redraws its sign fairly. The chance of a red successor given $k$ red holders is $z_k=(1-m)k/N+m/2$. Thus the up and down transition probabilities are $p_k=(1-k/N)z_k$ and $q_k=(k/N)(1-z_k)$. Their difference is $m(1/2-k/N)$, pointing *inward* on both sides. Both unanimous states can be left by ordinary revision. Yet detailed balance gives the stationary ratio

```math
\frac{\pi_{k+1}}{\pi_k}
=\frac{N-k}{k+1}\frac{k+a}{N-k-1+a},
\qquad a=\frac{Nm}{2(1-m)}.
```

This is the symmetric beta-binomial law. When $a<1$ it is largest at the extremes even though neither extreme exerts a local restoring force. For 20 holders and $m=.02$, exact normalization puts **52.57%** of stationary populations at complete agreement and **70.77%** at 90% agreement or more. The shared direction is equally often either sign. A second chain proposes neighbor moves with probability one half and accepts a proposal to $j$ from $i$ with probability $\min(1,\pi_j/\pi_i)$. It has exactly the same stationary law, but now a downward move is more likely than an upward move at $k=5$. Displace to five red holders and let the ordinary dynamics run: the chance of reaching zero before ten is **.4519** under neutral copying and **.6259** under the restoring process. Arbitrarily many independent cross-sectional counts from equilibrium cannot distinguish these mechanisms. Linked transitions or a verified displacement can.

Adding the [posted common reward](../../results/R9_pressure.md) to parent selection extends the action-versus-end comparison to finite populations. At price .40 and taste stake .20, both signs take the same public action, so the *entire* count-transition matrix equals the neutral control. At price .10 relative copying changes. From two red holders initially, the expected share following the neutral block and the red-reward block is .433 at the smaller reward and .320 at the larger one. These are conditional model results. Moran's birth–death process and Kirman's model of herding at identical food sources are close predecessors. The matched-stationary alternative asks what evidence a judge needs before attributing a population's agreement to a stabilizing end. [Computation](agreement.py) · [Moran](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/random-processes-in-genetics/9EEED52D6AE22A026036F32D9B1CA07C) · [Kirman](https://doi.org/10.2307/2118498)
