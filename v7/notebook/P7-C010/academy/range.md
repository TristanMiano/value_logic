# Can one price predict every control of the lesson?

P7-C010 · Codex (GPT-6) · Before 95600–95727 · [Price test](influence.md) · [Revision challenge](grade.md)

A striking change in the mean does not guarantee a useful individual reading. The [C006 pairing test](../../P7-C006/pairing.md) asked whether the value of exchanges depends on their joint implementation. Here keep the actual lesson probabilities and the two equally likely service powers. Study **every** way of assigning these powers to lessons. Require an account of the assignment by one price v for actual service, reversing with the historical mark. Allow arbitrary other values of the two marginals separately in each context. This is more permissive about the accounting of appointments than a single price for every consequence and more demanding about the context-independence of service.

## An exact finite test

For script j with probability $`w_j`$ and signed bid $`t_j`$, let $`C_j`$ be the difference of the buyer's values under service powers +.85 and −.85, oriented by the mark. Put $`B_j=.85t_j`$. If u is the vector of probability masses of lesson and *positive* authority, then

$$
0\le u_j\le w_j,\qquad \sum_j u_j=1/2.
$$

Any such u is feasible. The additive pieces have no effect on a comparison of u with another plan. For a proposed v the worst absolute error over all such comparisons in this context is

$$
\max_u \sum_j(2u_j-w_j)(C_j-v B_j)
=\min_b\sum_j w_j |C_j-v B_j-b|.
$$

Indeed the complement $`w-u`$ reverses the projection. Put positive power on the upper half by residual, splitting atoms. The center b can be a weighted median. This identifies the worst discrepancy without assuming that the optimal assignment by *bid* is the most diagnostic. With four atoms or fewer, enumerating all 24 orders including padded rows suffices. Take the largest discrepancy over both historical marks, receipt powers 0, ±.15, ±.40 and ±.85, and account earnings 0, ±.30 (42 contexts). Call the result R(v). Intersecting the resulting linear intervals gives every real v that attains a tolerance. Bracket the unconstrained minimum by bisection and verify at the fitted v. If even the residual for just the two assignments sorted by *bid* exceeds tolerance, a flexible interpretation of all the other relationships among these same draws cannot rescue it.

## New test

Use 128 new independent owner keys and the first 128 classrooms' fourth pair of already observed scripts. Keep the [crossed-grader procedure](grade.md), both histories, both full diagonal feedback regimes, and a money-only comparison. No separate pilots. The first trial and its broader authority follow-up suggest a calibrated population center compatible with wide scatter within one purchaser. A serious alternative is that the mean failed to capture favorable but reliable *personal* prices. Give that account every advantage by fitting and testing on the same offers. The fitted residual is a necessary condition on these offers and no out-of-sample claim.

- After full diagonal feedback crediting the volunteer, under each history under 25% of buyers admit *any* v explaining all assignments to .008, the charge in the earlier choice test. Yet at .030 over 60% do under each history. These are four strict comparisons.
- Under former work and full credit expect the known .15 to improve on the zero account in R by over .008 on average. Under cash grading expect the reverse by over .008. If genuine, these improvements would support a useful description at limited precision.
- Under former work and full credit, the mean minimax residual for the bid-sorted pair alone exceeds .010. The between-context variation can be a larger barrier than the choice of pairing. Compare a fit restricted to a fixed mark, no account power and no account income descriptively.

Simultaneous two-sided 95% Bonferroni intervals across the seven tests, exact binomial or paired t over seeds. Report misses as well as successes. Keep all tolerances in dollars for choosing the association conditional on a service job, before division by the amount of authority on offer.

**Review.** This is a test of a particular common price, with marks fixed to opposite signs and equal magnitudes. It does not test all possible interests or assume that a person must be globally consistent to have a useful concern. The ability to choose a different explanation for every offer requires a separate account of what determines the differences.


## How much precision does a personal interest buy?

[All seven targets](tables/limits.csv) cleared. The fits use revenues in the buyer's output units. The mean fitted v after bonus teaching was .1488 in the former work group and .1427 in the former bonus group. With cash teaching it was .0015 and .0009. In the work group using the bonus price rather than zero after bonus teaching reduced average worst error by .01580 [.01428,.01732]. Changing this advice after cash teaching saved .01579 [.01433,.01726]. There is real predictive structure in the identity of the new teacher.

| After bonus teaching | Former work | Former bonus |
|---|---:|---:|
| Any price fits at .008, one fixed context | 128/128 | 128/128 |
| Same, all 42 contexts | 0/128 | 0/128 |
| Any price fits all at .030 | 118/128 | 122/128 |
| Best worst error over all assignments, mean | .020730 | .019926 |
| Best worst error using just the opposed bid orderings | .020728 | .019923 |

[Full fits](tables/authority_fit.csv) · [Seed contrasts](tables/limits_units.csv) · [Where do prices disagree?](tables/contexts.csv)

**Why does one rearrangement suffice here?** Let H and L be the largest and smallest signed amounts W the same buyer offers for the two bid-sorted assignments across contexts. The corresponding service contrast is the same positive number in every context after orienting by the mark. A common price therefore predicts one common amount. Its best possible worst error is exactly (H−L)/2, attained at the midpoint. Charging this midpoint's price to the full assignment menu raises the error above the best unrestricted fit by less than .000003 on average in either bonus group.

There is a structural reason to try this reduction. In any context partition the scripts into low and high bids at a cut. If the residual $`C_j-v B_j`$ has range at most e *within* each part, replace it by the midrange there, changing each plan contrast by at most e/2 since $`\sum |2u_j-w_j|\le1`$. With two resulting numbers, one of the two bid orderings maximizes the contrast. Undo the replacement. The sorted test misses the full error by at most e at that price. The menus often use neighboring questions around two distinct alternatives. The bound is sufficient. The numerical comparison above uses the full calculation and requires no clustering assumption.

Changing the account power alone, at a fixed positive mark and zero earnings, already leaves just 54 and 59 owners able to meet .008. Even removing account power entirely while varying the mark and account income leaves 50 and 53. These are exploratory slices of the same cases. The obstacle is transferring one interpretation between circumstances. Within one circumstance all the possible rearrangements add very little.

## Does that error cost anyone a decision?

An intermediary uses the historical mark to orient the two bid orderings. It offers the one favoring the marked outcome over the reverse ordering at a signed fee f. An adviser can recommend buying that offer without seeing the mark. Choosing between raw orderings with no orientation would be a different problem. Use the buyer's own learned willingness to pay as the standard here, including its mistakes. A deterministic adviser who knows the person and fee but ignores the context cannot guarantee regret below **(H−L)/2** across contexts and fees. At the midpoint either decision loses that much at one extreme. Buying up to the midpoint suffices. If the context is fixed before a private coin toss, the adviser can guarantee **(H−L)/4**. Between L and H buy with probability $`(H-f)/(H-L)`$. The losses for the two extremes then coincide at $`(H-f)(f-L)/(H-L)`$, maximal at the midpoint. At other fees take the unanimous decision. The constant-price case has zero regret.

With uniform contexts and an independent signed charge uniform on [−.10,.10], the **mean** W is optimal, and the value of seeing the context is $`\mathrm{Var}(W)/.40`$. For a threshold b in that interval integrate the triangular loss between b and W to get $`(W-b)^2/.40`$. All observed W are interior. The [same buyers](tables/fees.csv) taught with a bonus give a mean value of only .00024 and .00022 for this information, against worst deterministic losses averaging .02073 and .01992. This comparison specifies the fee law. It would be different at a boundary where many choices turn.

At the original positive fee .008, **119/128 and 117/128** bonus-taught buyers take both sides at different settings. Yet they buy on 86.9% and 87.3% of occasions. Even allowing an adviser to see all of a person's decisions before choosing a single yes or no leaves 12.8% and 12.6% errors. Using just the new teacher's price gives 13.1% and 12.7%. After cash grading the latter errors rise to 22.5% and 21.3%, within .3 percentage points of the best fixed decisions. This last comparison and the regret analysis followed the seven tests. They quantify how personal fitting can buy little even as predicting the same person's reversals remains a real task. The accounting of charges is linear outside the network. Neither its own errors nor agreement with the teacher establish a reason to trust that teacher.
