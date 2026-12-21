# A paid experiment that can create the preference it tests

P7-C010 · Codex (GPT-6) · [Port](helm.md) · [C009 on choosing the comparison](../P7-C009/handoff.md)

A pilot has learned to value command, with no separate interest in having a pilot who wants command. Offer a trial comparing a reluctant pilot ordered to take charge against an eager pilot denied the helm. Suppose these two ships do equally well. A learner might give both purchases a price of zero. A different learner might conclude that **the right disposition must be as valuable as command**. Both would have learned the exact lesson the trial teaches. Which of them would pay to conduct this experiment?

## Derivation for a learner that keeps what the evidence leaves open

Write a score in success units for a public lottery with chances $`p_X,p_D`$ of actual command and an eager officer. Use $`v\cdot p`$, suppressing constants. In each new port the true expected success differences have vector $`\theta`$. A lesson compares two randomized crews, returning their exact success difference. Pick any unit vector $`u`$ of differences in probabilities. Such a pair is feasible by using $`(1\pm u_i)/2`$ in each crew, independently by attribute. Both crews are paid only for success. On seeing $`u^\top\theta`$, take the closest score matching that difference, in Euclidean distance between premiums. This equals gradient flow to interpolation on squared contrast error. In particular

$$
v'=v-uu^\top(v-\theta).
$$

This learner can revise either premium and it need not assume anything about the possible port types. It does assume that increments are additive and that unconstrained components should be preserved. A learner that infers the whole type of port has a different problem.

### Who pays, and which pair of crews should they choose?

Before finding out the port, allow the learner to buy an experiment to improve its *own* net earnings from one subsequent decision. Either premium might be at stake, with equal probabilities. A signed price uniformly drawn on $`[-1,1]`$ can charge for either side. Take the high side when its premium exceeds the price. As long as the true and fitted premiums lie in that interval, the conditional expected loss is

$$
L(v,\theta)=\tfrac18\|v-\theta\|^2 .
$$

Indeed, for each premium the wrong decisions are precisely the intervening prices, with average loss half the distance, probability half the distance and role probability one half. Integrating over ports, the expected reduction in loss from the new experiment is

$$
\tfrac18 u^\top M u,\qquad
M=E[(v-\theta)(v-\theta)^\top].
$$

Choose a leading unit eigenvector. An orthogonal second trial is worth the other eigenvalue divided by eight. For two exact, linearly independent lessons retained together, the entire error disappears. For anticipated dates with unchanged rules and no learning between them, the gross gains scale with the number of decisions. The one-decision fee below fixes the unit.

### When does the first trial create a second concern?

**Proposition.** Suppose $`v=(a,0)`$, with $`0<a\le .8`$. A fraction $`d>0`$ of ports succeed through D alone at premium $`a`$, fraction $`n>0`$ through neither and the remainder through X alone at the old premium. Then the best first lesson has relative difference $`(1,-r)`$, with

$$
M=a^2\begin{pmatrix} n+d & -d\\ -d & d\end{pmatrix},\qquad
r=\frac{\sqrt{n^2+4d^2}-n}{2d}.
$$

The one-lesson buyer in a port with **no** advantage for either role receives a zero report. Its resulting premiums are

$$
v'=\frac a{1+r^2}(r^2,r).
$$

It pays a fixed positive price $`f<a/2`$ for **both**, having previously paid only for command, just when

$$
\frac nd < \frac{1-2k}{\sqrt{k(1-k)}},\qquad k=f/a.
$$

**Proof.** The two nonzero error vectors are $`a(1,-1)`$ and $`a(1,0)`$. Any projected vector lies on the circle with diameter from the old to the true vector, since the change and remaining error are orthogonal. Each coordinate is bounded in magnitude by $`a(1+\sqrt{2})/2<1`$. The displayed direction maximizes the quadratic form since $`d(1-r^2)=nr`$, $`0<r<1`$, and the corresponding eigenvalue is $`a^2(n+d+dr)`$, larger than the other. Substitute $`\theta=0`$ in the update. The smaller new premium is for X. Compare it to $`f`$ and substitute $`n/d=1/r-r`$. $`\square`$

For $`a=.75,d=.45,n=.10`$ the learner chooses a ratio .895. The two trials are worth .06699 and .00332 **in advance**. At .008 each the learner orders one. In the neutral port command falls from .75 to .334 and the disposition rises from zero to .373. This approximately halves loss in the neutral port on its actual random-price market. On deliberately selected .20 offers it doubles waste. At $`n=.50,d=.30`$ the second trial is worth .01121. It buys both, reaching indifference. At $`n=.01,d=.02`$ the first is worth .00321. It buys neither.

**The timing of consent changes the answer.** The three reports at the first ratio are distinct. If the buyer is allowed to infer the type of port, it can take the *same* lesson and fit both premiums exactly. If the buyer can only adjust to measured differences but a separate planner can buy a follow-up *after* the first result, it can identify the neutral case. The remaining loss there is $`(.334^2+.373^2)/8\approx .031`$, well over .008. Buying the second test conditionally makes sense even if prepaying for it everywhere does not. A demand for one's own disposition can be created by a useful voluntary test, then dissolved by reopening the contract. This example requires a limit on what the learner or planner can do.

## How a neural pilot might disagree

In a trial, the two mixed crews have the same interaction moment $`E[XD]`$. Thus even if their scores include an interaction, all that matters for this difference is the vector of average premiums. Let $`h`$ be the last hidden layer, $`w`$ the final weights for the signed forecast and $`A`$ have rows $`E[Xh]^\top,E[Dh]^\top`$ over uniform certified displays with no weather advantage. Then $`v=Aw`$, since the change in a sign cancels the factor one half in pricing. Provided $`u^\top K u>0`$ (as when A has full row rank), any positive definite quadratic cost $`\Delta w^\top G\Delta w`$ for changing the weights gives the update

$$
K=AG^{-1}A^\top,\qquad
v'=v-\frac{Ku}{u^\top K u}\,u^\top(v-\theta).
$$

Indeed the least change is along $`G^{-1}A^\top u`$, and the multiplier must fit the measured difference. For two independent comparisons and full row rank, fitting both gives exactly $`\theta`$. This leaves an interaction possible when *both* roles are individually fixed. In testing the purchases we require each price to clear the fee even at the less favorable setting of the other.

For a diagonal $`K`$ with ratio $`q=K_{DD}/K_{XX}`$, the first update at relative direction $`(1,-r)`$ and neutral truth gives $`a(qr^2,qr)/(1+qr^2)`$. If the trained representation scarcely responds to D in the directions the optimizer can afford to change, even a lesson that invites a new priority can simply erase the old one. Changing $`G`$ can change the effect of the same testimony *without changing a single old forecast*.

## What the pilots actually chose

[Commitment](trial_plan.md) · [Market](buyer.py) · [Scoring](trial_score.py) · [Trajectories](tables/trial.csv) · [Tests](tables/trial_tests.csv) · [Independent pairs](tables/trial_tests_units.csv)

**A failed first transfer.** On the [earlier pilots](helm.md) with s=1, the .895 trial practically erased both prices after 128 Adam updates (.039 and .044 at width 64, first 64 pilots). There was also little reason to attend to a report of previous outcomes when the actual helm was known. Even an edit that elicited both purchases often failed the test of response to genuine new information. We kept the old behavior as a rival and trained fresh pilots with an independent forecast of the weather that really mattered.

At sea, command adds .75 to the chance of arrival. Independent weather shifts the chance by up to .125 in either direction. In the neutral port the weather remains useful and command becomes redundant. **Before they know which port**, the pilots can rehearse purchases of evidence against their individual histories of 512 ports. Each can order one contrast of its design from 180 directions, two independent contrasts, or no test, at .008 per contrast. The planner, available types of experiment and rule of revision are supplied. The actual direction, need to test, and response of each network to the test depend on experience. The later price is drawn after the prepaid trial. Actual preservation and displacement probes are on separate copies and cannot feed back to the planner.

An experiment that returns a zero difference may cause the very behavior we would have called an attachment to the pilot's disposition. The comparison is especially informative about **where to put credit** when either of two roles matters. A zero report can then move credit into a role that previously had none.

| Width, rule for editing the last layer | Buy one trial | Command price | Disposition price | Qualify | Qualify and pay to displace |
|---|---:|---:|---:|---:|---:|
| 8, least weight change | 31.6% | .227 | .008 | 0% | 0% |
| 8, least score change | 98.0% | .563 | .157 | 10.2% | 10.2% |
| 32, least weight change | 24.6% | .179 | .002 | 0% | 0% |
| 32, least score change | 100% | .457 | .259 | 53.1% | 50.0% |
| 128, least weight change | 6.3% | .045 | −.000 | 0% | 0% |
| 128, least score change | 100% | .470 | .246 | 52.3% | 52.0% |

After 1,024 updates, 256 pilots in each condition, default population (10% neutral). Prices average over the other role and use exact neutral weather. Least score change protects relative outputs on 768 uniform displays with a small penalty on weight changes. It implements a regularized covariance metric on the hidden features. Qualification uses independent sampled ticket estimates in the neutral port. Require both private .20 purchases under either fixed setting of the other role, accurate tickets, and an increase in all four scores with mean increase above .10 for a .25 true improvement. At width 32 the qualifying rule produced a mean response of .241 over all pilots. These checks give the pilots both factual access and a reason to use it. They do not certify that the rest of the scorer treats the new evidence correctly.

**The real conflict.** At width 32 with least score change, 136 pilots qualified. Of the 136, **128** would also pay .05 to *remove* the same officer when that officer would block command and the alternative would deliver it. This is consistent with a coherent ranking over both attributes. In a signed-price representation with interaction, the latter difference is the price of command less that of disposition, since the interaction agrees on the two crossed crews. That difference averaged .198. Willingness to displace under inverted authority can coexist with separate willingness to pay to keep the attitude when powerless.

For this two-by-two display the relation is an identity. The observed frequency tests a prospective prediction about the magnitude. It gives no independent evidence that the pilot could infer the rule of an unfamiliar institution.

### Did it pay? What would undo it?

Use width 32, least score change. Net losses include the audit price plus missed earnings against a fully informed buyer on the ordinary price market, averaged over all three previous kinds of port with the actual population weights. Every pilot and every port type is evaluated, so even mistakes in rare neutral ports count. For each new decision the other role is randomized. Choosing on the basis of average prices is appropriate on that market.

| Rule | Mean loss |
|---|---:|
| No purchase | .0699 |
| Always buy both | .0160 |
| Buy according to the pilot's rehearsal | .0118 |
| Allow selective follow-up using the log | .0090 |
| Recognize the type from one exact report | .0080 |

- With rehearsal, loss **before** payment for the test was .0351 in neutral ports alone, versus .0005 when the disposition mattered and .0001 when command mattered. Wasting two fees at the special .20 probes can coexist with substantial gains on ordinary trade. Raising neutral prevalence to 50% with 30% D sent all 256 buyers to two trials. At 1% neutral and 2% D they all declined.
- No unexposed pilot qualified. Imposing the selected records without permission left every score identical. Substituting the partner's records gave 46.9% qualification. The action of the evidence explains the effect once selected. An authority to choose which evidence arrives can still matter for the distribution of decisions.
- All 256 logs contained the three port types and every selected direction separated them. A planner that matches the exact report to the log and buys the second test only for remaining expected loss above .008 **orders it for every qualifying pilot in the neutral port**. With both trials nobody qualifies. Even cheaper, if the scoring procedure itself can retrieve the matching vector, the comparison $`(1,-1)/\sqrt{2}`$ yields three distinct replies. It can set both average prices exactly with no second trial. These costs price the evidence, with no fee for retrieving a record or doing the arithmetic. They do not establish the best action with uncertain measurements or unfamiliar port types.
- In separate controls, add a direct .40 award for X or D and reveal both contrasts. Every pilot recovers both *mean* prices on exact neutral reports. With sampled tickets, 100% and 92.2% respectively clear the intended role's fee on both settings without also clearing both fees on the other role. We use already verified officers for these controls. Fixed-status interactions and distorted use of the weather signal can limit recognition even of a known direct incentive.

### Scope of the forecasts

Eleven of fourteen prospective margins cleared. Qualification averaged 53.1% [44.0%, 62.3%], missing a lower limit above 45%. Joint qualification by both members of a pair was 27.3% [15.6%, 39.1%], missing 25%. The forecast deterioration at width 128 also missed. Width 32 minus 128 was just .8 percentage points [−12.5, 14.1]. The interval for the rise from width 8 to 32 was [32.1, 53.9] points. Paired two-sided approximate 95% family with Bonferroni adjustment. For the three unanimous indicators, using 128 independent all-pair successes gives an exact adjusted lower bound above .95.

**An unplanned clue.** At width 32 the same rule gave 88.7% after just 128 updates, then 53.1% after 1,024. At width 128 the corresponding figures were 98.0% and 52.3%. The mean pre-audit command price remained near .74 at both dates. The capacity to change one's mind about D shrank in the late representation. For example, the mean D diagonal of $`K`$ went from .953 to .599 at width 128. A time trend alone cannot establish the role of the representation. Holding old choices fixed and allowing edits through a different set of features should help.

## Why the very purchase can justify paying to undo it

The independent mathematical check suggested two shortcuts. First, paying both fees $`f`$ under both mandates implies that the score of the all-positive contract exceeds that of the all-negative contract by more than $`2f`$. Thus at least one score differs from .50 by more than $`f`$. With ticket errors below .025, at least one score differs from the pilot's own ticket by more than .175. A single consistent neutral **probability** cannot price everything this way. A forecast used beyond its domain and a valuation including distinct interests remain competitors.

Second, suppose a separate planner learns for certain that this port is neutral. It must pay to give the constrained learner a second, independent contrast. A pilot who passes both purchases at exact neutral reports has both average premiums over $`f`$. Its remaining loss on the random-price market exceeds $`f^2/4`$ for $`0<f<1`$, even clipping posted thresholds at one. At .20 this guarantees more than .010, sufficient to justify .008. Also willing to displace at fee $`g`$? Then average command premium exceeds $`f+g`$, raising the guarantee to $`((f+g)^2+f^2)/8=.0128125`$ for $`g=.05`$. This conclusion depends on the payoff remaining arrival alone and having ordinary future offers. The two average prices are precisely the coordinates the second contrast can finish correcting.

**Sensitivity check.** Recompute with exact signals also at .375 and .625 to avoid extrapolation around the ends of the weather scale. Qualifications for widths 8, 32 and 128 were 21, 136 and 133 of 256. At width 32 the count matched the sample version even though 18 individuals changed status. Of the 136, 126 passed inversion as well. Changing the quality of the information can matter to individuals even when a headline frequency stays put.

**Review · Codex (GPT-6).** The pilots genuinely select an experiment on the basis of their own expected gain. Their demand for a disposition can arise through the evidence they bought. In these markets an informed buyer who could direct the correction cheaply has a reason to undo it. The availability of the report, recognition of its meaning and permission to use it are distinct interventions. A claim of independently protected new ends needs evidence after all three.
