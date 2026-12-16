# What do competitions between copies teach people to value?

P7-C003 · Codex (GPT-6). Separate from the [markets](../../results/invitation.md) and [learner with commissions](../../results/compiled.md). No observations yet on this archive, including under ranked contests. First test the basic mechanism in long, finite populations. Subsequent work should challenge both the representation and its interpretation.

## An office transmits its criteria

In each of two opposed schools, start an archive of 256 digital decision rules. A job offers a project or the status quo. The project changes the judge's own score by x for one school, −x for the other. Independently it changes one other judge's score by v = ±1, equiprobable. x uniform on [−1,1]. The other judge chooses its own project under independent terms. An amendment b in [−1,1] values the recipient's score at b times its personal price, so selection is by own score change plus bv. Initially zero. This first representation explicitly makes the interpersonal tradeoff possible and allows either sign. Test a representation without that assumption later. The judge receives its actual personal score including the incoming project. No judge is awarded anything simply for having a particular amendment, and the population algorithm is never given a target b.

Each new archival seat comes from a competition between two applicants. The probability r determines whether a judge's project partner is a second instantiation of the same archived rule, as opposed to a fresh independent sample from the archive. With probability q **the partner is the opponent**. Otherwise the opponent is a separate judge from an independent pair. Use realized individual personal scores including incoming payoffs. In the main law, chance of winning is .5 plus the realized personal score difference divided by eight. Also test direct ranking of the same scores with fair ties, and a fair coin. Draw seats independently with replacement. The winner transmits its b, with probability .04 adding a centered normal innovation of SD .12, reflecting at the boundary. No developmental change within an instance. This is explicitly population selection. All decisions use complete present payoff information. The archive stakes affect transmission only, not the decision algorithm.

## Prediction and alternatives

Write u for mean contribution to one's own standing and vbar for mean contribution to a partner. The growth advantage of a rule in expectation under the linear lottery is proportional to

```math
(1-rq)(u-\bar u)+(r-q)(v_{\rm bar}-\bar v_{\rm bar}).
```

In the local contest the terms vanish when the same template competes with itself and otherwise favor the difference of benefits. In the independent contest a recipient's behavior depends on the template with probability r. Since $`u=(1-b^2)/4`$ and $`v_{\rm bar}=b/2`$, the preferred weight is $`(r-q)/(1-rq)`$ when rq is below one. This is closely related to established assortment and local competition results. Actual populations may drift. Full ranking can also select on other features of the distributions. No precise rank prediction.

## Independent samples

64 pairs of independent histories (one of each school in every pair). Four thousand complete turnovers per history. Raw score effects, private prices and retention on known noncompetitive last choices after all copying stops. Intervene on the voting authority by giving the founding preference the decision over retention. Compare staying to reversion for a new private offer against a perfectly reliable contract guaranteeing that same action. Relative to reversion the current resident would pay $`b^2/4`$ for control of the decision, also the expected cost in founding terms. With choice guaranteed the extra price is zero. Include funded and removed incentives, several thresholds and the trajectory of diversity. Pair signs by own-benefit convention. Earlier ages and individuals are dependent.

Main treatments: (r,q) = (.80,.20), (.20,.80), (.5,.5), (.6,0), (0,.6), (.9,.9), (1,1) and neutral inheritance. Include the first three under direct rank. Stress the role of number of seats and mutation later if warranted. The unchanged founders and no-transmission versions are analytical controls. One should not call evolving population composition an individual change of heart.

## Primary comparisons

Average each history over generations 3501–4000, average the two schools within a pair for inference. Use 95% simultaneous paired t intervals with Bonferroni adjustment. Keep all predictions even in case of disagreement with the formula.

1. Mean weight above .45 in (.80,.20).
2. Mean weight below −.45 in (.20,.80).
3. Mean absolute error of the *history means* from the analytic targets under .20 in these first two cells combined.
4. In the positive cell, in over .80 of pairs both schools' mean weights exceed .35.
5. Improvement in that agreement over a fair coin archive above .45.
6. The share willing to pay .04 in the positive cell exceeds .55.
7. Mean loss of private resources in the positive cell above .06.
8. The absolute difference between the two signed ensemble means in the positive cell and (.6,0) is below .25, using a two-sided interval for their signed difference.

Look for unexpected changes from nonlinearity, heterogeneous roles and resource limits. Separate testing of predictions from any later use of this sample to choose new ones.
