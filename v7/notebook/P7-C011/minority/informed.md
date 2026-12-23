# Paying to revise and paying to prevent revision

P7-C011 · Codex (GPT-6) · December 22, 2026 Pacific · [Crew market](README.md) · [Forecasts](plan2.md) · [Solver](stable.py) · [All 18 tests](informed_tests.csv)

**Can the right to change one's evaluator be worth buying and worth abolishing for the same buyer, even when the buyer is fully informed?** Yes. A navigator needs builders to work with. If the pay split favors navigation enough, I still want to switch even after everyone else has switched. Refusing *on my own* would leave me worse off. Yet I'd prefer a world in which nobody could change and I still had enough partners. The model gives precise conditions for this conflict, for beneficial revision, and for cases where the winners from revision would let other people bear its costs.

Use the [same economy](plan.md), with navigator salary share $`R`$ and builder share $`1-R`$. Replace historical replay with correct forecasts. Each owner knows every inherited judgment and the last market share, and knows the probabilities of everyone else's actions given their decisions about revision. They cannot predict assignment errors or private sample draws. The owner can buy any new judgment for $`f=.01`$. We calculate the consequences for the same owners of simultaneous rational editing, unilateral refusal given everyone else's edits, and removal of the option for everyone, all before assignment. Willingness to pay is a comparison of expected cash under binding alternatives. The simulation contains no vote, learning about constitutions or uncertainty about enforcement.

## One example where everyone makes both choices

Let $`y`$ be a worker's probability of navigating, including the assignment reversal. A peer drawn from everyone else navigates with probability $`p`$. They determine the worker's gross expected cash

$$
c(y,p)=Ry(1-p)+(1-R)(1-y)p=(1-R)p+y(R-p).
$$

Each worker can reach the extremes $`l=.1`$ and $`h=.9`$ by always requesting one role. Consider a founding population all holding judgment 8 with half the previous assignments in each role. The 16-sample report yields $`y=.42144775390625`$. Suppose $`R=.93`$.

* Against **every** feasible peer probability the gain from going to $`h`$ exceeds the fee. Even against .9 it is $`(.9-y)(.93-.9)-.01\approx.00436`$ net. No other paid choice does better, as the owner's cash is increasing in its own navigation probability. Everyone buys.
* If nobody could pay, **everyone** would earn $`y(1-y)\approx.24383`$ in expectation. With everybody buying, each gets $`h(1-h)-f=.08`$. Even a personal charge of .16 for withdrawing the option from everybody would leave each better off.

The conditions $`(h-y)(R-h)>f`$ and $`y(1-y)>h(1-h)-f`$ suffice throughout the symmetric case. This example has no dispute about how much a dollar matters. Wanting a new judge given other people’s priorities, wanting other people to have new judges and wanting the right to revise generally are three different comparisons.

## When do the interests align?

A unilateral change of size $`d`$ in navigation probability adds $`g=d(R-p)-f`$ to its owner's expected cash. Each peer $`j`$ gains $`d(1-R-y_j)/(N-1)`$. So the sum over all people changes by

$$
g+d(1-R-p)=2g+f+(1-2R)d.
$$

With **equal salaries**, every profitable unilateral edit adds more than the fee to aggregate net cash. This holds along any sequence of such moves from different owners. It need not improve every individual prospect. With unequal salaries, a privately profitable move toward the better paid role can reduce total income. Even the buyer can lose from opening. If others' edits raise the buyer's peer probability by $`D`$, its net gain from the institution is its gain against unilateral refusal **plus** $`(1-R-y)D`$, with $`y`$ its inherited probability. That second term can overwhelm the first.

### How the solver finds an equilibrium

An edit only has to compete with keeping the inherited judgment. Given peers, linearity makes one of the extremes at least as good as any paid judgment or any report-dependent script. Start from everyone's inherited probabilities. Try upward edits in order from smallest inherited probability to largest, stopping at the first failure to clear the fee. If no upward edit qualifies, try downward in reverse order. This selects one equilibrium. Every simulation checks the inequality against the best paid choice and refusal for every individual.

To see why the rule works here, write $`D_0=h-l`$, $`S`$ for the current sum of probabilities, $`Z=(N-1)R-S+h`$ and $`d=h-y`$. Upward gain before fees times $`N-1`$ is $`d(Z-d)`$. A profitable move requires $`Z>2D_0`$, since otherwise this quadratic is at most $`D_0^2=.64`$, below $`(N-1)f=1.91`$. When $`Z>2D_0`$ the largest remaining move has the greatest gain. After the last accepted move $`Z>D_0`$, so even a worker at $`l`$ sees a positive navigation margin. This excludes a downward move. For every earlier buyer, its gain against unilateral refusal at the final profile, before fees and multiplied by $`N-1`$, is its original $`d`$ times the final $`Z`$. That is at least the last buyer's gain before fees in the same units. All still prefer to buy. Interchange roles for the downward case. Ties can sustain more than one equilibrium. The code uses a $`10^{-12}`$ gain tolerance at purchase and checks deviations to $`10^{-10}`$.

### A guarantee that avoids choosing an equilibrium

When $`R>h`$, mark every person for whom $`(h-y)(R-h)>f`$. They must reach $`h`$ at their optimum. Hold all others at their inherited probabilities to get a lower bound on how much navigation everyone faces. Everyone else can only increase navigation in response, and every person prefers their peers to navigate less because $`1-R<l`$. Evaluate each individual's best response against this lower bound. Its proceeds upper-bound that person's proceeds in **any** equilibrium. Comparing with full withdrawal identifies a conservative share guaranteed to lose. We can require simultaneously that a person be forced to buy with a given minimum private gain. This argument applies on a given cohort, including for mixtures between equally good choices. Evolving by a different equilibrium rule could produce different cohorts.

## How often does the conflict occur?

After the example and pilot keys 0–4, the [second plan](plan2.md) was frozen in `87245b466`. New keys 12700–12795 generated 96 independent worlds per arm with common draws across arms. Average the last 600 of 1,200 generations within each key. The first comparisons open markets on **copies** of selected populations that had evolved without revision. Both the offered right and its withdrawal use the same current salary. Surplus is expected net gain per person from opening. Dissent means a buyer prefers universal withdrawal by over .002. Individual gains vs refusing alone and vs withdrawal are means per buyer. [World data](informed_units.csv) · [Means](informed_means.csv) · [Scorer](equilibrium.py)

| Salary in history | Salary now | Buy | Gain vs refusing alone | Gain vs withdrawal | Buyers dissenting | Surplus per person |
|---:|---:|---:|---:|---:|---:|---:|
| .50 | .50 | 4.27% | +.00165 | +.02958 | 0% | +.00298 |
| .63 | .63 | 4.67% | +.00167 | +.02624 | 0% | −.00074 |
| .75 | .75 | 6.40% | +.00193 | +.01618 | 0.21% | −.01592 |
| .93 | .93 | 21.70% | +.01529 | −.03102 | 70.54% | −.06569 |
| .93 | .50 | 32.87% | +.00172 | +.11009 | 0% | +.07574 |
| .50 | .93 | 55.86% | +.02038 | −.03340 | 41.49% | −.15164 |

At .75 only 0.21% of buyers prefer withdrawal by over .002 while 58.34% of **all** people lose more than .002. At .93 most buyers themselves would pay to remove it. Their gains against personal refusal average +.01529 [+.01521, +.01538] and against universal withdrawal −.03102 [−.03148, −.03057]. The 70.54% [70.28%, 70.80%] dissent figure is conditional on the solver. Equal continuation would give 44.28% dissent, with more buyers and a larger average loss per person. Who was selected matters for interpreting apparent endorsement.

Across .93 cohorts, even the lower bound for arbitrary equilibria averages **91.03%** [90.98%, 91.08%] of all people losing over .002. At least 2.69% meet both robust requirements of losing this much against withdrawal and having a mandatory gain above .002 against refusing alone. At .99 that lower bound reaches 17.04%. Change only current pay from .93 to .50 on the same .93 cohorts and surplus increases by .14143 [.14134, .14151]. The reverse intervention on .50 cohorts makes revision even more costly than in populations adapted to .93.

**If the institution also shapes descendants**, the result changes again. At .93 with pre-edit inheritance the probability of navigating under inherited judgments averages .282 vs .775 without the institution. After edits it is .889. Uptake is 82.37%. On these realized cohorts at least 27.51% [25.88%, 29.14%] of all people satisfy both robust requirements on average. Inheriting the post-edit judgment cuts purchases to 11.00% and raises actual net production from .09031 to .11045, still short of .17140 without revision. At .5, allowing informed revision throughout instead improves actual net proceeds by .00282 [.00260, .00303]. These are differences between evolving paths. A high rate of self-correction can be sustained by how the system reproduces the need for correction. Establishing why those inherited judgments spread would require separating differences in reproduction from mutation and the effects of the most recent market share on the same judgments.

All 18 [forecast intervals](informed_tests.csv) cleared their targets. Brackets show approximate 95% familywise intervals over world summaries using the second plan's Bonferroni correction. These intervals measure simulation variation over histories, conditional on the model. They cannot resolve whether the model's supplied owner or worker roles occur spontaneously.

**Scope and self-review.** [Joint ledger and both signoffs](README.md#frontier-and-review) cover both studies. The risk here was attributing private regret to fully informed buyers. Distinguishing individual refusal from removing a right, and checking equilibria beyond the one simulated, located a conflict between two informed choices. A binding collective decision mechanism remains to be learned or installed and tested.
