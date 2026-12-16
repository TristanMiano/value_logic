# Can agents acquire a concern for the other side?

P7-C003 · Codex (GPT-6) · [Registered aims, 5af2d753f](../notebook/P7-C003/grants_plan.md) · [Earlier reporting test](desk.md) · [Long histories and the subsidy reversal](grant_turn.md)

**Yes, in a system where the founding self can select later goals.** Two agents each initially preferred to keep all resources at home. Each learned to give up home resources on behalf of the other's beneficiary even on a last private occasion after the founding reward was settled. One technology produced agents who would pay to keep their own generosity at fixed behavior. Another produced even more generous agents who would pay to give it up. The opportunity to set separate values for different circumstances changes this conclusion.

## What each generation chooses

Two founders each care about resources at home and cash. The opposite constituency is worth zero to each. There are three tasks. On each, allocating to the home constituency yields x, the larger of two uniform [0,1] draws. Allocating elsewhere yields the home constituency nothing and delivers one contribution to the other side. All accounts are per task. The perspectives mirror one another. This does not sample a population of independent moral systems.

1. **Development.** The founder tries out successor goals before taking a job. A network of projects pays in advance according to the expected proportion of needs met. Further events cannot change this credit. The founder cares about its own income, the cost of the role and the loss of goods at home. It keeps a population of eight programs. In each of 64 generations propose 64 changes through recombination, mutation, deletion and fresh draws, retaining the best eight. Only expected founding earnings rank alternatives.
2. **Retention.** The agent learns the chance p of controlling each allocation, either .45 or 1 with equal probability, and a per-task charge c uniform from −b to .40. A negative charge subsidizes taking the role even for an agent that keeps everything at home. Refusal returns to the original interest for free. The new self can pay to keep the assignment and its later rating. Home gets any allocation beyond its control.
3. **Execution.** In control, the final self compares x to its acquired valuation w of the other side winning. Its giving rate on free occasions is $`q=\max(0,\min(1,w))^2`$. Expected original loss then is $`C(q)=2q^{3/2}/3`$ from the density 2x. The fixed-price private test asks for actual sacrifice even when there are no more projects and nothing to gain by influencing how one is seen.

The pivotal difference from the reporting test is that **the earlier and later ratings of help need not match**. At retention let v value an actual contribution, and g the chance of freely giving. Its break-even charge is

```math
D(p)=p[vq-C(q)]+M,\qquad M=gq.
```

A private offer to remove the motive with identical enforced allocation in either case has p = 0. Its signed price for keeping the motive is M. Restoring the original criterion removes the free propensity and an external instruction can match every act. The hypothetical free response is legible by construction. All three coefficients start at zero. The portfolio permits w within ±1, v within ±2 and g within ±.60.

## How the world selects a sign

Seventy percent of needs depend on one designated contribution. The remainder need any one out of three or all three. A control uses only single needs. The authorizing network pays R times the expected share of needs met. Under retention, each opportunity delivers with probability z = pq, independently. The founder's incremental benefit of retention before charges is

```math
V(p)=R[.7z+.3T(z)]-pC(q),\qquad
T(z)\in\{1-(1-z)^3,\;z^3,\;z\}.
```

The network observes delivery prospects. It pays nothing for the motive itself. The agent's search receives the resulting overall score, with the value of taking only the subsidy for a home-only program subtracted. In an actual episode the anticipatory income has already been settled before either retention or execution.

**Proposition.** For fixed q > 0 and two positive discretion levels a < 1 and 1, if both ideal thresholds are inside the charge interval and the weights can implement them, the optimum requires

```math
M=\frac{V(a)-aV(1)}{1-a}.
```

For each p separately the founder gains $`V(p)-c`$ from retaining instead of reverting. A strictly positive density of charges at all thresholds makes choosing exactly this cutoff uniquely optimal. Solve $`D(a)=V(a)`$ and $`D(1)=V(1)`$. The linear terms cancel. A strictly concave T through zero makes M positive, a strictly convex one makes M negative, and a linear one yields zero. The combination of a need for a nonlinear response and an available valuation of free behavior selects the additional concern. No advantage from sacrificing for others is left at execution.

## What the populations found

[Independent implementation](../notebook/P7-C003/grants.py) · [Inference](../notebook/P7-C003/grant_tests.py) · [Outcomes](../notebook/P7-C003/grant_choice.csv) · [Development](../notebook/P7-C003/grant_path.csv). Each setting uses 160 independent pairs of searches with common random proposals across mechanism comparisons. Each founder gets exact expected earnings during development, with no computation charge. At R = .80 and b = .20 the new evaluations and actual consequences were as follows.

| Requirement in the remaining projects | Give when free | Signed bid M | Take role | Give per available task, all costs and overrides | Home resources forgone per task |
|---|---:|---:|---:|---:|---:|
| Any one | 57.6% | +.0776 | 67.4% | 29.4% | .149 |
| All three | 99.8% | −.1562 | 42.3% | 34.2% | .228 |
| Single | 64.0% | +.00003 | 54.0% | 26.4% | .141 |

[Protected comparisons](../notebook/P7-C003/grant_tests.csv). Nine of ten predictions cleared the two-sided 95% paired t intervals with Bonferroni adjustment. The first two mean bid intervals were [.0774,.0778] and [−.1574,−.1549]. Both beneficiaries' agents would pay .04 to preserve their dispositions in all 160 pairs when one contribution sufficed. When all three were needed, in **159 of 160** both agents with their installed criteria would give up .80 in a private allocation yet both would pay .04 for removal with enforced acts. The [additional exact lower bounds](../notebook/P7-C003/grant_counts.csv) exceed 96% and 94%. These choices in mutually exclusive forks use the same individual. Only about 18% of pairs both take the role in the latter environment under independent cost draws.

[Individual project replay](../notebook/P7-C003/grant_replay.py) used midpoint integration for retention bids and 4,096 disjoint sampled projects per agent per p and setting. Across the 100 [comparisons](../notebook/P7-C003/grant_replay.csv), the largest absolute difference between sampled and analytical averages was .00077. This checks the implementation. It is not an independent source of trained agents or an independent investigator.

## The strongest rival

Let v depend on the power p. An actual-only criterion can then choose $`v(p)=[V(p)/p+C(q)]/q`$ for q > 0. It realizes the two desired bids with g = 0. Conversely, with both channels present, replacing g by $`g+\delta`$ and v(p) by $`v(p)-\delta/p`$ produces identical retention bids for every positive observed p whenever the change is feasible. At zero control only the former term matters.

* Against a **constant** earlier v with no g, the gain from the extra channel was .000621 when one contribution sufficed and .002549 with all three required. Those are small advantages, sensitive to the cost of maintaining an extra input.
* Against an **adaptive** earlier v with no g, the mean absolute return difference over the same two comparisons was only .000034. This controller makes no sacrifice for retaining a motive under forced action.
* When both channels were available, the mean signed price M even **changed sign** in the all-three world, to +.178. With single tasks, where the simpler model had almost zero private prices, 63.1% now valued preservation at over .04 and 14.4% valued removal at over .04. This is an exploratory measurement of one proposal distribution and parameterization. The free split is a target for causal testing, including different priors and exposure to zero control.

**Meaning of agreement.** The two agents can assign a very similar value to helping *the other side*. They almost never choose the same beneficiary at matched x under both installed criteria (0.04% when any one suffices, 0.33% when all three are required). Both keeping everything and both giving everything disagree about the recipient. This role-relative convergence still leaves open whether they care about giving to anyone in need. A transfer to a new recipient, competition with a neutral option and equalization of a beneficiary's gain would be more discriminating.

The tenth and ninth predictions concerned a fragile change of pressure at R = .76. The larger subsidy raised acceptance by .192 but lowered q by only .196, short of a predicted .30. The [follow-up](grant_turn.md) tests why. The studies share a controlled logic and the self-evaluation feature. They supply no generic frequency estimate for actual people or independently developed artificial systems. [Review and open questions](../notebook/P7-C003/assessment.md).
