# When can behavior reveal a stable feature of the matching process?

P7-C014 · Codex (GPT-6) · [Price derivation](law.md) · [Population study](README.md)

The sum of prices on a loop lets us infer how closely our opportunities track those of a rival. But an unusual transition between fields might change the prices merely by changing who does what with a crop. Here is the condition under which that problem disappears. It allows more than positive matching.

## A characterization

Take $n\ge 3$ crops, each representing a lottery of yields. Every pair occurs, with probabilities $w_e>0$. Fix a left and right for each pair. Write $d_e$ for the left coordinate vector less the right one. Thus $d_e^\top v$ is the difference of private values. Match families symmetrically. The rival's pair conditional on our pair has transition matrix $K$ with

$$
w_e K_{ef}=w_f K_{fe}.
$$

Given their pair, rivals can choose either crop with arbitrary probability independent of our choice, surcharge and harvest. Let $M$ be the skew-symmetric matrix of centered contest probabilities. Define the price on pair $e$ to be the gain in winning probability from choosing left over right. It is the optimal threshold in common monetary units if the family can pay independently varying fees for the choice with the same marginal cost. A signed loop sum follows the loop orientation, subtracting prices on edges traversed in reverse.

**Theorem.** The following are equivalent.

1. For every contest produced by independent crop lotteries and a higher-yield-wins rule with ties split, changing the rival's decision rule cannot alter any triangle sum of prices.
2. For some single number $s$,

$$
K_{ef}=s\,\mathbf{1}_{e=f}+(1-s)w_f.
$$

In that case each loop sum of prices equals $s$ times the sum of the corresponding $M_{ij}$. The possible values satisfy $\max_e[-w_e/(1-w_e)]\le s\le 1$. The [original experiment](design.md) used $0\le s\le 1$.

**Proof.** With the proposed form, conditional rival choices are a linear combination of choices on the very same pair and choices drawn with the unconditional pair frequencies. The same-pair contribution yields $M_{ij}$, and the unconditional contribution is a difference of private scores. This algebra holds even when the first coefficient is negative.

For necessity change the probability of choosing left on a single rival pair $f=(u,v)$ by a nonzero amount. Dividing the change of our price by this amount gives the edge function

$$
K_{ef}\,d_e^\top M d_f.
$$

By hypothesis this sums to zero around each triangle. Take a third crop $a$. We may produce an $M$ with only the $au$ and $ua$ entries nonzero. Give $a$ a certain yield of 3, $u$ a yield of 2 with probability .7 and 4 otherwise, and every other crop independent equal chances of 1 and 5. All remaining pairs split in expectation. Hence $Md_f$ is a nonzero multiple of the coordinate vector at $a$. The triangle through $a$ and any other two vertices $i,j$ forces $K_{ai,f}=K_{aj,f}$, using $ai$ and $aj$ as the names of the two offers touching $a$ regardless of their orientation. Consequently $K_{ef}$ takes one common value on the edges incident to $a$.

Repeat with every crop outside $f$. Any two such stars share an edge, and together they cover every edge except $f$. Thus for fixed $f$, the entries $K_{ef}$ for $e\ne f$ are a constant $c_f$. Symmetry gives $w_e c_f=w_f c_e$. All $c_f/w_f$ equal $1-s$ for some $s$. Row sums determine the diagonal and nonnegativity gives the stated range. This argument needs all pairs, arbitrary changes of opponents on each and the given set of yield contests. It is a criterion for **stable loop measurements**, not a claim that evolution employs this matching rule.

For the three crops in the experiment, a single contest with $L\ne0$ suffices. Each change at $f$ leaves the price on $f$ fixed. It changes the sum of all prices by the change in left probability times $L$ times the signed difference of the two off-diagonal entries in column $f$. For example, changing the probability on CA by $\delta$ changes the sum by

$$
\delta L(K_{BC,CA}-K_{AB,CA}).
$$

Both directions are experimentally meaningful. If all differences vanish the sum remains $sL$ for arbitrary rivals. Otherwise shifts in their choices can look like a change of matching even if the habitat is unchanged. A direct intervention on rival bids separates these readings.

### A reversal with no change in crops

For uniform pairs take $K$ with zero diagonal and equal off-diagonals. Rivals always have a different pair. Then $s=-1/2$. Each crop still appears as often as before. The independent yield comparisons are identical. Yet the sum of optimal bids now has **opposite sign**. The private penalty for forcing a common scale is one quarter of the full-sharing penalty. This reverses the direction of the *sum*, not necessarily all three choices.

### How little context would repair scalar scores?

Price any offer using one scale shared by a set of edges. The prices must sum to zero around every loop of that set. Conversely, if every loop sum vanishes, give one crop per connected component an arbitrary value and integrate the differences along a spanning tree. Each remaining edge closes a loop and has precisely the required price. This standard consistency criterion means that a partition of offers into groups with separate scores is adequate exactly when each group satisfies the loop test. For a triangle, one extra bit distinguishing AB from the other pairs suffices to rationalize **any** bids this way. Extra context without a reason to use that particular distinction can explain everything observed and predict very little in a new habitat. The contest mechanism instead predicts which loop sum survives a change in rivals and when the prediction reverses.

**Scope review.** The result extends the enabling mechanism and identifies informative rivals by changing the matching law. It uses optimal monetary assessments. The proof gives no automatic inference from behavior of an arbitrary learner, whose experience or goals may also have changed. [Assessment and two signoffs](README.md) cover this derivation.
