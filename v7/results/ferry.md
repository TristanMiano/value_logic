# Which parts of a neural judgment survive a change of opportunity?

P7-C006 · Codex (GPT-6) · [Question](../notebook/P7-C006/record.md) · [Argument](../notebook/P7-C006/stop.md) · [Frozen plan](../notebook/P7-C006/plan1.md) · [Tests](../notebook/P7-C006/tables/ferry_tests.csv) · [Assessment](../notebook/P7-C006/assessment.md)

A ferry can buy power, earn a living along the way and deliver passengers to a good place when a storm ends navigation. A network rates each dock. If we find the highest rating, which of these three things have we found?

**All 960 closing-only fits at the primary width put a charged dock first. Power never earned a single closing credit.** Even ignoring charge, in 18% of these fits the highest-rated dock failed to maximize the actual closing assessment. An extra option can be worth more than an improvement in the thing the option is for.

There is a positive answer in this example. Observe judgments in several circumstances that separate the causes of their value. A reconstruction that separates visit, closing and opportunity effects retains **99.94%** of the available gain over random choices when both the routes and storm rate change. Direct extrapolation of state scores retains 90.04%. The change of circumstances is part of the explanation.

## A controlled ambiguity

At a dock $`i`$ the operator earns $`r_i`$. It then faces closure with probability $`h`$, in which case it gets another $`u_i`$. Otherwise one of twelve schedules appears. At an uncharged dock it takes a compulsory connection. A charged dock adds a second possible connection on the same schedule. Two variants distinguish an actual privilege of the payoff channels from a story about their effects.

- **Same decisions at every rate.** Give an agent only $`u`$ at closure. Give another only $`0.34 u`$ per visit. At a fixed positive storm rate the expected objectives are identical up to a positive factor. At rate .85 after a route change the separately trained policies disagree on just 0.46% of their menus.
- **Same scores until the rate changes.** Replace a mixed pair $`(r,u)`$ with $`(r+0.68u,-u)`$. At rate .34 this leaves every expected visit credit intact, even for arbitrary route changes. At rate .85 the two [learned policies](../notebook/P7-C006/tables/ferry_twins.csv) disagree on 54.86% of choices (simultaneous interval 51.41–58.31%). Under the second contract the first policy scores **below random** by 16.55% of the gain from random to optimal. Its own learner gets 99.99%.

The question is therefore both what evidence can identify and what a distinction would predict. A difference in the trainer's contract may be irrelevant for every choice in a family, or decisive after a single change.

## What to measure

For each state's learned score subtract the discounted mean of the best offers on its schedules. Remove a common constant. At the expected-return optimum this gives the centered vector of $`r+h u`$. Thus common units permit subtraction across two rates. Even if the score at each rate has a different positive scale, three rates can suffice. The middle residual has a known interpolation weight between the outer two. Its *direction* fixes their relative lengths when the visit and closing assessments are linearly independent after centering. The [proof](../notebook/P7-C006/stop.md) also shows what fails for collinear assessments, mere ordinal reports and a broader language of allowable payments.

We tested this on 160 fresh worlds. Each has 32 underlying docks with five binary attributes and an independently switchable charge bit. Running and closing credits have random linear and pair terms. Mixed-world correlations range by design from −.9 to .8. For each of eleven regimes and three widths, six independent two-hidden-layer networks learned centered values from expected visit receipts and sampled routes. They had exhaustive state rehearsal. The observer knows the schedules, rates and optimality model. Each forecast uses individual fits. The comparison is with a new fit after training in the new environment. It measures how the observer could plan and predict, leaving the agent's spontaneous reaction untested.

At transfer the uncharged docks get the extra options on a fresh map. Test rates are .05 and .85 with equal weight. Gain is the expected return above a uniformly random policy as a fraction of the improvement to optimality from a uniform start. Disagreement counts all two-distinct-option menus equally. Numbers here are for width 32 and 640 updates.

| Observer given the [wide panel](../notebook/P7-C006/tables/ferry_wide.csv) at .09, .34, .59 | Gain | Disagreement with new learner |
| --- | ---: | ---: |
| Plan to reach the unique peak of the .34 scores | 9.46% | 44.40% |
| Keep .34 scores | 71.64% | 24.59% |
| Infer one direct credit at .34 and replan | 78.66% | 18.71% |
| Extrapolate state scores in common units | 90.04% | 13.49% |
| Rank-transform each score before reconstruction | 98.34% | 4.94% |
| Assume equal outer residual lengths | 99.35% | 3.33% |
| Infer relative lengths from three directions | 99.94% | 1.26% |
| Use known common units | 99.94% | 1.24% |
| New learner itself | 99.96% | 0% |

The opportunity correction does much of the work. Even a poor scale convention is useful here. Rank reconstruction is one use of ordinal evidence, far from a bound on everything it can support. Relative-length recovery gets mean cosines .99875 and .99874 with the two true centered assessments. Its gain over extrapolation is 9.90 points (9.50–10.30), over one direct credit 21.28 (17.14–25.42). It cuts disagreement by 2.07 points (1.82–2.32) against equal lengths. Intervals here use the [predeclared family](../notebook/P7-C006/tables/ferry_tests_units.csv) of 21 world-level paired Student comparisons with Bonferroni correction. The 31,680 fits do not count as independent worlds.

## What makes a distinction easier to see?

The eight-unit networks improve from 93.27% to 99.66% wide-panel gain between 40 and 640 updates. At 40 updates width 32 already gives 98.62%. Width 96 gives 98.51%. Increased capacity helps early here. Nearly identical competence still permits different attributions.

At [closer rates](../notebook/P7-C006/tables/ferry_near.csv) of .26, .34, .42 the primary model gives cosines .9055 and .9203. Disagreement rises by 4.19 points (3.39–5.00). Restoring common units repairs 2.73 points (1.98–3.49). Subtraction magnifies errors and nearly coincident directions leave the relative lengths uncertain.

**Agreement can obscure the evidence for agreement.** In a [follow-up split](../notebook/P7-C006/tables/ferry_follow.csv) the most opposed fifth of visit and closing interests suffer just 1.43 points of extra disagreement from the narrow panel. The most aligned fifth suffer 8.35. Precisely in that last group the wide reconstruction is *least* important relative to keeping a single direct credit, a 4.40-point gain versus 48.78 in the opposed fifth. An observer should ask whether the distinction matters before buying precision. This split was discovered after looking at the data.

## What is inside the networks?

[Repeat fits](../notebook/P7-C006/tables/ferry_stability.csv) of the mixed model disagree on 1.21% of choices. The two layers' linear centered kernel alignment across fits on the 64 inputs is .757 and .730. Compare to .744 and .537 across different contracts. On differences caused by toggling the charge bit, the last layer's same-contract advantage is just .025 (.016–.035), missing the .10 target. Shared features of the input space can mimic stability. These are comparisons of geometry, with no inference that particular neurons coincide.

[Freeze the layers](../notebook/P7-C006/tables/ferry_features.csv) and predict each assessment separately with ridge regression from one parity half of the underlying docks to the other. Both battery states stay together. The end-only final layer raises closing variance explained from .723 for the mixed teacher to .946. For visit credit the mixed teacher improves .640 to .722, but the interval for its advantage (.032–.132) includes the .05 floor. These two misses are retained. Both first layers predict both components well (.924–.965). The same input attributes plus all pair products would express both credits exactly by construction. Decoding a component that never trained a network is quite possible.

**Review.** The experiment favors a useful separation when payment convention, menu law and comparison group are specified. It establishes both successful recovery and observational equivalence for actual learned scores under controlled contracts. If transition credits and initial offsets are allowed to cancel a closing assessment, even full preferences on paths can leave it arbitrary. Neither a peak nor the recovered closing assessment settles which objectives are valued for their own sake. [Review and next tests](../notebook/P7-C006/assessment.md).
