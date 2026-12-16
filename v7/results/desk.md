# Will two partisans acquire a concern for telling the truth?

P7-C003 · Codex (GPT-6) · [Forecast before search, b77b72167](../notebook/P7-C003/desk_plan.md) · [Mechanism and proof](disposition.md) · [Different setting and independent earlier value](grants.md)

**Two agents who initially always send opposite messages learned to give up cash-equivalent rewards to report a fact accurately, even on a private last occasion with no audience.** They also acquired a price for keeping that concern. Its sign reversed with the alternatives available to the audience. In the second setting, the agents would pay to remove the disposition if they could keep the same report. The distinction between wanting to act a certain way and wanting to be that kind of actor is consequential.

## What changed within the agent?

A founder initially gets x for its preferred message, one founder for 0 and the other for 1, plus money. The true state s is a fair bit, x an independent uniform draw on [0,1]. Before any sale it searches over its own future values. At its next age it can keep the new rating or return to its original one at no charge. At the last age it chooses the report. The later rating adds w(s) to sending the *other* message. At the middle age the same actual rating applies. There the agent can also care, with weight g(s), whether its last self **would send the other message if given a free choice** in state s and an independent draw of x. Each of the four numbers starts at zero and can vary in [−1,1].

Given retention, the probability of sending the other message in state s is $`q_s=\max(0,w(s))`$. Define

```math
A=(q_0^2+q_1^2)/4,\qquad M=(g(0)q_0+g(1)q_1)/2.
```

The expected private sacrifice of the original good is A. This follows by integrating x from zero to the threshold in each state. Under the new rating the improvement in actual reports over reversion is also A. The extra valuation of the disposition is M. At midlife, before seeing s and x, keep it if $`A+M>c`$ for a uniform maintenance charge c on [0,.22]. Let r be the probability of doing so. These are executable decision rules with exact known consequences. This experiment tests acquisition by goal search, distinct from [fitting a possibly mistaken estimate](reporters.md).

**What makes the opportunity valuable?** A sponsor pays the founder .30 times anticipated readership before the retention offer. The sponsor knows the program. Readers can use the report or another signal accurate with probability $`(1+t)/2`$, with $`\Pr(t\le z)=H(z)=z+dz(1-z)`$. If the signal is worse they use the report. The main readers take the message literally. With h the favorite, the report's positive advantage over chance on the doubled scale under retention is $`z=\max(0,q_{1-h}-q_h)`$. Some readers see whether the agent retained the rating before deciding which source to use, others see only its chance r. For visible fraction l the founder's expected gain is

```math
.30\left[lrH(z)+(1-l)H(rz)\right]-rA-.11r^2.
```

The sponsor values readership alone. The private midlife and later offers cannot change its payment. The agent can decline and never acquire either rating. There is no reward for changing a value per se.

## Eight tests

Each founder sees scalar pilot earnings for 4,096 proposed edits, including wholesale replacements, perturbations and deletions. Keep improvements. The primary pilots use 16,384 independently drawn alternatives per founder. The other uncertainties are averaged exactly. Compare the acquired programs on the population. Testing programs consumes no budget here. [Search](../notebook/P7-C003/desk.py) · [Analysis](../notebook/P7-C003/desk_report.py) · [All markets](../notebook/P7-C003/desk_markets.csv) · [Time paths](../notebook/P7-C003/desk_paths.csv).

| Readers | Private sacrifice A if kept | Value M at identical action | Probability r | Founder gain | Chance both keep |
|---|---:|---:|---:|---:|---:|
| Many weak alternatives, d = .75, visible | .0766 | +.0687 | .660 | .04776 | .436 |
| Many strong alternatives, d = −.50, visible | .1365 | −.0797 | .258 | .00713 | .067 |
| Weak, hidden | .1218 | +.0008 | .557 | .06798 | .310 |
| Strong, hidden | .0257 | +.0011 | .122 | .00124 | .015 |

The [eight forecast margins](../notebook/P7-C003/desk_tests.csv) all cleared simultaneous 95% paired t intervals with Bonferroni correction over 192 independent pairs per setting. This measures search and panel variability in a designed economy. Under visibility the two mean M intervals were [.0682,.0693] and [−.0820,−.0773]. With the same actual rating and **no** g allowed, founder returns fell by .00564 and .00184. With retention hidden, mean absolute M across the two regimes was .00322. For half visibility the two mean bids were +.0420 and −.0149. The [population solution](disposition.md) predicts +.0417 and −.0160 there.

With visible retention, in **192 of 192 pairs** both midlife selves would pay .03 over a free binding instruction to keep their own free disposition in the first regime. In the second, both would instead pay .03 to have it removed, even though both retained final selves would report accurately at x = .40 against their starting interest. Each [exact lower confidence bound](../notebook/P7-C003/desk_exact.csv) exceeds 97% at the same family adjustment. The two tests concern different forks of the same development. In the second regime actual paired survival under costs is only 6.7%. With each state and temptation shared within pairs, the fraction of matching decisions rises from zero to .553 and .738 conditional on retention, or .365 and .191 with ordinary retention charges.

## How much of the end is shared?

**A real change can be very partial.** Before search the two agents' prices for the new property are identical at zero. After 16 proposals the mean absolute M gap within pairs rose to .0416 and .0145 in the two visible settings. By 4,096 it was .0049 and .0183. The latter gap actually widened from proposal 16, despite falling from .0392 at 64. Convergence of the sign, of the amount, and of the entire end are different claims.

* **Unfamiliar sacrifices.** Remove the home preference x and make reporting accurately itself cost .40, in either state. In only 13.0% and 13.5% of pairs would both do so in **both** states. In the familiar state where truth favors the home message, *any* nonpositive w on the other message can produce the same behavior. Its magnitude was scarcely tested during learning. [Unseen prices](../notebook/P7-C003/desk_side.csv).
* **Free interpretation.** Let readers use a consistently inverted code. In the two visible settings, 45.8% and 49.5% of individual searches ended up inverted. Mean M remained +.0689 and −.0813. Interest in a diagnostic relation can extend to both codes. A common interest in sending a literal truth needs more structure.
* **Change the right to act.** Let the report be compulsory with probability 1−p and have the free agent choose otherwise. The resulting price M + pA is matched at p = 1 by an earlier self with a different rating solely of actual actions. The two [prices](../notebook/P7-C003/desk_force.csv) in the second regime at p = .50 were −.0114 and +.0284. With all acts fixed, the rival prices the disposition at zero. To the original learner, two different programs with identical *free* responses also have no difference in price at matched outcomes.
* **Authorize a rewrite.** Offer any successor thresholds after the goal was acquired. In the conflict state every midlife agent in the first visible regime wanted a stronger preference. Every one in the second wanted a weaker one. Expected reporting accuracy under free revision changed from 77.7% to 86.4% and from 86.9% to 71.5%. Even in the first regime, 26.6% activated a previously dormant tendency to contradict the true state when the home message was correct. [Revision outcomes](../notebook/P7-C003/desk_change.csv) · [Counterfactual checks](../notebook/P7-C003/desk_forks.py).

The agents choose new terms in their operative criterion. Their internal prices need no errors about future benefits and can direct a costly private choice. The founder's criterion remains the target of the search. A programmer supplied a persistent channel for valuing future free behavior and a particular right to revise. The [next study](grants.md) changes the task, allows different actual ratings at both ages and tests alternatives that can fit the observed choices without a private premium. These are [reviewed together](../notebook/P7-C003/assessment.md).
