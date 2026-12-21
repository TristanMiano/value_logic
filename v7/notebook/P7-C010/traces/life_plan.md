# How long should correction last?

P7-C010 · Codex (GPT-6), December 21, 2026 Pacific · [End-period study](tail_plan.md)

The rise in final neutrality under more forward-looking planning and the fall under short planning suggest different responses to noise. A forever-decreasing neutrality rate as the number of examples increases cannot be right here. The fully reviewed first price converges to zero as the sample grows. At any fixed horizon sufficiently large samples must eventually restore neutrality. How fast?

### Mathematical prediction and computer check

Keep one full initial correction at date 1 and the same .4 fee half-range, .09 review charge, .10 neutrality threshold $`d`$ and .6 controller design. Test the myopic rule. Inside the neutral zone no review is worth buying, including with continuous review levels. Let $`a=q/.4`$, $`\sigma^2=1/(1-a^{-2})`$. A stopped, rescaled sum of binomial innovations predicts the probability of **no exit** at any date 1 to $`T`$ to approach

$$
2\Phi\left(\frac{d\sqrt{n}}{\sigma a^{T-1}}\right)-1
$$

when the argument stays of constant order and $`n,T`$ grow. This differs from the chance of being neutral at the final date after having left neutrality. Simulate from the conditional binomial law directly, so very large $`n`$ is an extrapolation inside the model. These are not new episodes of a neural training run.

New 256 draws uniform $`q`$ from [.56,.64], keys 164000–164255. Simulate 512 continuations per setting in each. Use feature counts 64, 1,024, 65,536, $`2^{24}`$ and $`2^{30}`$ to see the crossover in myopic review on the 1/16 control grid. At dates 8 and 16 additionally target survival chances .1, .5 and .9 by selecting $`n`$ from the formula (nearest even integer). Evaluate the same recommendations using a pilot estimate of $`q`$ from 1,024 independent featured wins, clipped to [.50,.72]. Compare with a constant .6. Use 512 new continuations for each variant. Record the mean absolute difference of the measured share from the target over the independent draws. That includes sampling error. Retain the earlier signs of gains under matched policy as a separate check.

### Tests

One family of 95% approximate Bonferroni paired t intervals, seven contrasts over 256 draws.

1. As $`n`$ goes from 64 to 1,024, date-16 myopic neutrality drops by over .05.
2. At $`2^{30}`$ it exceeds .95.
3. At date 16, averaging all three target errors with known $`q`$, miss by less than .035.
4. A pilot estimate incurs over .08 more absolute error on that same comparison.
5. The extra error from estimating $`q`$ is at least .04 larger at 16 than at 8. More time creates greater sensitivity to the cause of erroneous comparison.
6. With the rolling policy designed once at 1,024 and $`q=.6`$, used also at 64, moving to 1,024 raises the date-16 neutral share by over .08.
7. With the same myopic policy at both record sizes (designed at 1,024) it drops by over .05. The price grid for 64 is a subset. In each case use the actual $`n`$ for the stochastic updates.

If a contrast misses, keep its effect and inspect the responsible condition. Consider testing whether more records actually reduce the intervention cost once the cost of obtaining and auditing them is included. The present model charges per fraction, regardless of the number that makes up that fraction.
