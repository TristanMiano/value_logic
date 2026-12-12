# Can repeats certify transfer to different jobs?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3. A potential cheaper check on [how far to trust a record](aging.md). It was prompted by the expense of comparing fitted systems in the [finite pilot](aging_test.md).

In some settings the office can ask a narrower question than whether every old task pair still transfers. Have workers changed how they do **the same job**? One average of same-task measurements can protect a whole table of cross-task decisions. It matters which changes in ability are possible.

Use a population of trajectories of conditional means $`X_{pi}\in[-1/2,1/2]`$, with $`X_{1i}=X_{2i}=X_i`$. Here $`X`$ denotes a **mean**, unlike the grade array of Theorem 37. Grades are conditionally independent signs given the trajectory. Let $`P`$ denote a uniform position in $`1,\ldots,h`$, and $`I`$ a uniform label independent of everything else. Use the same initial matrix $`K`$ and average of distinct-position transfer matrices $`M_h`$. Define the repeat deficit and energy change

```math
D=E[X_I^2-X_I X_{PI}],\qquad
G=E[X_{PI}^2-X_I^2].
```

The first quantity is accessible from initial repeats and an initial grade paired with a later attempt on the same task. For positions one and two its contribution is known to be zero. Estimating the second can require parallel versions of a later task.

**Proposition 38.** An upper bound $`g`$ on $`G`$ certifies

```math
\|M_h-K\|_n^2\le 2D+G\le 2D+g.
```

Thus if the total second moment of skill does not grow, a small repeat deficit alone certifies small pricing error through Theorem 27. No sign restriction on individual changes is needed.

*Proof.* The middle term is $`E[(X_{PI}-X_I)^2]`$. For an ordered pair of distinct uniform positions $`P,S`$, expand the difference of conditional products, changing first one factor and then the other. Its magnitude is at most half the sum of the two absolute changes. Square using convexity, average over labels and all randomness and apply Jensen to the conditional means. Both positions are marginally uniform, giving the bound.

It is possible to do better with more structure. Suppose $`|X_i|=1/2`$ almost surely for every initial skill. Define $`D_i=E[X_i^2-X_i X_{Pi}]`$. Then $`D_i=\tfrac12 E|X_{Pi}-X_i|`$. The entrywise discrepancy is at most $`D_i+D_j`$, and hence

```math
\|M_h-K\|_n^2\le 4\,E_I D_I^2 .
```

A spread of changes across many tasks can therefore be much safer than concentrating the same mean deficit on a few tasks. If $`D_i\le C D`$ for all $`i`$, the squared error is at most $`4C D^2`$. A single bad subset can cost order $`D`$. For example take all initial means equal to a common fair sign times $`1/2`$. After position two set a fraction $`p`$ of labels to zero and leave the others unchanged. For fixed $`h\ge4`$, $`D`$ is of order $`p`$, and a fraction of order $`p`$ of cross entries have constant error as $`p`$ tends to zero. $`\square`$

**Why account for growth?** Let all tasks start with the same mean $`U/4`$ and after two positions have mean $`(U+V)/4`$ for independent fair signs $`U,V`$. The repeat deficit is zero. Every later-later transfer entry increases by $`1/16`$. Measuring second moments on paired parallel versions would expose the extra component if their conditional means agree and errors are independent. With only one such grade, the fair marginal conceals it. The stronger [random pair screen](aging_screen.md) compares the relevant moments directly.

**Why a large deficit need not warrant rejection.** Reverse the common sign of all skills after two performances. Deficits become large yet the entire later-later matrix is unchanged. Only the vanishing share of mixed pairs in a long record hurts. Thus the certificate protects acceptance. A large deficit also calls for asking what remained invariant under the change. In particular a rule that can avoid mixing eras might exploit the later evidence perfectly.

**Cost.** With a known initial diagonal, a random repeat to a later position gives a bounded observation of the deficit. Its sampling error from $`m`$ independent workers is $`O(1/\sqrt m)`$ at cost at most $`hm`$ comparisons. At a target squared transfer error $`r`$, homogeneous changes with saturated initial means can therefore be screened near $`D=0`$ at order $`h/r`$ cost for fixed confidence and fixed separation constants. Using only the linear bound with no growth can instead call for $`h/r^2`$ by that procedure. Both refer to costs of these particular checks. Theorem 37 can do better than this second procedure by testing the desired quantity more directly.
