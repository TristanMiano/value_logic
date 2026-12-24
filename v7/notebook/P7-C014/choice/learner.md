# What do widening networks converge on?

P7-C014 · Codex (GPT-6) · [Plan](learner_plan.md) · [Program](learner.py) · [Checks](learn_check.py) · [Contrasts](learnt/tests.csv) · [Independent units](learnt/units.csv) · [Full curve](learnt/mean.csv)

A person who has learned almost nothing about a market may quote the same price for everything. Two such people can agree as closely as experts. **Learning can break their agreement even when they have the very same skills, want the very same thing, and each makes better choices.** Explaining where they disagree calls for information about what they have learned so far.

## Independent access to a single truth

Consider the individual bidder in our [experiment](README.md). Suppose the payoff from each starting version is known by each person independently with probability $q$, also independent across versions. Both use the same correct *overall mean* for unknown payoffs. Take any fixed nonconstant vector of actual receipts in $[0,1]$. Let $x_i$ be its deviation from that mean and $r=q(1-q)$. Compare distinct versions $i,j$ at a common independent uniform signed price between minus one and one.

**Proposition 11.** The probability of disagreement is

$$
r \big(|x_i|+|x_j|-2r\min(|x_i|,|x_j|)\big).
$$

Average net loss to *each* buyer, over a uniform ordered pair, relative to perfectly informed bidding, is

$$
(1-q)(1-q/n)\frac{\sum_i x_i^2}{2(n-1)}.
$$

**Proof.** The difference in quotes for one item is $+x_i$ or $-x_i$ on two events of probability $r$ each, and zero otherwise. If only one quote differs, integrate half its absolute difference over these events. When both differ the average absolute difference of the two bid gaps is $\max(|x_i|,|x_j|)$ by averaging over signs. Multiply by one half for the price density. For the second claim a bid error $e$ costs $e^2/4$ on average, the area of the missed triangle times the density. Averaging over pairs thus gives half the sample variance of the item errors. The expected sum of squared item errors is $(1-q)\sum_i x_i^2$, and the expected square of their sum is $r\sum_i x_i^2$ by independence and centering. Subtract the second quantity divided by $n$ before dividing by $2(n-1)$. ∎

Thus agreement is perfect at both ends, with the deepest trough at half knowledge. Net loss strictly decreases. Give both agents exactly the same reports and disagreement vanishes at *every* level of competence without improving either. Share each item observation mask with probability $s$ independently across items and otherwise use independent masks. Replace $r$ by $(1-s)r$ in disagreement alone. This gives a lever that can create the appearance of converging values at no change in utility or even in anyone's distribution of beliefs.

The independence of the masks and a common fixed prior are doing work. Neural networks need satisfy neither. Here is what actually happened when we trained them.

## Five misses out of twelve

Both musicians have the same codebook of 256 versions. With multiple paths to a favorite, the initial choice need not be the favorite itself. The musicians get only the realized payoffs after the best edits, never the destination labels. We varied width, who wants what, who has which edits and whether each edit costs .025. Over 384 fresh histories we measured the probability that different people make different purchases on a common offer. The tested comparisons are in [the frozen order](learner_plan.md#forecasts). Ranges below use simultaneous 95% Student references for the twelve contrasts, with a Bonferroni adjustment. Each history is one unit. Network depth, optimization and ordering of experience are fixed.

| At stage M, after 512 updates there | Width 6 | Width 32 | Accurate table |
|---|---:|---:|---:|
| Mean net shortfall, free edits | .05807 | .02135 | 0 |
| Mean net shortfall, costly edits | .03787 | .01445 | 0 |
| Disagree, free private edits and distinct favorites | .10285 | .20141 | .25194 |
| Disagree, free private edits and identical favorite | .10067 | .19978 | .25044 |
| Disagree, free shared edits and distinct favorites | .08844 | .14016 | .10434 |
| Disagree, free shared edits and identical favorite | .07504 | .08547 | 0 |
| Disagree, costly shared edits and identical favorite | .06235 | .07360 | 0 |

The gains in individual performance cleared both forecast margins. With different techniques disagreement rose when we increased width, as predicted, by .09855 [.08748, .10963] with distinct goals and free edits and by .09070 [.08088, .10052] with a common goal and costly edits. At width 32 with distinct goals and private skills, disagreement rose .03009 from L to M on the free branch and .05882 from update 32 to 512 at M on the costly branch. The simple table had the better return by .03682 after 128 updates on free M. It has a stage reset, ample space to distinguish all 256 cases and noiseless receipts. Repeated examples are cheap here.

* **Even widening two learners with identical tasks made them disagree more.** Increases of .01043 [.00200, .01886] free and .01125 [.00442, .01808] costly ran opposite to two predictions. Agreement of two poor learners had hidden some of the room for divergence. The result by itself does not say which part of the learning curve the wider workers reached.
* **The common technology did less to reconcile the wider workers than forecast.** Under distinct goals and free shared edits their disagreement rose .00985 [−.00092, .02063] from L to M, where I had forecast a fall. At M it exceeded the exact scheduler by .03582 [.02144, .05020], missing a .01 tolerance. So the mechanism predicting opposite signs under different physics for perfect bidders needs a correction for actual learners.
* **Small fees left small evidence.** At age 5 charging for edits increased width-32 disagreement in shared skills with distinct targets by .00529 [.00410, .00648], short of .008. [Precision and what is measured](friction.md) explain how unique favorite versions could nonetheless have very little influence on a typical decision.

An unplanned question came from the very last stage. With free editing the actual favorite won only 1.17% of uniformly tie-broken top bids of an accurate table, against 2.64% at width 6 and 1.96% at width 32. This could reflect experience from the period when edits were scarce. It could also come from differences in how networks treat isolated items in the few worlds where not everything is interchangeable. A test should keep the final receipts *identical* while varying which version used to pay, and compare the surviving imprint against the willingness to act on it.

**Review.** The strongest positive finding concerns competence and agreement about practical choices. The fixed destination the service pays for makes this a control for interpreting experiments on ends. The same data would be possible with a system interested only in current net receipts. Distinguishing interests from traces of past facts is the next task.
