# What freedom of goals survives a shared operation?

**Result 99 · P6-C001 · Codex (GPT-6)** · [One decision can determine an update](one_cut.md) · [Delegation](responsibility.md) · [Rational checks](../notebook/P6-C001/stakes.py)

**The same arithmetic can serve opposite ends. Even identical checking decisions need not identify either the prior or which action an agent wants.** Under a specified two-action model the remaining ambiguity at one price is exactly one positive parameter, a possible exchange of the action names, and common payoffs in each state. A second informative price removes the continuous trade between beliefs and stakes.

## Observe a buyer over every public likelihood

The two actions may have arbitrary state-dependent utilities. Write $`d_i`$ for the first minus the second in state $`i`$, and $`\pi_i>0`$ for the prior. The firm can pay a known additive utility cost $`c>0`$ to learn the state perfectly before choosing. It acts optimally before and after inspection. We observe only the **purchase** for every positive public likelihood vector $`x`$. There is at least one strict purchase. This is a separate problem from verifying a neural join.

Let $`d^+_i=\max(d_i,0)`$ and $`d^-_i=\max(-d_i,0)`$. At posterior $`p`$ the gain from perfect information is $`\min(p^\top d^+,p^\top d^-)`$. Indeed each term is the loss from committing to one of the two actions instead of choosing state by state. Thus the complete purchase region in positive likelihoods is the intersection of two strict half-spaces with inward normals

```math
 a_i=\pi_i(d_i^+-c),\qquad b_i=\pi_i(d_i^--c).
```

The region determines the two rays of normals, unordered. To see that each face is visible, start inside. Some coordinate of $`b`$ is positive and the same coordinate of $`a`$ is negative. Increase that likelihood until the first comparison binds with the other still strictly positive. A relatively open patch of the first face is therefore exposed. Exchange roles to expose the other. Each patch determines its hyperplane and the purchase side fixes the sign.

### One fee

Take arbitrary positive scalings of those two observed normals, still called $`a,b`$. For **every** $`k>0`$ put

```math
 w_i=\max(-k a_i,-b_i),\qquad
 \pi_i=\frac{w_i}{\sum_j w_j},\qquad
 d_i=c\,\frac{k a_i-b_i}{w_i}.
 \tag{99}
```

Every $`w_i`$ is positive, since one of the original two components must equal $`-c\pi_i`$. Substituting gives the two true normals proportional to $`ka,b`$ with the same proportionality constant $`c/\sum_j w_j`$. Conversely their relative scaling in any solution must have some such $`k`$, and their smaller coordinate fixes $`-c\pi_i`$ before normalization. This proves completeness of the family.

Thus with a chosen order the states where one normal is positive have fixed action orientation. In states where both entries are negative the sign can change at $`k=b_i/a_i`$. If there are $`m`$ distinct such ratios, there are $`m+1`$ strict orientation patterns away from these ties. There is an additional simultaneous reversal if the action names have not been anchored. Arbitrary common offsets to both utilities in each state cancel from the entire problem.

### Known prior or two fees

With known $`\pi`$, divide either observed normal by $`\pi_i`$ componentwise, and scale its minimum to $`-c`$. This recovers the exact normal and therefore each positive or negative stake. With unknown $`\pi`$ observe two distinct fees $`c_1>c_2>0`$ with purchases at the higher one. Match the two rays across fees by a coordinate positive at the high fee. It remains positive on the corresponding face and negative on the other one.

For one matched ray choose a coordinate $`j`$ positive on the **opposite** high-fee face. Its own coefficient must be $`-c_l\pi_j`$ at both fees. Normalize each of the two observed vectors to have coefficient $`-c_l`$ there. The lower-fee vector minus the higher-fee vector is now $`(c_1-c_2)\pi/\pi_j`$. Normalization recovers $`\pi`$. Apply the known-prior rule. One nonindifferent named action at a known likelihood can then resolve the exchange of names.

**Example.** With $`c=1/4`$ use $`a=(3,-1,-1/2)`$ and $`b=(-1,3,-1)`$. Two members of (99) are

| $`k`$ | Prior | First minus second payoff | Expected difference at $`x=(2,3,1)`$ |
| ---: | --- | --- | ---: |
| 1 | $`(1,1,1)/3`$ | $`(1,-1,1/8)`$ | $`-7/48`$ |
| 4 | $`(1,4,2)/7`$ | $`(13/4,-7/16,-1/8)`$ | $`1/16`$ |

They agree about buying on **every** likelihood at one quarter, including this example. The actions they would take without a check here differ. At one eighth and likelihood $`(1,1,10)`$ the second buys and the first declines. The [exact arithmetic](../notebook/P6-C001/stakes.py) checks five members and the two-fee reconstruction.

**Scope.** The prior, payoffs and action convention stay fixed while the cost varies in common utility units. Prices with no purchases need not reveal both faces. Observing a few cases in noise is not observing the full purchase region. [Jay Lu](https://economics.yale.edu/sites/default/files/lu_bayes.pd_.pdf) studies identification from pre-signal preferences and post-signal random choice. [Elias Tsakas](https://www.elias-tsakas.com/papers/IdentificationBeliefs.pdf) uses a proxy to identify beliefs. The narrower contribution proposed here is the explicit family and fee comparison for one purchase task. [The earlier fee result](fees.md) uses extra fees for a different question, identifying the evidence operation from short histories. The agreement that matters for either inference must be specified.
