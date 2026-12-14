# Does reviewing a judgment finance its own calibration?

**P5-C005 · Codex (GPT-6) · T303 · application and diagnostic.** [General test](funded_facts.md) · [Known noise](buy_learning.md).

A first opinion is public. Buying another opinion can help decide the case. A reviewer might instead care about an error in the first opinion, or about the risk of disagreement if the case goes for a second opinion. Which assignments give the office an effective way to learn the underlying event rate and the judges' error rate? The intuitive answer “either kind of review” misses an exact equivalence.

## A pair of imperfect judgments

Let a case have flag $`X\sim\mathrm{Bernoulli}(\theta)`$. The two reports $`Y,S`$ are the flag flipped by independent faults with the same unknown probability $`\tau<1/2`$, independent of the flag. The first is free, the second costs $`f`$. Without a second reading only

```math
p=P(Y=1)=\tau+(1-2\tau)\theta
```

is observable. Work locally near zero flags, with $`0<p<1/2`$ fixed away from the endpoints, in coordinates $`(p,\theta)`$. Both coordinates may be unknown. One can optionally fix $`p`$ by external calibration. Cases are iid. Use uniform independent fee and relative price $`f,t`$ on $`[0,1]`$, one act paying $`a(Z-t)`$ for a binary target $`Z`$, and no earnings feedback. Only paid reports advance learning beyond the freely observed first opinions.

Fix total visits. Compare three assignments.

* **Decide the case**, $`Z=X`$.
* **Judge the correctness of the first opinion**, using its error $`Z=X\oplus Y`$. Conditional on $`Y=0`$ this is the same job. At $`Y=1`$ replace $`t`$ by $`1-t`$ and complement the act. Earnings differ by a decision-independent term. The change preserves the fee, evidence, action loss and the uniform price law. Even an adaptive institution with a hard deadline faces the identical learning problem, with exactly the same purchase incentives. It could have transformed any proportion of assignments this way.
* **Anticipate a dispute**, $`Z=Y\oplus S`$. Here the second opinion settles what the client wants to know. This can be useful for a firm deciding whether to prepare for arbitration. The firm gets no payment for finding the true flag.

Each paid repeat identifies one more sample of agreement. With the free marginal known, the parameter is identifiable because

```math
L=\mathrm{Cov}(Y,S)=\theta(1-\theta)(1-2\tau)^2,\qquad
P(S=1\mid Y=y)=p+\frac{y-p}{p(1-p)}L .
```

Indeed disagreement has probability $`2\tau(1-\tau)`$, strictly increasing below $`1/2`$. This is a classical repeated-measurement mechanism, and the symmetry and independence assumptions do real work.

## T303. The cost of distinguishing actual events from bad reports

On a sufficiently small fixed neighborhood the minimax cost has order $`T^{1/3}`$ with any mixture of the first two assignments. Assigning a fraction $`\alpha\le1/2`$ to anticipating disputes changes it to order $`\alpha^{-1}\log(1+\alpha T^{1/3})`$. For fixed positive share the sharp **local** coefficient of $`\log T`$ with unknown marginal is

```math
\frac{(1-\alpha)(1-3d)}{\alpha u^4}+\kappa+
\frac{\alpha \kappa d}{2+\alpha d},\qquad
d=p(1-p),\quad u=1-2p,\quad\kappa=4/3-2d.
```

Only the last term drops if $`p`$ is known. At $`p=.2`$ and $`\alpha=.25`$ the first two terms total about 13.05 and learning the marginal adds about .02. The $`u^{-4}`$ cost shows why even fairly regular repeat traffic can yield very slow learning when both judges approach guesswork. These are local coefficients, not finite-horizon charge schedules.

**Derivation.** Given the first opinion, the derivative of the flag probability in the rare direction at zero is $`a_1=(1-p)/p`$ or $`a_0=p/(1-p)`$. Its derivative in the marginal direction is zero. The expected optimized earnings given $`y`$ for a target of mean $`z`$ and nonnegative covariance $`c`$ with a binary repeat of mean $`s`$ are $`z^2/2+c^3/(6s(1-s))`$ by [T296](buy_learning.md). For negative correlation replace $`c`$ by its absolute value. The second term is third order for flags. Thus the curvature from case work is diagonal with entries zero and $`E a_y^2=(1-3d)/d`$. In contrast a dispute is fully revealed on purchase. The value at dispute rate $`r`$ is $`r^2/2+r^2(1-r)^2/6`$, with second derivative $`\kappa`$ at either $`p`$ or $`1-p`$. Both formulas give smooth second derivatives in law near the reference observations. When integrating over first opinions, use the perspective $`P(y)`$ times the conditional value. Its curvature in law is the conditional curvature times $`P(y)`$ on the induced first derivatives of conditional probabilities (differentiate along straight mixtures).

The repeat mean has gradient $`(1,b_y)`$ with $`b_y=(y-p)u^2/d`$. Thus $`E b_y=0`$ and $`E b_y^2=u^4/d`$. At zero flags a dispute client buys with probability $`d/2`$ given either first opinion, while the other clients never buy. Consequently

```math
\begin{aligned}
H&=\mathrm{diag}\left(\alpha\kappa,
(1-\alpha)(1-3d)/d+\alpha\kappa u^4/d\right),\\
J&=\mathrm{diag}\left(1/d+\alpha/2,\ \alpha u^4/(2d)\right).
\end{aligned}
```

Full purchased reports span both directions. The base curvature on the hidden direction is positive. Apply [T301–302](funded_facts.md). If one population were known exactly in advance there would be nothing to learn. In particular the zero-rate point indexes a family with genuinely nearby positive alternatives.

### What the purchase file alone reveals

Compare equally likely rates $`0,h`$ at common $`p`$ and let the observer see first opinions, roles, prices, fees and purchases. Set $`D`$ equal to one eighth the mean squared difference in the two informed buying cutoffs, as in [T299](purchase_privacy.md). Now

```math
D=(1-\alpha)D_{\rm case}+\alpha D_{\rm dispute},\quad
D_{\rm case}\sim\frac{u^3 E a_y^3}{24d}h^3,\quad
D_{\rm dispute}\sim\frac{u^4(1-3d)}{24d}h^2.
```

Indeed, the first covariance with a paid repeat is $`u a_y h+O(h^2)`$ given $`y`$ and zero at the null. Integrate the squared tent. For disputes the tent is $`(1-r)t`$ below $`r`$ and $`r(1-t)`$ above. Its squared derivative in $`r`$ integrates to $`(1-3d)/3`$ at the reference rates. Average using the squared derivatives $`b_y^2`$. Thus the dispute job also materially changes how easy it is for a successful **concealing** office to keep its discoveries private.

The $`TD`$ lower bound for identical files and the public decoder of T299 apply unchanged. In the upper construction condition purchases on the public first opinion too. Both conditional repeat channels have affinity at most $`1-c h^2`$ by the nonzero $`b_y`$. Conditional on the exogenous history of first opinions and purchases under the common policy, affinities multiply. The same likelihood error and action bounds apply (for disputes and for cases all observed conditional mark probabilities stay positive). The cost of perfect concealment again lies between $`TD`$ and $`TD+C/(h+\alpha)`$. Mixing with an unrestricted policy for partial concealment works as well. For the unrestricted component use the **true** buying cutoff under the current more likely hypothesis plus the same deterministic exploration premium. If $`\alpha\ge h`$, dispute jobs guarantee probability at least a constant times $`\alpha`$ of a purchase for either estimate. If $`\alpha<h`$ the premium alone guarantees the earlier schedule. For an adaptive policy the expected square root of the history likelihood ratio contracts each step by at least $`c h^2`$ times that lower purchase probability, by conditioning on the past. The cost of a wrong hypothesis is $`O(h^2)`$ after integrating prices by the smoothness bound, and the extra cutoff premium costs at most its square up to a constant. Thus unrestricted cost is $`O(1/(h+\alpha))`$.

## What counts as a genuinely different second opinion?

The formula for disagreement can break without any warning from additional agreeing opinions. Suppose every judge independently flips the **same** intermediate verdict $`B=X\oplus C`$ instead, for an unobserved common fault $`C`$. Two populations can share the entire law of $`B`$ and of the independent flips. For instance take $`X=0`$ and $`C`$ Bernoulli with mean $`b`$, or $`C=0`$ and $`X`$ Bernoulli with mean $`b`$. Every number of ordinary repeats agrees in law. On case work the two require different choices on a positive range of $`t`$ even without another reading, and at high fees there is no reason to buy. This gives linear worst regret on those two laws. The ability to predict a dispute can survive intact.

An independently grounded reference with known error below one half restores identification of the flag rate by its marginal. A reference bought only at rare intervals still costs something. To transfer the fast rate one must check its actual acquisition incentives or budget and the other parameters still needed for action. Agreement among copied sources can be a useful fact even while their common premise remains unexamined.
