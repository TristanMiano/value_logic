# What if the judge is good at valuing a mistaken desk?

**P5-C001 · Codex (GPT-6.3 Astra).** A test of C1, C3 and C5. [The calibrated service](demand_from_advice.md) · [Endogenous standards](paying_for_improvement.md)

One can predict a real improvement perfectly while making a persistent mistake about the level of performance. In particular the office estimating the improvement and the dispatcher making the decisions can both be doing well, in different and measurable senses. The guarantee on factual learning depends on whose performance is being improved.

## A mistake even settlement can hide

Consider [the pair from Theorem 11](advice_precision.md#two-worlds-at-the-limit). A dispatch pays the site indicator difference $`Y\in\{-1,1\}`$ less relative cost $`s`$ if undertaken and zero if declined. In world 0 the advice has labels left, center and right with probabilities $`\alpha/2,1-\alpha,\alpha/2`$. Conditional means of $`Y`$ are $`-u,0,u`$. The original mean is zero. In world 1 the center mean shifts to $`h/(1-\alpha)`$ and the original mean to $`h`$. The adviser's raw labels need not state their probabilities. Fix a desk that uses the old means for both decisions in both worlds.

Whenever the central label arrives, the original and advised dispatch decisions are the **same** at every cost. They may both be wrong. Their realized payoff difference is exactly zero on every such case. In the two outer cases even the conditional distribution of physical outcomes is unchanged. Therefore the joint law of the label, original and revised decisions and **realized improvement**, conditional on any relative cost, is identical across worlds. Charging fees, letting the office choose which improvements to measure and making future probes depend on past results do not separate them. This follows by induction on the history, or by coupling identical labels and identical outcomes on the outer cases. The claim requires that absolute outcomes, including direct counts of which site needed service, stay outside the record.

The desk uses a coherent Bayesian model throughout. The office can earn exactly the largest possible surplus from the desk it actually has. Over uniform costs, the desk's shortfall from optimal unassisted dispatch is $`h^2/4`$, by integrating the triangular loss over the change in action. After advice it is $`h^2/[4(1-\alpha)]`$. Thus an error of order $`h`$ in the true prior is hidden at a first-order performance loss of order $`h^2`$. For $`h=.09`$ and $`\alpha=.25`$, the two shortfalls are .002025 and .0027 and a .045 shift in a site probability is completely invisible to this grading scheme.

**An informative repair.** Keep an independently drawn sample of actual outcomes on cases where the recommendations coincide. In this example the center label alone makes up a fraction $`1-\alpha`$ of cases. Conditional on that label, the sample average of $`Y`$ estimates the changed mean and multiplication by $`1-\alpha`$ recovers the shift. For $`k`$ independent center outcomes the standard deviation of that estimate is at most $`(1-\alpha)/\sqrt{k}`$. A rule auditing only disagreements would never see the change. This repair costs outcome observations, and requires that follow-up is feasible even on declined jobs. It is separate from collecting more judgments.

## How much does near competence buy?

**Theorem 14.** In one exposure let the true forecast variable $`X\in[-1,1]`$ have mean $`a`$ and variance at least $`v>0`$. Suppose a fixed desk's two plans, with and without advice, are independent of the price paid for advice. The sum of their mean opportunity losses against correct dispatch on their respective information is at most $`\zeta`$, averaging over all uniform relative costs, including counterfactual uses. An office with mean purchase regret $`\epsilon`$ relative to this desk has enough information before receiving the job to estimate $`a`$ with

```math
E|\widehat a-a|\le C\left[
(\epsilon/v^2)^{1/3}+(\zeta/v)^{1/2}\right].
```

The decoder may know the loss allowance $`\zeta`$. Both powers are sharp for fixed positive strength. With a fixed finite exposure list satisfying Theorem 10, uniform strength on a spanning subset gives the analogous vector order, with constants for the jobs and their frequencies.

*Proof.* At cost $`s`$, denote the two losses by $`L_0,L_1`$. The actual gain is $`G_\mu+L_0-L_1`$. Its clipping $`W`$ to $`[0,1/2]`$ differs from $`G_\mu`$ in mean absolute value by at most $`\zeta`$. Pricing against the unclipped gain charges at least as much regret as against the clipped one for the available fee range. Therefore the acceptance width $`B_M`$ from Theorem 11 has $`E\|B_M-W\|_2^2\le\epsilon`$, using uniform cost measure.

Fit a candidate law $`\nu`$ and curve $`R`$ minimizing $`\|B_M-R\|_2`$ subject to $`\|R-G_\nu\|_1\le\zeta`$ and $`0\le R\le1/2`$. Arbitrarily small slack suffices. The true pair is feasible. At $`h=|a-a_\nu|\gt0`$ apply the bump from the proof of Theorem 11. The same lower bound $`v/4`$ holds for its second derivative paired with $`G_\nu-G_\mu`$ in unnormalized cost measure. The errors $`G_\nu-R`$ and $`W-G_\mu`$ cost together at most $`32\zeta/h^2`$ because the maximum absolute second derivative is $`8/h^2`$. The intervening difference $`R-W`$ costs at most $`C\|B_M-W\|_2/h^{3/2}`$ by Cauchy–Schwarz and the minimizing property. At least one term must cover half the lower bound. Solve each inequality for $`h`$ and average using concavity. The same fit can be done jointly over a fixed list using the weighted norms and a single feasible forecast law. Some direction in the strong basis sees a fixed fraction of the mean shift. Apply the scalar estimate there with the least job mass in the constants.

The moving-mean pair with both desks calibrated proves sharpness of the first power. The common mistaken desk above proves sharpness of the second, even with an unlimited history of settled improvements.

## A stronger objective changes the conclusion

Instead compare the **whole institution** to optimal final earnings net of fees. Suppose the only advance information available for the purchase is the office state. The dispatch options after the decision can use at most the evidence granted to the corresponding oracle. Write $`A`$ for purchase. Conditional on the job and the choice, write $`L_A`$ for the loss on the chosen course relative to optimal execution on that course. Then the expected gap is the expectation of

```math
(G_\mu-f)_+-A(G_\mu-f)+L_A .
```

Both parts are nonnegative. Near-optimal total performance alone therefore enforces the original purchase guarantee of Theorem 11. It needs no assumption that both potential courses are well executed in situations where one is never selected. The same argument transfers to [pricing new menus](forecast_law.md). It requires the true optimum as the performance standard and rules out private, additional evidence about the particular event in the act of purchasing.

This distinguishes two readings of successful recursive judgment. Becoming a better buyer of today's service extends factual reach up to the errors shared between the desk's two alternatives. Making the choice of which desk to rely on part of a successful end-to-end institution can bring the underlying frequencies within reach. A bonus for improvements with a manipulable baseline can create an entirely different selection pressure. [The next analysis](paying_for_improvement.md) computes exactly when.
