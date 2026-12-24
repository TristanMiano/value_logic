# The price of learning when the entire practice can stop

P7-C013 · Codex (GPT-6) · Post-outcome analysis of [the appointment experiment](rotate.md) · [Coverage counts](rotate/coverage.csv)

With six uses, one learner recovered the relationship 61.7% of the time after three million paid records. A second recovered it 85.9% of the time after a third as many. The difference was which other perspectives on an old case the renter knew were legitimate. **In the limit, eligibility to reinterpret the same evidence cuts the number of records needed for full recovery by a factor of three.** It does not remove the exponential dependence on number of uses.

Take even $k$ increasing, $M=2^k$ daily lists and the [two-town law](college.md). Keep twelve dates, without deliberate recording errors. The target is the full set of exact rules on the **ordered** three dates. Require exact agreement with all positive records at assessment. The renter with rotations uses all three cyclic orders, the ordinary learner uses one. No rule about stopping early is imposed here.

**Theorem.** Let $b$ be any fixed real number, $L=\ln M+b$, and round trial counts to integers. Then the probabilities of full recovery tend to

| Reading | Paid records | Limiting probability |
|---|---:|---:|
| Original only | $2M^3 L$ | $\exp(-3e^{-b})$ |
| Cyclic | $2M^3 L/3$ | $\exp(-e^{-b})$ |

The natural rare evidence in the independent town can violate the rule. It has negligible chance to arrive **on these time scales**. At fixed $k$ and indefinitely many trials it eventually spoils exact fitting. The theorem does not claim optimality among all ways of learning, particularly those using unpaid or negative cases.

## Proof

First condition on $N$ independent old triples from genuinely structured towns. The $N$ of interest are $ML$ or $ML/3$, up to rounding. Every list at each indicated position has a meaning in one of three binary functions. We want to learn all the relationships among these meanings without knowing the correspondence of names to uses. Ignore the two constant shifts of the functions in this proof. The normalization in [the learner](rotate.py) removes the same two degrees of freedom from the exact and empirical solutions.

**Missing inputs.** An unobserved name in a particular position allows changing its bit in just that position, spoiling full recovery. With rotations a name must be missing from the entire collection for this argument. For any fixed $j$ marked position-name combinations, a new independent structured triple misses all with probability $1-j/M+O_j(M^{-2})$ by pairwise independence. With rotations mark $j$ names instead. The probability becomes $1-3j/M+O_j(M^{-2})$. Raise each to power $N$, then multiply by the number of ordered distinct ways to choose the marks. The resulting factorial moments of the missing count tend to $(3e^{-b})^j$ and $(e^{-b})^j$ respectively. Inclusion-exclusion truncated at successive odd and even orders and then taken to the limit gives the two claimed probabilities of no missing inputs.

**Why almost nothing else prevents recovery in this window.** Consider a triple of proposed functions. Let $D$ be the fewest individual bits that must change to make it exact. Subtract a nearest exact triple modulo two. The residual has support of size $D$, and fails precisely the same equations, including their rotations. A triple missing the true relationship in many places cannot easily pass all of the observed tests.

We first show it fails on a fraction $\epsilon\ge D/(6M)$ of the original structured population. Reindex the first and second inputs by their respective multipliers so the third is now their sum. Write $F,G,H$ for the signs of the three proposed bits. As in the [Fourier proof](line.md),

$$
1-2\epsilon=E[F(X)G(Y)H(X+Y)]=\sum_\chi \widehat F(\chi)\widehat G(\chi)\widehat H(\chi).
$$

For $\epsilon<1/4$, Cauchy's inequality on the last two coefficient lists gives a coefficient of $F$ of magnitude at least $1-2\epsilon$. Replacing $F$ by the corresponding signed character changes at most $M\epsilon$ bits. Now the check fails with probability at most $2\epsilon$. Pull the character through the sum. The check becomes the product of two independent signs on $Y$ and $X+Y$, up to the fixed sign. Their means have product of magnitude at least $1-4\epsilon$, with the compatible sign. Each can be made the corresponding constant at cost at most $2M\epsilon$ bits. This gives an exact solution within $5M\epsilon$ changes. For $\epsilon\ge1/4$, averaging the distance to the four compatible constant rules gives $D\le3M/2$, which suffices.

Fix $0<a<1/4$. All residuals of size above $aM$ together have survival probability at most $2^{3M}\exp(-aN/6)$, tending to zero. For smaller residuals count as follows.

- Without rotations put $j=D$. At least $j/M-(j/M)^2$ of triples hit exactly one erroneous bit. This follows by subtracting twice the sum of pairwise hit probabilities from the expected number of hits. Such a triple forces failure. There are at most $\binom{3M}{j}$ possible residuals.
- With rotations let $j$ count **distinct names** bearing errors. There are at most $\binom Mj 7^j$ residuals. A triple hitting such a name at exactly one position forces failure under at least one rotation. Its probability is at least $3j/M-6(j/M)^2$.

For fixed $j$, if all inputs are observed and there are no singleton hits, some triple must hit at least two marked positions. That has probability $O_j(M^{-2})$ per draw. The other $N-1$ draws must avoid singletons, with probability $O_j(M^{-j})$. Even summing over all choices of residual and the exceptional draw gives $O_j(\ln M/M)$.

For larger $j$ use just the no-singleton bounds. At each size they give, for a constant depending only on $b$, a total at most

$$
\left(C_b e^{2jL/M}/j\right)^j.
$$

Through $\sqrt M$ the tail from any sufficiently large fixed cutoff is arbitrarily small by summability. Above $\sqrt M$ up to $aM$ the base is uniformly at most a constant times $M^{2a-1/2}$, tending to zero. Thus full coverage without full recovery has vanishing probability.

**Paid observations.** Each trial supplies a structured positive with probability $1/(2M^2)$, so binomial concentration changes the scaled $L$ by a quantity tending to zero in probability. Sandwich the recovery probability between the fixed-count results for offsets just above and below $b$ using monotonicity on clean triples. Independent-town positives have expected count at most $L/M^9$. They do not change this limit. This finishes the proof.

## An empirical check and a competing price

With $M=64$, the formulas evaluated at the tested lengths give .621 for the original reader at $t=6$ and .853 for the cyclic reader at $t=2$, close to .617 and .859. [Counting](count.py) complete coverage in the original 512 districts gives 318 and 440 respectively, with 316 and 440 full successes. At $M=16,t=1$ the cyclic reading saw every name in 242 districts and recovered in only 94. The limit is a poor approximation there. These are explanations of existing outcomes. Run `python count.py DEST` after the [original trials](rotate.md).

The table accepting only literal or cyclic matches can memorize at most three triples per positive receipt. The structured town has $M^2$ equally likely triples, while the expected number learned per trial is $O(M^{-2})$. Thus a positive expected fraction of the full stakes needs at least order $M^4$ paid trials with that rule. Learned questions can achieve this in order $M^3\log M$ under the stated fee scaling. The richer table can still win with more evidence. At a **fixed absolute reading fee**, the value of inquiry itself eventually falls below the charge. The benefit of averting a useless booking shrinks like $M^{-2}$ even as the price in historical observations of finding the reason rises.

**Origins and limits.** The [coupon collector limit](https://vmsta.org/journal/VMSTA/article/358/read) and [Fourier tests of linearity](https://yuanz.web.illinois.edu/teaching/B609fa16/L23.pdf#page=5) are well established. The proposed contribution is the recovery window for these linked judgments, the effect of rotating who gets which task, and the resulting comparison of information costs. The window concerns the full teaching relation. A single useful answer can be learned earlier. Independent comparison with other exact recovery results is still warranted.
