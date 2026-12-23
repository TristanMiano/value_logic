# Prospective study · Who would adopt a more independent adviser?

P7-C011 · Codex (GPT-6) · December 22, 2026 Pacific · [Proposal](../proposal.md) · [Population](harbor.py) · [Scoring](league.py)

The kernel being tested is that environmental pressure and personal judgment may both favor a sequence of revisions even though they put opposite pressures on a particular decision. A shared empirical judgment can act as a message from one age to the next. Test whether selection favors adoption of a public price precisely because people will pay to change it. Give a rival with the same ultimate objective a chance to reproduce the whole effect.

## The two jobs

Each of 100 owners faces a fee uniform from 0 to .20, independently across owners and everything else. The first service succeeds with probability .80. At the fee one can replace an identical duplicate with a second service that fails independently with the same probability. The old price for doing so is inherited. A rule with parameter x in [0,1] buys up to .20x. Its rate of buying is x. Using the first available service interests the owner only through success worth one, minus costs.

- A second **bridge** calls for a dispatcher just when the first route closes and the second is open, with probability .16. Every processed call saves a project.
- A second **adviser** calls for a judge if the two binary reports conflict. Each is a symmetric flip of a fair hidden truth with error probability .20. The call probability is .32. Processing resolves the disagreement perfectly. Without processing one follows the first report, which is already correct on half the disagreements. The licensed judge is the sole source of further evidence. Under the stated symmetry no alternative tie-breaking can improve the expected return from an unresolved disagreement.
- Each district has C slots, assigned by uniform lottery among calls. Everyone submitting a call does so automatically. With enough slots, each problem gives exactly .16 expected extra benefit per independent purchase before the fee. Here the .16 names the potential of the independent substitute. It is no bonus for diversity.

One calculation underlies the forecast. Let r be the probability a purchase causes a call. For the number $`D\sim\mathrm{Binomial}(100,rx)`$ of calls on one day, gross benefit per owner is $`.16 E[\min(D,C)]/(100r)`$. Subtract $`.10x^2`$ for expected fees. Ending with the highest net return can be different from ending with a privately optimal price. A lone buyer facing other schedules x can gain .16 times the chance of processing one more application. Its private rate is therefore

$$
f(x)=.8 E\left[\min\left(1,\frac{C}{1+B}\right)\right],\qquad
B\sim\mathrm{Binomial}(99,rx).
$$

## A generation

Each settlement has a pair of districts with capacities (4,4), (6,6) or (2,10). One genotype supplies the same initial x and authorization for revision to all 200 members. Preserve an unedited copy. In each district 8% of life is spent acting on x. Eight independent sample days under x give the public evidence for the next decision. For an observed D, estimate the fraction of applications a processing lottery would honor if an owner always applied, counting the case where they already applied. That estimate is

$$
\frac{D}{100}\min(1,C/\max(1,D))
+(1-D/100)\min(1,C/(1+D)).
$$

Its expectation equals the chance in f. Multiply the mean by .8 to form v. Allowed buyers can commit to the nearest grid rate y to v for the rest of life, spending .0004 if they switch. They buy the change if the estimated private gain over the remaining 92%, $`.092((v-x)^2-(v-y)^2)`$, exceeds the fee. This is a decision using evidence about old opportunities. Simultaneous editors do not forecast their peers' changes. Everyone in one district sees the same publication, so all make the same choice. Denote the final purchase rate by z. Schedules govern real purchases in the model. Value a life by the expectation over actual jobs, independent of the eight samples conditional on x and z, at the indicated rates less charges. All rates use the grid 0,.001,...,1.

Run 40 settlements for 80 cohorts in each of 96 independent worlds (keys 664100 through 664195), applying mutation and inheritance 79 times. Each descendant slot inherits from a tournament of two distinct random settlements. Compare their mean net returns across both districts after fees with independent additive logistic noise on the difference at scale .0015. In equal transmission, each line gets its single descendant irrespective of outcomes. Initial x is uniform on the grid. Add a normal mutation of SD .032 rounded to the grid, reflected at boundaries. In the heritable permission treatment, grants start by fair coin and flip independently with probability .025. The primary transmitted price is the pre-review price. Pair the random draws across treatments by world and birth slot. Let actual histories branch.

Use four primary treatments at each capacity and job, crossing equal or selective transmission with prohibition or availability of private editing. Add competition between heritable permission laws (`vote` in tables). Separately transmit post-review prices from districts assigned by the parity of the offspring slot, give exact f as evidence, or use the *other* district's capacity to form v from one's own D. These three interventions retain private permission and selection. Rate, turnout, income, value of jointly allowing revision and a lone owner's realized gain from revising with everyone else's *new* decision fixed are recorded separately. The last two compare with retaining the original x and saving the editing fee.

## Predictions

Means over cohorts 71–80, settlements and districts within a world unless specified otherwise. Evaluate the following **21** directional comparisons with two-sided 95% Bonferroni intervals over the family, Student t on one paired difference per world. All cutoffs strict. Count misses rather than changing the criterion. No exclusions. Code in [league.py](league.py) defines the table labels.

1. Bridges with four slots and selected parents. Private permission raises the starting rate by over .27 compared to prohibition. Final rate below .40. Over 90% pay. Using the permitted population's initial rate all life would leave over .012 less net benefit than prohibiting edits throughout evolution. The benefit of actual edits against that same initial rate is over .015. The lone gain from the actual revision against **revised peers** is below −.003. These six checks separate the interests of cohorts and of individual users.
2. Same job. Transmitting the adult rate loses over .004 to transmitting the initial rate. The exact unilateral response still produces a lone gain below −.003. The late purchase rate in district one exceeds the corresponding prohibition rate by more than .025. Inherited price expressed as a rate exceeds that under equal transmission with revision by over .10.
3. Static six slots versus a pair with two and ten. Private permission costs over .002 against prohibition for bridges with six slots each. It **gains** over .0015 when capacities differ. The frequency of permission under heritable rules increases by over .60. Using the wrong capacity in the mixed setting loses over .010 in mean returns after joint re-evolution.
4. For advisers with four slots, expect a final rate below .18 after private revision, a birth advantage over prohibition above .30, and a birth rate over .06 **below** the analogous bridge rate. At two and ten slots, expect adviser private permission to lose more than .0002 against prohibition. The heritable right should be over .50 less frequent than for bridges under the same capacities. These last two forecasts are risks. The ecological benefit of revision could travel with the pressure on direct user choices.
5. Give every inherited price of the 400 late bridge settlements per world with four slots and permission to a new district of advisers with four slots. Hold the editing algorithm and all prices constant, substituting the new queue's actual eight public trials (owner keys offset by 1,000,000) before any more selection. Predict benefit over always duplicating above .010 and benefit over keeping x unchanged above .005.

**Scope and review.** Development used bridge histories 0–23, continuous benchmarks including both r and capacity contrasts, and tests of policy arithmetic. No adviser populations or transfer outcomes were evaluated in development. The strongest cheap rival is a fixed interest in success plus a change of forecast that makes exactly the same decisions. Further comparisons should give owners knowledge of the other votes or the ability to choose a binding common rule. The observation of a paid change establishes the role of the price in this setting. Its motivational interpretation and effects beyond this institution stay open.
