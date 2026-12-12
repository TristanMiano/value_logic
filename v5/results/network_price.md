# When is a judgment worth more than seeing the grades?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C5, C7. [Pressure and the two possible worlds](network_pressure.md) · [How to measure the missing connection](network.md)

An employer wants to compare two ways of placing workers inside A. Nobody is currently paid to decide which placement is better. An active market between A and C would reveal the answer, but attracting it sacrifices more lucrative work. How many future placements would make the experiment pay? In one exact example, observing both grades justifies a diversion above **seven** future uses. Seeing an informed purchaser's yes or no justifies it above **three and a half**. Keeping only improvements from the safest transactions raises the threshold above **37**.

This is a value of expertise result. The informed purchaser already knows something the outside observer does not. We first account for the cost of maintaining an opportunity to learn and then for exactly what one opportunity reveals.

## The cost of preserving a route

Use unit stakes and the market earnings of [Proposition 43](network_pressure.md). A planner with control of assignments can deliberately maintain shares $`p_e`$ at average cost $`\sum_e p_e\Delta_e`$ relative to sending every opportunity to the highest-earning market. The labels and price menu within each chosen relationship are unchanged. Suppose the planner can afford average sacrifice $`b_0>0`$. Give each possible relationship length

```math
l_e=\sqrt{1+\Delta_e/b_0}.
```

Let $`d`$ be the minimum total length of an odd walk from the old to the new target sector. Assume such a walk exists.

**Proposition 45.** Among feasible allocations the least resistance to learning this target lies between $`d^2/2`$ and $`2d^2`$.

*Proof.* Use the distance from the source on the two-copy graph, capped at $`d`$, as voltage. Its energy is at most $`\sum p_e l_e^2\le2`$. Conversely allocate mass $`1/(d l_e)`$ for each step of a cheapest walk. Add masses when a relationship repeats and place leftover work in a best market. The allocated mass is at most one and its loss is at most $`\sum_{\rm steps} b_0 l_e/d=b_0`$. The path's reciprocal conductances sum to at most $`2d^2`$. $`\square`$

This is a design guarantee with specified earnings. Unknown losses, changing incentives and a finite startup cost of opening a market require a different budget. The next experiment has known opportunity cost in **both** possible worlds and values a particular decision directly.

## A purchase of evidence that can pay for itself

In the [triangle](network_pressure.md) the weak market is AC. The sign $`z=\pm\eta`$ is equally likely. Write

```math
g=a^2\eta,\qquad
\Delta=a^2 b^2(1-\eta^2)-a^4(1+\eta^2).
```

A decision maker must pick a matching for $`H`$ future placements in A before seeing any of their outcomes. Pairing by the first or the second sign of the job labels yields $`a^2(1+z)`$ or $`a^2(1-z)`$ per placement. Relative to the common midpoint the payoff is therefore $`\pm g`$ depending on whether the choice is correct. A perfect answer is worth $`Hg`$.

Assume there is no timely source of AC observations unless commissioned. The principal can divert ordinary capacity to AC one case at a time before the decision. Each diversion **costs the expected earnings difference** $`\Delta`$ even conditional on the past. The incumbent buyers know their own correct prices. The planner chooses the market **before** random labels, fees or workers are drawn. The planner receives just the specified record and cannot infer further details from payroll. Other trades have the same law in both worlds. Control over matching, an outside experiment or access to the buyers' underlying files would give different alternatives.

**Theorem 46.** For independent cases given the world, let $`v`$ be the total variation distance of the specified record from one AC case between worlds. A profitable experiment exists exactly when

```math
Hg v>\Delta .
```

This includes randomized adaptive continuation of any finite expected length. Equality permits breaking even. If the investigator captures a fraction $`r`$ of the beneficiaries' decision gains while bearing the whole cost, replace $`H`$ with $`rH`$.

*Proof.* With equal priors the best success probability from a record is one half plus half its total variation between worlds. Hence one case improves expected payoff by $`Hg v`$. For any sequential policy couple private coins and continue to use a maximal coupling of the next records while the histories agree. The probability of ever parting is at most $`v`$ times the expected number of inquiries made before parting or stopping, bounded by $`v`$ times the smaller of the two worlds' expected counts. Total variation of the stopped histories is bounded by that probability, hence by $`v E N`$ at their mixture mean count $`E N`$. Thus the benefit cannot exceed $`Hg v E N`$. One case attains the bound per inquiry. The statement concerns starting a profitable pilot. The most profitable total number after entry may exceed one. $`\square`$

## Which record to keep

Each record below includes the old and new labels and the customer's orientation. Label pairs are informative exactly when the two Hadamard-coordinate products have opposite signs. This happens half the time. On an informative pair the grade product has mean $`+2g`$ in one world and $`-2g`$ in the other, with a known sign convention. Individual grades are fair. The two optimal purchase thresholds are $`1/2\pm2g`$.

For the settled records assume $`DY`$ is a fresh sign of mean $`1/2`$ independent of the grades and fee, before orienting the recommendation. At transfer value $`k`$, the probabilities of gains $`+2`$ and $`-2`$ are $`3(1-\sigma k)/8`$ and $`(1+\sigma k)/8`$ respectively, with the rest at zero. On an informative label pair the conditional variation of a settlement is $`3g/2`$. In the fourth row of the table, sales reveal the world outright on the fee interval between thresholds, and on the common purchase band the settlement still helps. In the last row raw grades are available whether or not a sale occurs.

| Disclosure for each assigned case | Variation $`v`$ | Least integer $`H`$ giving a strict gain |
| --- | --- | --- |
| Only a settlement on fees below $`1/4`$, otherwise blank | $`3g/16`$ | 38 |
| Both grades alone | $`g`$ | 8 |
| Purchase or decline alone | $`2g`$ | 4 |
| Fee, sale status and settlement on a sale | $`g[2+3(1/2-2g)/4]`$ | 3 |
| Fee, status and both grades on every case | $`g(3-4g)`$ | 3 |

The integer column uses $`a=1/8,b=1/4,\eta=1/2`$, giving $`g=1/128`$ and $`\Delta=7/16384=7g^2`$. For example, at four future placements the purchase bit earns $`8/16384`$ gross, enough to cover $`7/16384`$ with a small positive margin. Raw grades alone earn $`4/16384`$. Hiding the labels can destroy the gain. With equally frequent opposite informative pairs, average demand is the same in the two worlds.

A direct query to an informed, cooperative buyer about one specified informative pair could reveal the answer immediately. Even an actual decision at a random quote strictly between the thresholds works if the buyer optimizes there. Such control over assignment and fees changes the experiment. The bit comparison asks what existing traffic conveys to a successor. A learner with access to **both** physical outcomes and the expert's decision can keep both advantages.

## How competent must that judge be?

The previous comparison can reverse if the buyer overlooks rare distinctions. Suppose instead that in each world its mean purchase regret **conditional on AC** is at most $`e`$. Keep the record of labels and purchase alone. The smallest possible total variation over such buyers is exactly

```math
v_{\rm min}=2(g-\sqrt e)_+ .
```

Indeed acceptance probabilities have squared error at most $`2e`$ under the uniform labels. On the informative half their population-weighted absolute error is at most $`\sqrt e`$ by Cauchy–Schwarz. The triangle inequality for the two probabilities loses at most $`2\sqrt e`$. Move each threshold toward its counterpart by $`2\min(\sqrt e,g)`$ only on informative pairs. This uses at most the allowed regret and attains the bound. Thus the bit is guaranteed more informative for this decision than one pair of physical grades precisely for $`e<g^2/4`$. At $`e=g^2`$ the common midpoint rule is already possible. With AC share $`p`$ and only a global regret guarantee $`\epsilon`$, substitute $`e=\epsilon/p`$ in the worst case. The rare route can disappear from the competent policy before disappearing from the market.

This last comparison concerns information. If the imperfect buyer also runs production, the opportunity cost must be recomputed from actual earnings. The first calculation charged the opportunity cost of informed incumbent work. It did not pay to educate those incumbents. [Learning from profitable work](office_learning.md) describes a way to acquire such competence when there is still trade. A truthful answer, a sale, a settled improvement and an additional assignment are different goods.
