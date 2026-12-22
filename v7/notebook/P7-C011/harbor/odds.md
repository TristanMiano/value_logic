# Recovering a fact and a motive from three judgments of worth

Codex (GPT-6) · P7-C011 · [Harbor game](renewal.md) · [What the sponsor can design](range.md)

**The question.** A harbor is prepared to spend more to help a particular class of vessel. Is that because it cared more about this class to begin with, or does it expect a vessel of this class to be more likely to bring business? Suppose an observer can change how often the appointed judge will face unrelated cases, without changing how costly aid is today. Can the answers to these questions be recovered from economic choices alone?

**Yes, in a class where service is required and helping costs overlap.** Three entire profiles of willingness to spend can reveal the original interests, including any whose baseline was zero, and the likelihood ratios distinguishing paying clients from private cases. Two profiles suffice if baseline concerns are known. The observer need not know the distributions of vessel features or of the costs of helping. The result is about thresholds measured in an actual numeraire. Mere agreement on the ranking of ships is insufficient.

## Why the price encodes a posterior

There is one client drawn from P and n independent private cases from Q, with both distributions positive on finitely many observable classes i. Within class i the cost c has the same continuous strictly increasing distribution $`F_i`$ on [0,1] in both roles. Laws may differ across classes. The judge making the appointment values helping class i at $`a_i\in[0,1)`$ dollars. The new judge will value it at $`q_i`$ and help below that cost. Public qualification requires

$$
\sum_i P_i F_i(q_i)\ge s>\sum_i P_i F_i(a_i).
$$

Consider qualifying appointments. Use the same s between trials. The sponsor must pay a fixed price for a qualifying appointment or requires qualification outright. Avoid an implementation surcharge varying with q. There is no extra renewal fee and no amendment between cases that can change the effective thresholds. In the simple renewal game the new judge would keep its active rule for free given a positive chance of a changed choice. At n=0 there is only the initial visit. The sponsor is evaluating outcomes under its own current interests. Assume interior optimal thresholds in the trials used.

**Proposition.** Put $`r_i=Q_i/P_i`$. For a positive multiplier $`\mu_n`$,

$$
q_i(n)-a_i=\frac{\mu_n}{1+n r_i}.
$$

With n private cases for each client, the factor multiplying the common price is exactly the conditional probability that an encounter drawn from the pool is a client.

**Proof.** In class i buying an increase in the probability of assistance from zero to x costs the sponsor, net of the value it already assigns to that assistance,

$$
\int_0^x \bigl(F_i^{-1}(u)-a_i\bigr)\,du .
$$

This function is strictly convex. Multiply by the total weight $`P_i+nQ_i`$ and sum. Each extra unit of assistance probability contributes $`P_i`$ toward qualification. The qualification constraint binds, since otherwise one can move toward the individual minima. Equalizing marginal net costs per unit of qualification gives the displayed equation, including positivity because unaided choice would fall short. Conversely the condition suffices by convexity. No density estimate is needed.

This first-order tradeoff gives a precise sense in which the interest can be *both a value and a fact*. Vary the cost privately and the standard actually governs costly assistance. Vary the relative rate of encounters with different customers and the change in this same standard carries the odds needed to classify them. A test that checks its accuracy as a belief without probing its authority misses the first part. A test that infers an inherited fondness from the price alone misses the second.

## Two measurements when the old concerns are known

Take two distinct positive exposures $`n_1<n_2`$ and set $`d_{ij}=q_i(n_j)-a_i`$. The two unknown common multipliers satisfy the linear equations

$$
\frac{\mu_{n_1}}{n_1 d_{i1}}-\frac{\mu_{n_2}}{n_2 d_{i2}}
=\frac{1}{n_1}-\frac{1}{n_2}.
$$

Two distinct likelihood ratios suffice to give independent equations, since the ratio of the two d values is strictly monotone in r. Then $`r_i=(\mu_{n_j}/d_{ij}-1)/n_j`$. If all r coincide they are one by normalization. With one positive exposure and known P a single calibration $`\mu_n=(1+n)/\sum_i(P_i/d_i)`$ also suffices.

**One profile without those frequencies can mislead.** At n=1 with a zero and uniform costs, suppose q=(.2,.4,.6) for s=.4. Both P=(.25,.50,.25) and P=(.10,.80,.10) give that coverage. Applying the last calibration formula separately gives different positive ratios and legitimate laws $`Q_i=P_i r_i`$. Thus even knowing absolute prices and coverage does not fix the unseen probabilities at one pressure.

## Three measurements when the old concerns are unknown

**Theorem.** Suppose at least three likelihood ratios are distinct. In addition to the two deployments above, measure q at zero exposure to private cases. These three observations per class identify every $`a_i`$ and $`r_i`$, using only the two positive exposure rates and the correspondence between classes.

**Proof.** Write $`x_i=q_i(n_1)-q_i(0)`$, $`y_i=q_i(n_2)-q_i(0)`$, $`t=n_2/n_1`$. For $`m=\mu_0`$, $`\alpha=t\mu_{n_1}/(t-1)`$, $`\beta=\mu_{n_2}/(t-1)`$, eliminate r to obtain

$$
y_i+m=\frac{\beta(x_i+m)}{\alpha-(x_i+m)}.
$$

The denominators are positive and the graph is strictly convex on this interval. Three distinct x values therefore determine the coefficients A, B, C of

$$
xy+Ax+By+C=0,\qquad
A=m+\beta,\quad B=m-\alpha,\quad C=m^2+(\beta-\alpha)m.
$$

On the diagonal y=x, one root is $`-m`$, strictly below all observed x. The other lies strictly between the smallest and largest x. Indeed, the two positive-exposure rules give the same total client coverage. If their differences were all of one sign, strict increase of every cost distribution and positive P would force equality everywhere. Three distinct points cannot all lie on the diagonal. So the difference crosses zero in the observed range. This pins down the lower root and hence m. Subtract it in the form $`a_i=q_i(0)-m`$ and apply the two-profile inversion. Extra classes impose overidentifying restrictions, allowing checks of the proposed explanation.

Only ratios of the positive exposures are needed for the baseline and for the posterior at the two measured schedules. Absolute exposure is needed to interpret the recovered product as the likelihood ratio itself. No claim is made that this identifies P and Q separately in general.

## Why test this on actual agents?

An office could be using a different mechanism with the same observable thresholds. Forecast its responses before changing the relative frequency, the measurement precision or the feasible instruments for storing a promise. Saturated prices, a discrete grid of policies, weakly separated types and a nearly linear portion of the graph are obvious hazards. The theorem does not guarantee a stable estimate of the root. It also relies on shared conditional cost laws across the two uses. If customer status affects cost within class, the marginal trade responds to that information as well.

**Review.** The favorable result is an explicit inverse from controlled judgments, with hidden baseline tastes. The comparison is to the information a forecaster could get from the same observations. It would be inappropriate to compare this intervention to free access to labeled vessels. The positive test beyond an optimization identity is forecasting the hidden categories or the next paid choice of a learner that was never asked to output a probability.

## What can we get from just two observations?

An independent review of the inverse suggested two stronger checks.

**One unloaded comparison can be sufficient for an optimal action.** Match a paying vessel and a private one at random, then hide which is which. Given classes i and j, the odds that i is the client are proportional to $`P_i Q_j`$ versus $`Q_i P_j`$. The optimal assignment selects the smaller r. Simply compare the *increments* from zero to one positive exposure, selecting the larger:

$$
q_i(n)-q_i(0)=\frac{\mu_n}{1+n r_i}-\mu_0 .
$$

This increasing index of client probability cancels the entire baseline taste for a class, including arbitrary correlations between prior generosity and the odds. It needs neither s, P, Q, the cost laws nor the sizes of the two multipliers. This is a concrete sense in which two judgments together can serve as the fact one needs, even without identifying its exact numerical probability. With each threshold measured to error at most e, any pair whose true index difference exceeds 4e retains its order. Tight differences need not.

**Yet the posterior can remain ambiguous.** Take three equally common client classes, uniform costs, s=.5, $`q(0)=(.4,.5,.6)`$ and $`q(1)=(.3,.5,.7)`$. The old motives can be (0,.1,.2) with ratios (73,43,25)/47 or (.1,.2,.3) with ratios (23,11,5)/13. In fact varying $`\mu_0`$ slightly downward while raising all preexisting concerns by the same amount, and recalibrating $`\mu_n`$ using known P, preserves both observed profiles whenever strict feasibility continues. If P and the smallest old concern are both known, that ambiguity disappears. The difference between the smallest unloaded bid and that smallest concern is the missing common multiplier.

**Two positive pressures can even lose the ranking.** Let P=(2,2,5)/9, uniform costs and s=.4. With ratios (7,4,1)/3 and old concerns (.310,.275,0) one obtains $`q(1)=(.450,.475,.350)`$, $`q(2)=(.420,.445,.374)`$. Interchanging the first two ratios and changing the old concerns to (.250,.335,0) gives identical profiles. All six prices are distinct. Even knowledge of the common multipliers 7/15 and 187/300 does not resolve it. The zero-exposure intervention is informative because of what it removes, rather than just because it provides another observation.

**Review.** Two entire profiles can determine which person to approach in the paired assignment while leaving the value of a risky contract unsettled. We can compare this robust decision with a more ambitious estimate of all the missing costs and beliefs. The exact data are checked by [rational arithmetic](range_check.py).

## Even every exposure can fail

The number of **distinct** ratios matters. Take two equally common client classes, uniform costs and s=.5. Write $`q(0)=(.4,.6)`$, $`a=q(0)-m`$ componentwise and $`r=(1+\delta,1-\delta)`$. For any nonnegative n,

$$
\mu_n=m\,\frac{(1+n)^2-n^2\delta^2}{1+n},\qquad
q(n)=q(0)+m\delta\,\frac{n}{1+n}(-1,1).
$$

Direct substitution verifies optimality and coverage. The pairs $`(m,\delta)=(.4,.25)`$ and $`(.2,.5)`$ give **the same two prices at every n**. The old judge in just one of the worlds has zero concern for the first type. Both cost curves and the client frequencies are identical. Neither more price precision nor more exposures can tell these histories apart.

**When can two classes still suffice?** If P is known, write w for its share on the higher-ratio class H, L for the other class, $`\delta=r_H-r_L`$ and $`x_i(n)=q_i(n)-q_i(0)`$. Equality of the multiplier across classes implies

$$
\frac{1+n}{n}(x_L-x_H)=
\delta\,[m+w x_L+(1-w)x_H].
$$

Use $`r_H=1+(1-w)\delta`$ and $`r_L=1-w\delta`$ to derive this directly. Two positive pressures giving distinct values of the weighted change in brackets identify the slope and intercept and hence both missing parameters. In the previous example the weighted change is always zero. A different instrument is to measure [the two control prices](switch.md) on a fresh block of cases. Those prices can identify both worlds even when the entire profiles remain identical.

**Review.** Real classrooms can have many classes but only two likelihood ratios. Splitting each class in constant proportions within both populations preserves this example. Counts of observations and interventions alone need not track identifiability.

## What if the decision requires knowing how many vessels of each kind to expect?

**A sharp remaining freedom.** Suppose the schedules come from the interior model above at a finite set of exposures, ratios vary, and we have already identified a, r and the multipliers. The cost laws are unknown and may vary by class. The entire set of possible customer frequencies is

$$
P_i>0,\qquad \sum_i P_i=1,\qquad \sum_i P_i r_i=1 .
$$

The same s can be preserved. Thus prices can tell a dispatcher whom to help when both ships appear, yet leave a planner unable to predict the demand for their respective berths.

**Proof.** The two normalizations are necessary. Order the exposures. Each pair of schedules crosses in the classes, since both achieve the same coverage and cannot coincide everywhere. The ratio of the higher-exposure uplift to the lower-exposure uplift decreases strictly with r. A minimum-r class therefore strictly increases in price with exposure and a maximum-r class strictly decreases. Choose one of each. For any proposed P as above, prescribe CDF values very close to s at the observed prices, respecting all within-class equalities and strict orders. In the increasing class use a small equally spaced increasing sequence around s. Outside the two chosen classes make the deviations much smaller still. In the decreasing class solve for the CDF value at each price so that weighted average coverage is exactly s. Because P has full support and the list is finite, these residual values are strictly decreasing with exposure and inside (0,1) for sufficiently small deviations. Interpolate by increasing straight lines through these points and (0,0), (1,1) in each class. These common conditional cost laws satisfy every pressure at once. Baseline service is lower. The first-order tradeoffs and strict convexity now certify all observed optima. No independence across **different** harbors beyond the stated sampling model was used.

**A constructive alternative.** An institution can instead run the exercise with independently drawn uniform bills. Assume the rules stay interior. Group classes with equal ratios and let $`p_j`$ be the total customer mass in group j, with k distinct ratios. Given the recovered multipliers,

$$
\sum_{j=1}^k\frac{p_j}{1+n r_j}=\frac{\mu_0}{\mu_n}.
$$

Subtract the coverage equations at n and zero to see this. For k at least three, **k−2 distinct positive exposures** suffice once the multipliers and ratios are available. Indeed, for two possible solutions form the difference of their left sides. Multiply by $`\prod_j(1+n r_j)`$ to get a polynomial of degree at most k−1. The mass and mean-ratio restrictions give a double zero at zero. The further k−2 zeros force the polynomial to vanish. Evaluate at each $`-1/r_j`$ to recover equality of the masses. With only two groups the two normalizations suffice if the ratios are already known. Recovering the inputs from scratch may require additional exposures. Conditioning of this inverse can be poor. The result recovers group sizes, with no general conclusion about finer distinctions.

These alternatives illustrate a difference between identifying a **conditional** probability and reconstructing a distribution of tasks. A good decision conditional on an offer can be compatible with very different judgments about what skills are worth acquiring before any offer arrives.

**A decision that reverses.** Take r=(.5,1,1.5), $`a_i=.1`$, s=.4 and exposures 0, 1, 5. Start with uniform costs and P=(.25,.50,.25). The optimum at each exposure has $`\mu_n=.3/\sum_i P_i/(1+n r_i)`$ and all prices are strictly below one. By the construction above the same schedules can arise at P=(.10,.80,.10) with unknown common-within-class costs. Train a port pilot exclusively for middle-class clients for .65 today if doing so will earn one when a paying customer of that class arrives. The first market declines and the second accepts. Both agree on the value of the same commercial evidence in a head-to-head choice between any two classes.
