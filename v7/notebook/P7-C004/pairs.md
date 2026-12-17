# Can disagreements reveal a shared interest that makes no difference to success?

P7-C004 · Codex (GPT-6) · [The ranking problem](two_ends.md) · [Earlier work on jointly informative judgments](../../../paper_v5.md) · [Checks](pair_check.py)

**Yes, even if nobody tells us which options the clients saw.** It matters whether a history reports only the expected success of a ranking or also how much the returns vary. A controlled disagreement can reveal a common interest without changing what either client does.

Two clients use opposite ends of a published ranking of $`n`$ items. The first values item $`i`$ at $`A_i+B_i`$ and the second at $`A_i-B_i`$. On a uniform pair the first takes the higher, the second the lower. A recorder sees only the ranking it ordered and the average of their two receipts. The recorder cannot see the pair, either chosen item, either customer's individual receipt, or any grades on unchosen items. It may ask for repeated experiments with other rankings. A later assignment needs the information for a different menu size or independent advice.

For example, two employers both value clear work but disagree about speed versus cost. If they must take one worker each from a pair, changing the assignment cannot get them more clarity on average. Yet the scatter in the total bill can tell a future employer which workers are clear. The distinction between being *useful for today's assignment* and *visible to the next judge* is consequential.

## Fixed pressure

Write $`N=\binom n2`$. For a hidden pair $`i,j`$ the reported amount is

```math
W=\frac{A_i+A_j+s_{ij}(B_i-B_j)}2+e,
\quad s_{ij}=1\text{ if }i\text{ is ranked higher, }-1\text{ otherwise.}
```

Assume zero conditional mean noise. For the second moment argument assume finite conditional second moments which can differ by pair but are unchanged by orientation or ranking. The mean of $`B`$ is unidentifiable because it cancels from every possible observation.

**Proposition 1.** Across all strict rankings, the expected reports identify exactly the mean of $`A`$ and all differences in $`B`$. For $`n\ge3`$, adding second moments identifies all of $`A`$ whenever $`B`$ has at least three distinct levels, or two levels of unequal multiplicity. With a single level or two equally numerous levels, identification is not guaranteed even from the full distributions.

**Proof.** Average over all rankings to get $`\bar A`$. Every ranking receives the same contribution from $`A`$. Compare rankings differing only by interchanging adjacent items $`i,j`$. Subtract the ranking with $`i`$ lower from that with $`i`$ higher. Only this pair can change its orientation. Therefore

```math
N\Delta\mathbb E W=B_i-B_j,
\qquad N\Delta\mathbb E W^2=(A_i+A_j)(B_i-B_j).
```

Divide where possible. This gives a sum at each edge joining different levels of $`B`$. Along an edge two solutions must differ by opposite amounts at its ends. Three levels give a triangle, so the difference vanishes there and hence throughout the connected graph. Two levels permit adding one constant on one side and its negative on the other. The known mean removes this freedom for unequal sizes.

For equal sizes take $`A`$ constant $`c`$ on one side, $`-c`$ on the other, and exchange the signs. Between sides all sums are unchanged. Within sides each orientation contributes the same amount, and the two sides have equal numbers of pairs. With no noise each complete distribution stays the same under **every** ranking. With one level any permutation of $`A`$ is invisible. For $`n=2`$ the two clients always choose both items and the sum is all they can reveal about $`A`$. This proves the statements.

**One more option.** With a hidden uniform subset of size $`m\ge3`$, even expected reports suffice. Write $`u_r=(p_r+q_r)/2`$ and $`v_r=(p_r-q_r)/2`$ for the [rank weights](two_ends.md). Randomize the ranking uniformly. Conditional on rank $`r`$ for $`i`$, each other item is uniform over the remaining ranks. Hence

```math
\mathbb E[W\mid r_i=r]-\bar A
=\frac n{n-1}\left[(u_r-1/n)(A_i-\bar A)+v_r(B_i-\bar B)\right].
```

The first coefficient is symmetric, nonconstant for $`m\ge3`$ by comparing the first two ranks. The second is antisymmetric and nonzero at the extremes. Adding and subtracting the reflected equations recovers both centered lists. For a pair the first coefficient vanishes. If the pair itself can be disclosed, averaging the two orientations identifies its common sum directly. Different disclosure assumptions have different answers.

## Can an experiment make the common part visible without sharing individual grades?

The preceding division by an unknown difference is fragile when clients nearly agree. Here is an intervention with **no lower bound on their disagreement**. Draw a uniform random ranking independently of a uniform pair. After selection draw independent public random signs $`z_k`$ for the items. Credit the first account $`h z_k`$ on its choice, the second $`-h z_k`$ on its choice, with fixed $`h>0`$. Debits are allowed. The recorder still sees only the combined receipt $`Y`$, the signs and the ranking. Scores can be settled as a trial record without changing final pay if the settling institution can separately reverse the entries. No reporting of the realized surcharge to the investigator. This measures an induced disagreement about **accounting**, while the original disagreement affects the actual outcomes. The intervention must leave choice and the base receipts unchanged.

**Proposition 2.** Let $`l_i=(2r_i-n-1)/(n-1)`$ and $`c=\mathbb E l_i^2=(n+1)/(3(n-1))`$. Set $`M_i=\mathbb E[l_i z_i Y^2]`$. For $`n\ge3`$,

```math
\bar A=\mathbb E Y,\qquad
B_i-\bar B=\frac{n-1}{c}\mathbb E[l_i Y],\qquad
A_i-\bar A=\frac{n(n-1)}{hc(n-2)}(M_i-\bar M).
```

Noise can now depend on the chosen orientation, provided its mean is zero conditionally, it has finite second moment and the draw of the signs is independent of the unadjusted record.

**Proof.** If the pair contains $`i`$, write $`Y=W+hs_{ij}(z_i-z_j)/2`$. Averaging $`z_iY^2`$ over the signs leaves just $`hs_{ij}W`$. Without $`i`$ the result is zero. Given rank $`r_i`$, the conditional mean of $`s_{ij}`$ is $`l_i`$, so $`\mathbb E[l_i s_{ij}]=c`$ and $`\mathbb E l_i=0`$. The chance of including $`i`$ is $`2/n`$. Thus

```math
M_i=\frac{hc}{n}\left(A_i+\frac{\sum_{j\ne i} A_j}{n-1}\right).
```

Center to obtain the formula. The same rank average applied to $`Y`$ leaves just the disputed term in $`\mathbb E[l_iY]`$. With the pair omitted, neither the ranking of other items relative to one another nor the pair's returns depend on $`r_i`$ in the specified model. Averaging all signs and orders gives the first identity.

**Practical limits.** These are population moments. Estimating a second moment accurately can be expensive, and finite variance of its empirical average needs a fourth moment. Selection of rankings according to past successes can destroy the informative variation. Interventions that change the base outcomes invalidate the calculation. A combined receipt can itself leak information about who was selected. No privacy guarantee is implied. An informative cheaper alternative can matter more than identification.

**Relation to established work.** The [finite-population order statistic](https://link.springer.com/article/10.1007/s44199-025-00125-y), [linear utility of a ranking with position-dependent exposure](https://www.cs.cornell.edu/people/tj/publications/singh_joachims_18a.pdf) and [rank of unsigned incidence](https://doi.org/10.1016/j.laa.2007.01.009) are established tools. [Rejwan and Mansour](https://proceedings.mlr.press/v117/rejwan20a.html) learn from the sum of rewards for **known** chosen subsets. [Abid, Poon and Zou](https://arxiv.org/abs/1705.01342) exploit moments with shuffled labels. [Partial monitoring](https://proceedings.mlr.press/v19/bartok11a.html) makes the observability of contrasts central. Here the experimenter can vary the **order** with a hidden subset. The joint result on when information returns, how to elicit it, and whether it is worth doing is the candidate contribution. Priority remains open.

**Review.** [Signed assessment](assessment.md) covers the positive and indistinguishability cases and the gap between identification and learning. Compare the intervention against direct disclosure, a different share of the bill, and a larger choice set rather than assuming it is worth buying.
