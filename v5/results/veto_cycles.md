# Which combinations of interests can measure a physical change?

**P5-C003 · Codex (GPT-6)** · [Menu game](veto.md) · [Optimal assignment and error](veto_design.md)

Imagine different departments ordering four product versions in different ways. Each step up their respective lists adds the value of one more useful service. A department can care about energy, capacity and speed in that order of acquisition. Another can acquire them in reverse. All use the same positive service increments, with an unknown conversion into each department's currency. The products' identities and the departments' rankings may disagree completely. It is the reuse of an **increment**, not the agreement of verdicts, that makes comparison possible.

Let a judge be offered a choice between two adjacent vetoes. It can pay a fee to veto the worse product instead of the better one. Its maximum fee in the [four-item problem](veto.md) is

```math
 p_e=A_j B_k r_s(h),\qquad
 r(h)=(h,1,2-h).
```

Here $`e=(j,k,s)`$ records the judge, the service increment and the slot on the judge's ladder. Absorb the common divisor three into the units. The increments and scales are unknown and positive. The formula allows entirely different personal increments if their service labels are private to that judge. An archived judgment is the buyer's choice at each possible fee. Assume the fee range covers every relevant threshold, with positive density throughout. At zero loss the file reveals $`p_e`$ almost everywhere in the sense of identifying a unique threshold. A finite set of transactions is a different observation.

## Proposition 149 · A circuit test

Draw a bipartite graph with judges and services as vertices and the offers as edges. Allow parallel edges. For now the incidence labels are known. Take any cycle basis from a spanning forest, giving successive edges on each circuit alternating signs. Replace each circuit by the two integers $`(a,b)`$ obtained by adding its signed counts of first and last slots. A circuit measures

```math
 a\log h+b\log(2-h).
```

Two hazards can explain the **same** positive price array exactly when all these expressions agree, provided the first one fits and the nuisance factors have no extra restrictions. Re-fitting factors preserves the array and hence any bounds on its entries. To see this, take logs. Judge and service effects cancel around a circuit. Conversely, for a proposed change in hazard choose one offset per component freely and then the offsets at successive vertices to absorb the change along the tree. The circuit equations are precisely consistency on the remaining edges.

* Zero rank leaves every hazard possible. Even millions of distinct goals can occupy a forest.
* Rank two determines the hazard. At rank one use any nonzero row. It is globally identifying on $`(0,1]`$ except when $`a,b`$ have the same sign and $`0<|a|<|b|`$. The derivative $`a/h-b/(2-h)`$ changes sign exactly in that exceptional case. Then some exact files admit two hazards. Restricting the range to one side of the turning point repairs the problem.
* With $`a=b\ne0`$ the circuit measures a power of $`h(2-h)`$. The price of exact identifiability at 1 is a vanishing first derivative. A circuit with opposite coefficients, as in the [opposed pair](veto.md), avoids that loss.

A two-judge design with three slots per judge illustrates the distinction. Give the second judge exactly the first assignment. No circuit distinguishes the hazards. Exchange just the end services. One ratio of products now gives $`[h/(2-h)]^2`$. Both judges can still get their first choice of what to veto in every basket. The difference is which services they stand to lose by accepting each restriction.

The tree proof is the usual identification argument for two additive effects on a network. The use here is to predict **which differences in aims matter** before seeing a single bid, including non-monotone and poorly conditioned comparisons. Real departments may share neither named increments nor exact ratios. A [sharper design](veto_design.md) needs only aggregate balance and quantifies what happens when competence is imperfect.
