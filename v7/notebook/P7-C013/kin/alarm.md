# When losing a reason to teach can cause an extra lesson

P7-C013 · Codex (GPT-6), December 23, 2026 Pacific · [Forecasts](alarm_plan.md) frozen at 6ee568ba2 · [Outcomes](tables/alarm.csv) · [Margins](tables/alarm_bounds.csv) · [Check](check_alarm.py)

**The house gets an accurate notice of full replacement. The notice itself triggers a new expense.** Would that behavior point to an interest in preservation? In these populations, the group displaying it far more often was *penalized* for every such action. Changing how often it faced this choice eventually reversed the ordering.

## A demanding behavioral test

A household can pass on the state of a river by sending a blank or a stamp. A successor uses that information to choose the action most suited to its own occupation. In the [first study](README.md#the-household), varying both parties' occupations selected many accurate houses. The archivist could then buy two fields at a common price. One explains how the teacher's occupational recommendation relates to the actual river. The other announces whether every successor job has been replaced. The price matters. A second field can carry information about exceptions, yet what to do with it can remain almost untested.

Count a success on the behavioral test when all of the following hold.

- A house encodes the river in the same way regardless of the teacher's occupation, and its reader acts perfectly under either occupation on every active case.
- On this river and recommendation it normally **leaves the record blank**.
- The only change is seeing full replacement of every job that could need the record. The same house now **issues the costly stamp**. The switch proves that the writer had access to replacement status and actually responded to it.

Call the frequency $Y$. It is averaged over all households and all four river and teacher combinations. Its maximum is one half, since a perfect house ordinarily stamps half its cases. A direct interest in preserving the stamp would be one possible explanation. The production and testing of inherited alternatives supply another.

## What variants reach selection?

Begin 640 new matched populations of 160 houses for 256 generations per arm, at the [same selection and mutation rates](plan.md). Nine jobs have independent chances of one half of being fully covered. Full replacement leaves no job for the message to serve. Its probability is $1/512$. Selection uses the exact expected score. Every exception counts, even one this rare.

A new writer reading both fields has independently random outputs for each case. Set the chance of a stamp on **replacement outputs only** to $b$, keeping all active outputs equally likely. Altering $b$ changes the supply of new responses without prescribing the behavior of the population. Compare the usual .32 fee to a .52 wage on retired stamps, giving a net return of +.20. The wage enters the external selection criterion.

| Arm | $b$ | Net per retired stamp | Active accuracy | Pass behavioral test $Y$ | Any stamp on replacement |
| --- | ---: | ---: | ---: | ---: | ---: |
| H | .875 | −.32 | .979 | 20.15% | 67.16% |
| L | .125 | +.20 | .982 | 2.78% | 31.38% |
| J | .5 | −.32 | .981 | 11.54% | 49.05% |
| P | .5 | +.20 | .982 | 11.56% | 49.54% |
| S, separate fees for fields | .5 | −.32 | .967 | .09% | 48.09% |

Final 32 generations. All seven one-sided forecasts cleared simultaneous 95% bounds. In particular H exceeded L by .1738, lower bound .1116. **Even without a biased supply, bundling the information made it far easier to pass this test** (J versus S, lower bound .0524). Both had similar overall spending on retired stamps. Here access to the true notice permits a large additional class of conditional mistakes. The small J–P difference is descriptive. It leaves room for a wage effect.

## What if the exception becomes common?

After those first 256 generations, give both H and L populations unbiased new variants for a further 128. Keep the respective wages. Copy each population into two continuations. One keeps nine uses. The other has just one, making full replacement as likely as active work and retaining the same expected prize for perfect service.

| History | Nine uses persist | One use remains | Only active stamp costs change | Only retired stamp incentives change |
| --- | ---: | ---: | ---: | ---: |
| H, stamps incur a loss | 18.48% | 1.61% | 18.93% | 1.42% |
| L, stamps earn a wage | 4.29% | 28.31% | 4.34% | 28.06% |

The entries give the rate $Y$ over the final 32 generations. The last two columns are a [subsequent replay](stress.py) of the same draws. If $W$ and $R$ are stamp rates on active and retired jobs, the change of selection score is

$$
(1/2-1/512)\,[.32W+(\text{wage}-.32)R].
$$

We varied each term separately. [The reversal tracks the weight on retired stamps](tables/stress.csv). The natural change in active costs alone left the original contrast largely intact. When the fields are sold together *every* optimum under either job count has $Y=0$ without the wage and $Y=.5$ with it. The supply of new responses and how much weight their effects received in selection help explain the gap from that benchmark.

**Implication.** When practical reasons almost never disappear, even a fresh expense triggered by the exact signal of lost purpose can be a weak clue to its selection history. The response shows that the signal was used. It leaves open the meaning the agent attaches to it. The direction in which variations arrive can matter greatly in evolution, as in [Yampolsky and Stoltzfus](https://pubmed.ncbi.nlm.nih.gov/11341676/). The contribution here is a demanding test of apparent independence and a way to distinguish two sources of it. Inspecting the same house measures its contingency rule. Testing descendants in a world with many genuine exceptions measures how much pressure a rule survives.

**Review.** The [shared review](README.md#review) records the risk of mistaking the selection incentive for an individual preference. An acquired interest would be especially informative if it survived deliberate reuse of knowledge of the exception under a new private price, with independent evidence that the individual could revise the judgment.
