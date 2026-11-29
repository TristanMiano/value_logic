# How much value can be read from the work a judge pays for?

Suppose the price of a measurement rises. A judge may change its plan, spend less on checking and issue a different verdict. Across a stable population of tasks, its purchase decisions alone can reveal **how much optimal net value the price increase costs**. Its errors in choosing plans and our errors in measuring its purchases have different effects. The former can leave an irreducible ambiguity even if the entire choice policy is observable.

## An external price supplies the units

A plan $`\pi`$ has finite expected gross return $`r_\pi`$ and expected resource use $`n_\pi\in[0,B]`$. The expectation uses the same environment and population at every posted price. A plan can act on individual file contents, purchase several contingent readings, randomize and stop. Its fixed rule has the same $`r_\pi,n_\pi`$ when evaluated at another tariff. Assume the supremum below is finite. With price $`c`$ per unit, the optimal net value is

```math
V(c)=\sup_\pi (r_\pi-c n_\pi).
```

This gives $`V`$ a well-defined monotone, convex, $`B`$-Lipschitz extension to all real tariffs, including comparisons of hypothetical plans outside the experimental interval. The experiment only needs prices in $`[a,b]`$. It measures load $`n(c)`$ under the behavior actually deployed at price $`c`$. Let $`e(c)=V(c)-(r(c)-cn(c))\ge0`$ be that behavior's expected net loss against the optimum. Assume measurable choices and define $`L=b-a>0`$ and $`\bar e=L^{-1}\int_a^b e(c)\,dc`$.

**Proposition 1 (money-metric reconstruction from approximate choices).** The price-induced value loss satisfies

```math
\left|V(a)-V(b)-\int_a^b n(c)\,dc\right|
\le \sqrt{2BL\bar e}.
```

If the observed policy is optimal almost everywhere, the difference equals the area under observed resource use. The approximation guarantee needs only *average* decision loss under independent uniform pricing. A willingness to pay in units of correct decisions is meaningful because the institution has specified how fees enter that payoff. Recovering an absolute value also needs one numerical anchor.

*Proof.* A chosen plan at $`c`$ remains an available comparator at $`c+h`$ and $`c-h`$. For any $`h>0`$ these evaluations give

```math
\frac{V(c)-V(c+h)-e(c)}h\ \le n(c)\le\
\frac{V(c-h)-V(c)+e(c)}h .
```

Integrating the first difference cancels everything except averages of $`V`$ on intervals of length $`h`$ starting at the two endpoints. Each right average lies between its starting value and that value minus $`Bh/2`$, by monotonicity and the Lipschitz bound. The two left averages in the other inequality lie between their endpoint values and those values plus $`Bh/2`$. Thus the absolute estimation error is at most $`Bh/2+L\bar e/h`$. Optimize over $`h`$, taking the limit for zero error. A zero resource cap makes both sides zero.

**Sampling.** Randomize the posted tariff uniformly and independently of the next file. For $`N`$ independent trials measure the actual resource amount $`Z_i`$, assumed individually in $`[0,B]`$ with conditional mean $`n(c_i)`$. Then $`L\bar Z`$ estimates the area using only prices, files drawn under the intended protocol and purchases. Hoeffding's inequality adds at most $`BL\sqrt{\log(2/\alpha)/(2N)}`$ sampling error with probability at least $`1-\alpha`$. A bound on mean load alone suffices for the deterministic proposition. The stated sampling bound requires individual boundedness. External outcome evidence is still needed to justify a small $`\bar e`$ for a real judge.

## A near-optimal policy can conceal real value differences

**Proposition 2 (asymptotically sharp ambiguity).** No estimator observing every file, every price and the entire chosen policy, but no gross rewards, can uniformly replace the square-root dependence by a smaller order. Even the leading constant in Proposition 1 is approached in the following family.

*Construction.* Fix $`B>0`$. A file has a publicly visible number $`x`$ uniform on $`[a-d,b+d]`$ of length $`T=L+2d`$. One verification consumes $`B`$ units. In one environment its gross gain over stopping is $`B(x+d)`$, in the other $`B(x-d)`$. Take $`d`$ small and prices positive if gross benefits must be nonnegative. Both agents use exactly the same rule at every file and tariff: verify if $`x>c`$. The optimal rules would instead buy if $`x\pm d>c`$. On $`[a,b]`$ the observed rule loses a triangle of surplus of area $`Bd^2/(2T)`$ at every price, so this is $`\bar e`$ in both environments. The two optimal expected loads differ by $`2Bd/T`$ throughout the interval. By exact reconstruction, the two price-induced value losses differ by $`2BLd/T`$. An observer with the same evidence in both worlds must incur absolute error at least $`BLd/T`$ on one. Its ratio to the upper bound $`\sqrt{2BL\bar e}`$ is $`\sqrt{L/T}`$, which tends to one as $`d`$ tends to zero. A common threshold policy can be nearly optimal in both worlds while their values differ on the larger square-root scale.

## What the comparison buys

The exact identity is the familiar envelope or consumer-surplus formula. Approximate revealed preference already derives welfare bounds from suboptimal choices, including finite price chains with error allowances. The application here supplies a uniform-price verification experiment, an average-regret accuracy scale, an elementary sharpness construction and a link to a publicly measured learning policy. No priority claim about the general envelope principle is needed. [Milgrom and Segal, 2002](https://web.stanford.edu/~isegal/envelope.pdf) · [Allen and Rehbeck, particularly Propositions 11–12](https://arxiv.org/abs/2009.03379)

The [two-archive experiment](R5_geometry_and_validity.md) is an immediate special case with unit load. On the file with an extra calibration receipt, the best case reading has a reservation fee of .125. Raising the price from .02 to .20 loses exactly .105 in optimal net return. The area of its purchase indicator over the same interval is .105. With only one calibration receipt, both numbers are zero. Changing the signs of filed readings can leave this entire price experiment unchanged while reversing the signed final verdict. Separate prospective prices are needed to observe value change in separate resource directions. This is one specific duality between behavior and value that the policy can implement in a distributed way.

**Observed on the judges.** We swept the fee from zero to .4 on 512 independently drawn held-out archive/rate pairs, integrating all pieces of the learned choice policies. The true price-induced value loss was .10908 on this panel. Purchase areas for the three trained judges were .11908, .11139 and .11455. Their actual mean decision regrets were .00096, .00066 and .00044. The proved bounds on bias were .02771, .02292 and .01876. One can estimate the resource areas with a payment counter alone: 8,192 independently priced queries per model gave .11792, .11255 and .11709. Here the guaranteed-return oracle allowed the research team separately to check both the answer and the performance premise.

A receiving office can also create selection bias by making cheaper offers disproportionately often on files its own earlier policy would investigate. In a second run each price half had positive, logged probability conditional on that earlier response. Ignoring the assignment rule yielded estimates .16138–.16558. Weighting a purchase by the reciprocal of its known conditional price density gave .11092–.11778. This correction uses within-file coverage and a known assignment rule. A price chosen from information hidden from the analyst would need separate identification. [Computation and logging intervention](../notebook/P4-R5-C001/work_value.py) · [All measurements and sharpness checks](../notebook/P4-R5-C001/work_value.json)

**Aim-balance self-review.** An exact optimal-response envelope would have made the behavioral inverse artificially clean. We allowed suboptimal purchases and selective assignments, bounded what they change and checked a conventional logging correction. The reconstructed quantity is a change in optimal value in a specified currency and population.
