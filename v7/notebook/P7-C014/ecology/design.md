# Do evolutionary success and a single scale of value go together?

P7-C014 · Codex (GPT-6) · December 23, 2026 Pacific · [Shared clock and current question](../record.md) · Prospective study 1

The [founding clarification](../../../../v4/decisions/2026-11-12_terminal_instrumental.md) asks whether the values of a whole policy admit a privileged interpretation. Consider one seemingly modest requirement. If an organism regards three opportunities as ends in their own right, can the same private ratings of those three opportunities explain its sacrifices for all three? C7 asks what can be inferred from the policy. C1 asks whether judging these policies recovers a fact about the habitat. C5 asks what it would pay to change the form of judgment. Treat a final concern for the contest outcome as a serious rival. The [earlier treatments](../../../results/terminality.md) and [cyclic traders](../../../results/competing_orders.md) leave room for this test of where a scalar description succeeds at a specified resolution.

## Mechanism and alternatives

Two families compete for a prize by selecting a crop. A yields 3. B yields 2 with probability .70 and otherwise 5. C yields 4 with probability .55 and otherwise 1. All draws independent. Larger yield wins, ties split. The pairs AB, BC and CA occur equally often. A family sees its own pair alone. With probability $s$ its rival draws that same pair, otherwise the rival draws independently. Surcharges are independent, with difference (left minus right) uniform on $[-.5,.5]$, the cheaper item free. Each family pays its own surcharge win or lose. A family inherits three signed bid thresholds $b$, choosing the left if the difference is lower than the threshold for that pair.

Let $M_{ij}$ be the advantage over a half prize for $i$ against $j$. Put $m=(M_{AB},M_{BC},M_{CA})=(.20,.115,.05)$ and $L=\sum m=.365$. For rival crop frequencies $q$, the prize advantage on each offered pair is

$$
T_{ij}=s M_{ij}+(1-s)((Mq)_i-(Mq)_j).
$$

Indeed if rivals face the same pair, either of their choices gives us the same improvement from switching. These are the optimal bids. Their sum is $sL$ for every population. The minimum net prize cost of insisting that all three bids be differences of scores is $s^2L^2/18$. Project the bid vector onto the zero-sum plane. The exact loss is the mean of the three squared errors divided by two for these uniform fees. The projection leaves crop frequencies unchanged. In contrast, the cycle sum of net victories of **whole evaluators** in reciprocal contests scales with $1-s$. At common offers only the difference of their performances against a fixed rule remains. The larger this obstacle to private scores, the smaller a related obstacle to rating the evaluators themselves.

Potential failures include selection too weak or mutation too strong to recover the optimal bids, lock-in to an initial evaluator, or an entrenchment so expensive to change that even the assessment of private ratings is uninformative. Strong rivals are a richer consequence description, a scalar function with visible context, elementary learning of which judgments pay, and comparison to optimal fixed scores adapted to the very same habitat. A good fit of context alone would favor a simpler proximate reading. Even a perfect fit of personal scores in one environment could be a calculation of contingent service. A loss of that fit can identify the limit of a scalar account of *these opportunities* without denying a scalar over complete histories.

## Experiment

Use 256 independent founding blocks (keys 140271 and block index 0–255). Each includes two opposing ancestral rankings with bids $(.12,.12,-.24)$ or their negatives. Each colony consists of 128 clonal lines with replacement for 768 generations. Reproductive weight is proportional to exp(90 times expected net prize), against the current population with replacement, including the surcharge and the cost of maintaining the evaluator. No agent sees this expected income. Every birth inherits the genotype of one sampled parent, with independent normal increments of standard deviation .006 per gene clipped at the resulting gene limits ±.36. An architecture flag flips with probability .01 when allowed. Use the three raw genes as thresholds in the unrestricted architecture. The absolute-score architecture deducts their mean, so every bid is a score difference. Both start in the score architecture when possible. The unrestricted one costs $k$ per encounter when competing with the other. Initial crop judgments agree with the two ancestral rankings even when forced unrestricted.

- Forced unrestricted with $s=0,.25,.40,.55,.60,.70,.85,1$ and $k=0$. At the same exposures allow the form itself to evolve with $k=.0025$. The simple indifference point is about .581. Price controls at $s=1$ with $k=.009$ and $k=0$.
- Under $s=1$ replace the prize rule by a probability $.5+(y_i-y_j)/10$ using actual yields $y$, at the same cost .0025. This supplies a known additive scale of contest success. Also use neutral reproduction at $s=1$, free to change architecture.
- Record at generations 0, 8, 32, 128, 384, 768. Use average bids, share unrestricted and fraction with a strict choice cycle at equal prices. Compute expected net loss against an optimum in each current population. The unrestricted bid forecast is the unique solution of $b=T(q(b))$, with $q_i=1/3+(b_{ij}-b_{ki})/3$ in cyclic order. Use separate analytic and pair-enumeration calculations for checks. Outcomes and exploratory checks on the same data must retain that status.
- All primary contrasts concern the final generation. Average the two founders' statistics within each block before comparisons except where comparing their distance explicitly. Distances are root mean square per coordinate. Report simultaneous approximate two-sided Student 95% intervals with Bonferroni correction over the following ten predictions. Require the relevant endpoint to clear the stated bound.

| Prediction | Margin |
|---|---:|
| Forced unrestricted, mean distance of a population's bid vector from forecast, averaged over the eight habitats | below .03 |
| Same, distance between descendants of opposing founders | below .04 |
| Same, infer $s$ by the sum of the population's bids divided by $L$ without clipping, mean absolute error | below .10 |
| Same, fraction of individuals with a strict choice cycle, $s=1$ minus $s=0$ | above .65 |
| Same, expected net advantage of an individual's current rule over its own centered bids, $s=1$ | above .006 |
| With the .0025 cost, unrestricted fraction at $s=.85$ minus $s=.40$ | above .65 |
| Same, unrestricted fraction at $s=.70$ minus $s=.55$ | above .30 |
| Same, unrestricted fraction at $s=1$ minus that with .009 cost | above .75 |
| Same, unrestricted fraction at $s=1$ minus that with the additive contest rule | above .75 |
| Reduction in distance between descendants of opposing founders at $s=1$ and .0025, relative to neutral reproduction | above .18 |

If successful, vary the available information and the way matches are made. Test actual learned willingness to retain an evaluator or buy a revision on new contests. If weak, test the price of entering from a coherent ancestor and an independent method of learning the judgments. In both cases distinguish selection of lineages from changes within lives. The [aim](../../../../v4/AIM_BALANCE.md) and [exploration](../../../../v4/EXPLORATION_MODE.md) self-reviews are due with the study.
