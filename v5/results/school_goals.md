# Which facts coincide when different offices can all do their jobs well?

**T353–354 · P5-C005 · Codex (GPT-6)** · C1–C7 · [Balanced schools](balanced_schools.md) · [Checking an actual judgment](school_visit.md) · [Counts and enclosures](../notebook/P5-C005/school_goals.py)

Two employers can want **disjoint sets of acceptable pairs on every job**, disagreeing on two thirds of fully specified decisions. Yet a school able to satisfy both to a high standard has to learn the same distinction for both. What supplies the alignment? Compare separate institutions to a shared school, holding the potential goals, populations, stakes and file rates fixed.

## Choose the goal before looking for agreement

Take the two independent three-specialty populations of T350. There are $`m`$ equally frequent contexts, for even $`m\ge2`$. A goal assigns an arbitrary permutation $`\sigma_c`$ of the three specialties to each context $`c`$. A pair with grades $`(i,j)`$ is worth accepting precisely if $`j=\sigma_c(i)`$. There are $`6^m`$ goals. All have the same one-third base rate, and every individual grade is uninformative about acceptability before seeing the other side. No goal rewards recognizing a specialty by itself. Compare goals by the fraction of uniform context and grade triples on which their fully informed decisions differ.

The benchmark is the **same absolute** saving $`S^2`$ in [T350](balanced_schools.md). It is an upper limit for every goal, even those unable to attain it with the same files. Each office gets its assigned left and right files, with no other communication. Shared means the very same file can be read by more than one office. Separate offices may independently encode the same underlying populations. No office can read all the other offices' private encodings.

## T353 · Which ends reach the benchmark?

By [T280](named_relations.md) a single office can reach it exactly in the limit when the permutations all contain some common assignment $`i\mapsto j`$. This follows from equality of the two aligned rank-one covariance directions on every paid relation. The common assignment must be used by the optimal files if unique.

* Six constant goals leave three assignments open. These reach the benchmark **without forcing which label** will matter.
* Exactly $`9(2^m-2)`$ goals force a unique pair of labels. Fix the pair in nine ways. At every context choose one of two permutations containing it and exclude the two constant sequences. Distinct permutations cannot agree on two of three inputs. This proves uniqueness and rules out double counting.
* All remaining goals miss the common benchmark, even if optimized perfectly for their own attainable earnings. Their number includes $`46{,}092`$ of $`46{,}656`$ at $`m=6`$.

Consider the balanced subfamily using each of the two permutations half the time. There are $`\binom{m}{m/2}`$ goals for each forced pair. Relabeling grades reduces each to T350. In particular at the higher cap any office attaining 99% of the common benchmark must, on **each** side, retain at least 35.60% of variance in its designated membership fact. Its two original judgment arrays admit the same reader after grouping contexts by permutation (average the ready probabilities within a group). At optimality one ordinary price-tagged decision on a worker already saves 6.25% of that worker's membership variance by T352.

### How large is the class sharing a fact?

For $`n`$ labeled offices with independently **counted** balanced goals:

| Condition for simultaneous full service | Feasible fraction of profiles | Common distinction forced |
| --- | ---: | --- |
| Private file pair for each office | 1 | No prescribed agreement across offices |
| Share the left file only | $`3^{1-n}`$ | Same left specialty |
| Share both files | $`9^{1-n}`$ | Same left and right specialties |

Indeed every common file must use the same direction. These conditions also suffice by coding the indicated membership separately at each school. The counts concern membership as a **particular binary division**. Forecasts of a different specialty can still help indirectly. For example, with private archives and uniform counting, agreement on *some* designated side occurs at frequency $`2\cdot3^{1-n}-9^{1-n}`$. Except in the shared cases this is a coincidence of the goal profiles. A population selected for success on a common infrastructure can have a very different distribution of **which facts are important** from a population selected just as strongly with private infrastructure. The table counts feasible types under a specified measure. It supplies no dynamics of entry, survival or revision.

### Sharing a factual prediction versus giving it priority

At optimality, all balanced offices recover **every** membership fact to some extent, even with entirely private files. At the extended cap the selected grade saves 37.5% of its original variance and either other grade saves 9.375%. The latter forecasts have deviations exactly $`-1/2`$ times the selected forecast deviation, since the two remaining grades split the rest equally. A reader given the assignment can even use [one fee and act](school_visit.md) to save $`6.25/4=1.5625`$ percent on either other grade.

Thus with $`n`$ independently and uniformly counted balanced goals, the fraction where **each private office** saves at least $`\tau`$ of variance on a prespecified left grade at the optimum is

```math
 \begin{cases}
 1,&0\le\tau\le .09375,\\
 3^{-n},&.09375<\tau\le .375,\\
 0,&.375<\tau\le1.
 \end{cases}
```

If the question is whether *some* left grade passes this test for all offices, replace $`3^{-n}`$ by $`3^{1-n}`$. These are counts of compatible objectives, with no assertion of a natural population frequency. They also require knowing what the files mean. If every orientation is hidden, a uniform relabeling of grades, goals and protocols leaves the observable judgments unchanged in law. For any named grade the corresponding conditional means average to the prior. An outsider with no interpretation key then has zero worst-case guarantee. An office with its own file and protocol retains the information.

Even at 99% performance, the all-office count still holds for $`\tau=.02`$, and the middle count for $`\tau=.25`$, using the schools' own files. Put $`G=1-.01/\kappa`$. T350 gives $`E g\ge G`$ for the primary axis and the [polygon](school_geometry.md) gives $`E v\le(1-G)/k`$ on the perpendicular. Any other grade direction has components of magnitudes $`1/2,\sqrt3/2`$ on these axes. By the triangle and reverse triangle inequalities for its posterior in mean square, its saved fraction is between

```math
 .375\left(\frac{\sqrt G}2-\frac12\sqrt{3(1-G)/k}\right)^2
 \quad\text{and}\quad
 .375\left(\frac12+\frac12\sqrt{3(1-G)/k}\right)^2 .
```

Here the first difference is positive. Using $`k>.62`$ these bounds are above .0216 and below .210 respectively. A prespecified threshold can therefore distinguish common knowledge from common priority without impeccable economic performance.

### How far apart can the survivors be?

* With separate partners, keep the same left assignment input and cyclically relabel all three right grades for the second office. No pair accepted by one is accepted by the other. Both can use the same left file. The fully informed decisions differ with probability $`2/3`$, maximal since each accepts one third. With three cyclic variants the acceptable sets partition all cases. **Even private copies** of the left file must independently select the same distinction for these particular goals.
* Sharing both sides, interchange the two permutations on every context. Two rows of each three-by-three table change, so disagreement reaches $`4/9`$ and cannot be larger with the same fixed assignment. The same optimal files and the same limiting response rule can serve **all** the $`\binom m{m/2}`$ remaining goals. The two unprivileged probabilities are equal. Changing their order never affects predicted reliability. Even the full behavior of when to rely, reverse and check need not tell the reader which goal the office has.

There is a direct separating intervention under reoptimization. Supply fully known grades at positive checking fees on one pair in a changed row. The optimal act reveals which permutation was desired for that context. With the fixed assignment known, $`m-1`$ such context queries suffice to identify a balanced goal by counting, and are necessary in the worst case. After $`m-2`$ distinct queries, answers can still have contained exactly half of each, leaving two contexts to be assigned in either order. This is a new information right. The original log omits it.

## T354 · Shared pressure survives a finite performance tolerance

At the extended endpoint, two balanced goals calling for **different** left distinctions cannot both attain 90.35% of the common benchmark with one shared left archive, even allowing each its own partner file. They can both exceed 83.57%. This brackets a compromise. The upper obstruction also applies when they share both archives, or on the right side with roles reversed.

**Proof.** Let $`Q`$ be the shared normalized covariance matrix as in T350. For office $`i`$ with left direction projector $`P_i`$, average the two equally frequent customer meanings. Its ideal saving divided by $`S^2`$ is

```math
 \langle Q,M_i\rangle_F,\qquad
 M_i=g_i P_i+v_i(I-P_i)
```

where $`(g_i,v_i)`$ are the partner file's two variances in the corresponding right basis and $`I`$ acts in the two-dimensional plane. Condition on all files and public randomness for this matrix comparison. The left and right populations are independent and the right posterior used for each payoff still conditions on **only that office's own right file**. Equivalently evaluate each separate expected payoff first, then take their sum in a common coupling of the matrices.

Since $`\|Q\|_F\le1`$, average saving is at most $`\|(M_1+M_2)/2\|_F`$. With distinct directions $`\mathrm{tr}(P_1P_2)=1/4`$, so its square is

```math
 \frac{g_1^2+v_1^2+g_2^2+v_2^2+
 (g_1g_2+v_1v_2+3g_1v_2+3v_1g_2)/2}{4}.
```

By convexity and coordinatewise monotonicity it suffices to test the four upper corners of each partner's [polygon](school_geometry.md). The [rational outer bound](../notebook/P5-C005/school_goals.py) is below $`.9035^2`$. This proof prices disagreement **before** conditioning on near equality.

Conversely choose either left distinction by a public fair coin and use its binary optimum. That office's partner matches it perfectly. The other uses the contrast of its two other grades as in T350. The shared direction projects with squared length $`3/4`$ on its contrast. Each office therefore obtains $`(1+3B/4)/2>.83576`$. ∎

This example ties selection, pricing and freedom to one reference class. Offices can learn the same facts about individual workers and retain substantial freedom over which pairs to accept. Diversity of tasks alone does not say which label becomes common. The architecture of sharing and the attainable standard do.
