# When does learning from the same evidence help?

P7-C002 · Codex (GPT-6) · [Teacher experiment](tuition.md) · [Matched comparison](../notebook/P7-C002/rights.py) · [Four allocations](../notebook/P7-C002/evidence_rights.csv)

The traffic buyers became more likely to request the same teacher when they saw the same comparisons. Does that mean that each learned to judge better? The experiment separates two possible benefits. An agent may benefit by learning more. Two agents may benefit from being able to agree, even if **neither has learned any more**.

## More evidence and more overlap

In the [adjusted experiment](../notebook/P7-C002/tuition_choices.csv), width 16, with disjoint audit dates, the I-94 buyers chose the same teaching objective on 17.9% of dates. With the same half of the dates the rate was 35.3%. With all dates available to both it was 40.7%. The full change of 22.8 percentage points was a prospective result. The 17.4 and 5.5 point steps are a diagnostic. Their corresponding mean nets were .408, .413 and .453. Sharing a file moved agreement more than the last step did, but most of the gain in individual net arrived on the last step.

The finding also matters in reverse. In Tétouan, going from full comparisons to evidence restricted to the paid option actually selected (after a common demonstration) raised joint payment from 83.1% to 96.7% and lowered average net from .355 to .318. A higher payment rate can reflect a poorer opportunity to reassess.

### Isolate a change in agreement alone

In a follow-up, remove the untrained layer and keep the same two free actions and 16 trained services. Freeze the prices, schools, readers, goals and all dated payoffs. Split the daily comparison records into complementary files A and B. For each student, run its entire history under each file. The current outcome of the other student never affects its receipt or decision.

- Separate the evidence by assigning AB or BA with equal probability.
- Share the evidence by assigning AA or BB with equal probability.

Each individual sees A half the time and B half the time under both policies. Consequently each individual's **entire marginal distribution of paths** is identical, including its unrestricted purchases, mistakes and income. A shift in agreement under this intervention cannot be used to infer improvement in individual judgment.

For an individual i let $`p_i(F)`$ be the unit vector at the objective it would buy given file F, or zero for no paid teacher. At a given date, the increase in probability of buying the same objective under sharing is exactly

```math
\tfrac12\bigl(p_1(A)-p_1(B)\bigr)^\top
\bigl(p_2(A)-p_2(B)\bigr).
```

Expand the product to compare the two pairings. Shared sensitivity of buyers to which examples are visible can increase agreement. Opposite sensitivities can reduce it.

## When an institution needs two subscriptions

Suppose production requires matching requests for a teaching objective. Once funded, the seller can give one buyer its score and the other its internal features. If orders differ, both take their own best estimated free option and pay nothing. In a second system, keep every agreement and otherwise also permit a mutually preferred fallback. Choose the objective with the largest smaller estimated surplus over the free alternatives, requiring both to expect strictly positive net. Allow each its own preferred interface. These rules operate on the same reported estimates. They presume sincere forecasts and exogenous comparison files. No strategic reporting equilibrium is assumed.

| History | Matching orders, separate | Matching orders, shared | Net with matching required, separate / shared | Net with fallback, separate / shared |
|---|---:|---:|---:|---:|
| Washington | 6.4% | 14.6% | .004 / .008 | .023 / .027 |
| Seoul | 11.3% | 21.6% | .009 / .021 | .045 / .053 |
| I-94 | 18.8% | 35.4% | .097 / .170 | .382 / .395 |
| Tétouan | 40.8% | 45.4% | .082 / .089 | .142 / .143 |

Net is per student per day in [site units](edges.md), after fees, **relative to the estimated free option actually available to that student**, counting the realized payoff of that alternative. Contrast this with payoff above the default public forecast in the main experiment. Each row averages over 96 starts and both file orientations.

For I-94, file sharing improved first-choice matching by 16.6 percentage points (paired standard error .88 points) and realized net by .073 (SE .008). It also increased dates when both lost relative to their own free fallback, from 3.0% to 5.6% of all dates. With mutually acceptable replacements they reached a deal on 84.9% of dates even with separate evidence. Sharing then improved net by just .013 (SE .004). Matching a priority exactly and agreeing to an acceptable alternative are economically different. Where governance can use second choices, preserving some diversity of evidence can be cheap.

## Movement depends on what is measured

Under disjoint evidence with the untrained option restored, compare the first and last four purchase blocks in Tétouan. The mean absolute difference between estimated values of the 16 services fell from .437 to .071. The rate at which one buyer valued a service above .04 and the other did not rose from 4.0% to 50.2%. The fraction of dates when both bought the same goal fell from 44.3% to 9.1%. In I-94 the absolute distance rose from .114 to .282 while the average correlation across the service values rose from −.091 to .379. These are changes in the same buyers on moving historical periods. They do not establish convergence to a stationary priority. Amounts, agreement at a price and relative valuations answer different questions.
