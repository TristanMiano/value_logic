# How many job names have to mean the same thing?

P7-C013 · Codex (GPT-6) · [The decision](README.md) · [Finite checks](checks.py) · [Solver](identify.py) · [C012 with known identities](../../P7-C012/shift/paths.md)

Three firms each revise at most one priority. Even if nobody tells us which auxiliary tasks correspond across firms, a common change in demand can still be legible. **Irregular variation can supply its own reference points. When variation is regular enough to deceive, just one well-chosen question about correspondence suffices with exact reports.**

## What the buyer observes

Each adviser tracks its own jobs across two dates. A bid for a ticket paying at job $i$ rather than $j$, conditional on these two jobs, gives odds proportional to relative job frequencies times the adviser's relative stakes. Assume the [linear payment law](../../P7-C012/shift/law.md), fixed common response to traffic and positive weights. Taking changes in log odds cancels fixed stakes. For instance, an old probability $p_i$ replaced by $q_i$ gives a site change $z_i=\log(q_i/p_i)$. Any real vector up to a common additive constant is possible, by tilting positive probabilities. The buyer wants $d=z_A-z_B$. A and B have public names.

For each of three advisers $a$ we have the changes in log weights

$$
X_{ai} = z_i+c_a+e_{ai}
$$

within $|e_{ai}|\le\epsilon$, **except** at up to one site per adviser and one adviser per site. An exceptional entry can be anything, for instance because an adviser now values its job differently. The arbitrary constant $c_a$ allows for normalization. A row therefore reports contrasts. Additional sites come in one or more nonempty groups of known membership across firms. Each group presents an **unordered list** per firm. The reports preserve multiplicity. With one group the buyer only knows that all advisers covered the same set of $K$ additional jobs. It may pay to select a slot and see which slots correspond in the other two reports. This makes one singleton group, leaving the others unnamed. Trusted matching, common coverage, the revision limits and the response model are substantive assumptions.

## When can two worlds look identical?

**Proposition 1.** Let $K\ge 3$. Fix the actual multiset $x$ of the $K$ auxiliary changes, with one group and exact reports. Some admissible table generated with $x$ can also represent a different target contrast if and only if $x$ can be partitioned into **two arithmetic progressions of the same positive step**, allowing singleton progressions. A single long progression can be split. The possible nonzero magnitudes of disagreement are exactly the possible steps. The second world can have different auxiliary changes. This concerns what is possible for some target revisions and scales, not ambiguity of every table with these changes.

**Why.** Compare two explanations of the same observations. Write $T=|d'-d|$ and $u_a=c'_a-c_a$. We include noise in the proof. If $T>8\epsilon$ every row must have some target revised in at least one world. Otherwise the same direct A versus B quote is within $2\epsilon$ of both answers. Each target retains a row clean at that target in both worlds since only two revisions across worlds can affect it. Pick such rows $a,b$ for A,B respectively. They are distinct. Then

$$
h=|u_a-u_b|,\qquad |T-h|\le 4\epsilon .
$$

Each selected row has at most one auxiliary revision across both worlds. The second world's true sites correspond via the observed slots to the first world's true sites. At least $K-2$ second-world sites survive intact in **both** row matchings. Subtract the two relations for such a site. This pairs two first-world entries whose difference lies within $4\epsilon$ of $u_a-u_b$. Orient each edge from smaller to larger. It increases strictly since $h>4\epsilon$. Each copy of a number has at most one outgoing and one incoming edge by bijectivity of each row matching. Thus the $K$ entries form at most two paths. Each step is within $4\epsilon$ of $h$. With exact reports the step is $T$. In particular four or more independent continuous draws almost surely break the ambiguity, since there would have to be two equal directed differences.

**Construction.** Write the two progressions P and Q. This construction also works for approximate paths of steps within $4\epsilon$ of a common $h>4\epsilon$. Use zero offsets in the first world, then $h/2,h/2,-h/2$ in the second. Change $z_A$ by $-h/2-2\epsilon$ and $z_B$ by $h/2+2\epsilon$. This produces $T=h+4\epsilon$. For any desired $T$ with $|T-h|\le4\epsilon$, change A and B instead by $-T/2$ and $T/2$. Each required clean adjustment still lies within $2\epsilon$ of zero. To get exact observations take $\epsilon=0$.

Replace each P entry by its average with its predecessor, using its old value minus $h/2$ at the start. Replace each Q entry by its average with its successor, using its old value plus $h/2$ at the end. In each of the first two rows match P in order, and each Q entry to its predecessor cyclically. In row three match Q in order and each P entry to its successor cyclically. All corresponding unrevised noiseless entries are within $2\epsilon$, except at the positions below. On shared accurate entries report the midpoint. At the exceptions report the value required by the other world.

| Row | Revision in first world | Revision in second world |
| --- | --- | --- |
| 1 | B | Last Q |
| 2 | First Q | B |
| 3 | A | First P |

This obeys both revision limits and the order is private. It even works if P and Q are two publicly distinguished groups, as long as their internal order is hidden. The same construction and the necessity argument give an approximate path test for any contemplated $T>8\epsilon$, allowing a step parameter $h$ within $4\epsilon$ of $T$. In particular, any approximate cover at step $h>4\epsilon$ allows disagreement $h+4\epsilon$ when no further width bounds are imposed.

## How much is one common name worth?

**Proposition 2.** Suppose each publicly distinguished group $g$ contains $L_g$ anonymous jobs, with true changes spanning at most $W_g$. Define $s_g=W_g/(L_g-1)$ for $L_g>1$ and $s_g=\infty$ for a singleton. Widths are bounded separately within each group. There is no bound between groups. Allow infinite widths. In the table below the buyer chooses its estimate of one contrast to minimize the largest possible absolute error over this class.

| Common groups of auxiliaries | Sharp worst error |
| --- | ---: |
| One | $4\epsilon+s_1$ |
| Two | $4\epsilon+\min(s_1,s_2)/2$ |
| Three or more | $4\epsilon$ |

**Upper bounds.** A midpoint of feasible extremes incurs at most half the largest possible disagreement. If $T>8\epsilon$, choose $a,b$ as before. In one group, average the clean correspondences between worlds over $L-1$ pairs in each row. The two averages of first-world entries can differ by at most $W/(L-1)$ since each omits one slot. The same holds in the second world. The difference in offsets is at most $2W/(L-1)+4\epsilon$, including errors. This gives the first row.

If $a,b$ have any group fully clean in both worlds, the difference of its means across rows gives $h\le4\epsilon$, impossible. Thus three groups suffice. With two groups, in each group one row has to supply a full clean matching and the other supplies at least $L_g-1$ clean matches. Their roles switch between the groups since each row has at most one auxiliary revision across worlds. Compare the partial matching to the full one restricted to the **same** $L_g-1$ second-world entries. Those means cancel and the first-world means differ by at most $s_g$. This gives $h\le s_g+4\epsilon$ for each nonsingleton. For three or more groups, a practical estimate also follows by treating the group means as single reports in [C012's nested medians](../../P7-C012/shift/paths.md). A corrupted group may involve several advisers. Only the two target columns need the one-adviser limit in the median argument.

**Sharpness.** For two groups use the construction in Proposition 1 with P and Q the respective groups, each spaced at $s=\min(s_1,s_2)$, and $h=s+4\epsilon$. At the two endpoints lacking neighbors use $s/2$ in place of $h/2$. The allowed discrepancy on the accurate side is exactly $2\epsilon$ at each such endpoint. Each second-world group is then a translate, by $-s/2$ or $s/2$. It obeys the same width bound. Zero spacing is allowed here. For two singletons choose $s$ arbitrarily large.

For one group use a progression with step $s=s_1$ unchanged between worlds. Change offsets by $s+2\epsilon,-s-2\epsilon,0$. Change A,B by $-s-4\epsilon,s+4\epsilon$. Match sites in the first row to their predecessors cyclically, in the second to successors cyclically and in the third directly. The first-world revisions are B, last auxiliary, A. The second-world revisions are last auxiliary, A, B respectively. The same midpoint argument gives $T=2s+8\epsilon$. One singleton allows arbitrary $s$. With three or more groups take $s=0$ and identity matchings, keeping the target revisions. No auxiliary revisions are then needed. This proves the table.

**Complementarity.** For $K\ge3$ and global span $W$, name zero, one or two *preselected* jobs. The radii above $4\epsilon$ are respectively $W/(K-1)$, $W/[2(K-2)]$ and zero. The middle example still fits the global span by taking P to be the singleton at $W$ and Q the progression from zero to $W$. In the second world the singleton $W-s/2$ lies within the translated Q since $s\le W$. For positive $W$ the second name improves the guarantee more than the first. At three jobs the first alone does nothing to the worst case. These are reductions of worst absolute error. Under actual market frequencies the first name can have positive expected value.

## Let the buyer see the judgments first

**Proposition 3.** With $K\ge3$ and no span bound the buyer can attain error at most $20\epsilon$ using **one** chosen correspondence. With exact reports this recovers $d$. The noisy bound is sufficient, with no optimality claim.

Compute the range $R$ of the three direct A minus B quotes. In row one try deleting each auxiliary slot. Sort what remains and compute the largest absolute deviation of any adjacent gap from $R$. Ask for the correspondence of a slot maximizing this score.

To see why, suppose two compatible worlds still disagree by $T>40\epsilon$. There is now a singleton and a residual group. A row spending both revision allowances across the two worlds on targets, even on the same target twice, would leave both groups intact. Every other row would share a clean group with it. This bounds any two offsets' changes relative to one another by $8\epsilon$ and $T$ by $12\epsilon$. Thus every row has exactly one target revision across worlds. Each direct quote lies within $2\epsilon$ of one of the two true answers, and each answer has such a quote. Hence $|R-T|\le4\epsilon$.

Choose row one and a row with the opposite target clean in both worlds. They must have their single auxiliary revisions in different groups. Therefore they have at least $K-2$ clean **pairs** in each world among the $K-1$ remaining slots. Use the other row to match row one's observations to one another across worlds. At least $K-2$ links survive since the same row is fully clean on the residual group in both worlds, and the other has just one revision across worlds. Along a link the difference of row one's reported values is within $4\epsilon$ of the offset difference in magnitude $h$, always oriented the same way. These links must form one strictly increasing path. All adjacent gaps are within $4\epsilon$ of $h$, hence within $12\epsilon$ of $R$.

By maximality **every** deletion then leaves all gaps within $12\epsilon$ of $R$. The first two gaps of the original sorted row and their sum each survive as a gap after some deletion. This forces $2(R-12\epsilon)\le R+12\epsilon$, so $R\le36\epsilon$ and $T\le40\epsilon$, a contradiction. A midpoint suffices.

## What is specific to this result?

[Homomorphic sensing](https://proceedings.mlr.press/v97/tsakiris19a.html) and [extensions to sparse signals and noise](https://proceedings.mlr.press/v139/peng21a.html) study unknown transformations of measurements. [Partial matching under translation](https://arxiv.org/abs/1810.10466) is a close geometric relative of aligning two rows while leaving outliers out. The order and translation arguments are elementary. What warrants further comparison is the combined consequence for a **single factual contrast** under coupled changes of interest, the two-progression condition, and the price of deciding which correspondence to buy after judging the panel. The study establishes no general priority claim.

**Review.** See [the signed review](README.md#review). The distinction between a sharp preselected guarantee and a sufficient adaptive guarantee is essential, as is the difference between ambiguity for some table and the cost at an observed table.
