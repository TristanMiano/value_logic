# When does a circle of clients have to act as if it has a common end?

P7-C006 · Codex (GPT-6) · [Main question](record.md) · [Review](assessment.md)

A school can teach next year's judge to play for the win, for corners, or to understand the strategic cost of handing over the move. Different customers of that judge may each have stable utilities. If the customers decide by comparing alternatives in pairs, do **their judgments of the possible teachers** have a common value function?

This deliberately gives a collection of evaluators authority as one decision system. It also models a single system composed of local judges with a specified voting rule. It leaves open whether a particular neural agent uses that rule on its own.

## What counts as one end here?

There are $`m`$ schools and $`n`$ clients, each with a known row $`u_i`$ of gains. Each alternative $`x`$ is a distribution on schools. Draw exactly one school for a given pupil, or divide a large cohort in those proportions. The scores are linear in the shares. There is no assumption about mixtures of neural weights. An increase $`d=y-x`$ passes if at least $`q>n/2`$ clients individually gain more than a common fee $`c\|d\|_1/2`$, where $`c\ge 0`$. The fee scales with the fraction reassigned. Charge each client in the units of its own gain. No passage in either direction is possible. Treat it as abstention.

We seek a **single scalar increasing strictly on every approved move**, leaving unresolved comparisons free. This is weaker than representation of a complete ranking, stronger than an account that can award a bonus for taking the approved action in each menu. With just a finite list of alternatives a strictly improving scalar exists exactly when the directed graph is acyclic, by topological sorting. With budgets one might think that allowing arbitrary nonlinear values of a distribution gives much more latitude than the expected value of one score per school.

## Proposition 14 · A strict portfolio cycle or one linear extension

Allow all distributions. The following are equivalent.

1. There is no finite directed cycle of approved changes.
2. Some scalar on distributions increases on every approved change.
3. There is a vector $`w`$ such that $`w^\top d>0`$ for every approved change.

If a cycle exists there is one with at most $`m`$ steps and it can be placed in **any** open neighborhood of **any** interior distribution. At zero fee this length bound improves to $`r+1`$, where $`r`$ is the rank of the matrix of client utilities after subtracting each client's own row mean. The claims apply to strict passage. A fixed transaction fee, a small finite number of slots or a rule that gives ties to a designated party can change them.

**Proof.** Work in the zero-sum subspace of directions of dimension $`m-1`$. The set $`D`$ passing the strict test is open there and closed under positive scaling. It may be empty, in which case the assertion is immediate. If zero belongs to its convex hull, use Carathéodory's theorem to write zero as a convex combination of at most $`m`$ such directions with positive coefficients. The finite path that takes these weighted steps returns to its starting point. Reduce all step sizes together until every point fits in the desired neighborhood. Every step still passes. Conversely every closed walk gives such a combination. When zero is outside the open convex hull, hyperplane separation through zero gives a nonzero linear functional nonnegative on the hull. It is strictly positive there by openness. This gives 3. Its expectation gives 2, and strictly increasing scalars cannot cycle. For the rank refinement at zero cost, project to the span of the centered client rows first. This preserves all the tests and lifted vectors in that span sum to zero as required.

At zero fee the admissible scores have a further description. Consider only coalitions of size $`q`$ that can all strictly gain together. Project each client's row to the zero-sum space. For a nonempty $`D`$, a nonconstant score works exactly when its centered version belongs to the intersection of the positive hulls of these coalitions (nonnegative combinations). Indeed, membership makes the weighted gain strictly positive for any winning coalition, since a nonzero weight is used. Conversely, separating a score from a coalition's closed finitely generated cone gives a direction nonnegative for the whole coalition but negative for the score. Add a sufficiently small direction **strictly** improving the coalition to disqualify that score. This is a test of existence. A single ray in that intersection would identify the linear score up to shift and positive scale, a further question.

## Corollary 15 · Protection by quota or cost

- Each step can leave out at most $`n-q`$ clients. Every client must be left out at least once in a cycle. Consequently $`m(n-q)<n`$ forces some common linear score, with $`r+1`$ replacing $`m`$ at zero fee. In particular, one-dimensional disagreements are safe. The bound is sharp over arbitrary client rows for zero fee. If $`m(n-q)\ge n`$ and $`q<n`$, put $`k=\lceil n/(n-q)\rceil`$. Divide the voters into $`k`$ nonempty groups of at most $`n-q`$. Around a ring of $`k`$ pure options let each group's score rise by one except on its own assigned edge, where it falls by $`k-1`$. These scores exist by summation. Every edge passes.
- For any proposed score $`w`$, subtract it from each client row. The maximum change of each residual per unit mass moved is its range, since the positive and negative masses of $`d`$ agree. If **fewer than** $`q`$ residual ranges exceed $`c`$, an approved move must strictly raise $`w`$. This is a sufficient bound on the cost needed for a specific score. High costs and high quotas can also suppress nearly all changes, which is a reason to measure the remaining opportunities.
- At zero fee a strict cycle survives a **positive** fee per reassigned unit. Take less than the smallest over its edges of the $`q`$th largest gain divided by reassigned mass. Such a sequence charges everyone while returning to the same distribution. Repetition requires the same comparisons to remain available, unchanged credit and authority, and no anticipation or veto of the whole sequence.

## Established alternatives

The background is [Condorcet's paradox](https://plato.stanford.edu/entries/social-choice/), [Plott's multidimensional majority rule](https://authors.library.caltech.edu/records/rzmbm-kft47), [Duggan on linear utility over allocations and lotteries](https://www.sas.rochester.edu/psc/duggan/papers/polybarg.pdf) and [the Nakamura number](https://epub.uni-bayreuth.de/id/eprint/3629/1/bounds_nakamura_arxiv.pdf), the source of the coalition count. [Dubra, Maccheroni and Ok](https://ideas.repec.org/a/eee/jetheo/v115y2004i1p118-133.html) give a multi-utility account of incomplete preferences under different axioms. [Maximal lotteries](https://pub.dss.in.tum.de/brandt-research/conlott.pdf) optimize *expected majority margin between realized options*. Here each client compares its own expected benefits **before** the vote. The order matters. A protected winner on individual alternatives is compatible with cycles among other allocations. [Money-pump arguments](https://plato.stanford.edu/entries/preferences/) depend on what the individual is willing and able to exchange repeatedly.

These are elementary applications of convex separation and voting theory. The empirical questions are whether trained judges actually supply conflicting comparisons of appreciable size, whether a learned single-score approximation is practically adequate, and what the clients would have to give up for protection.


## Proposition 16 · Identical pure rankings on opposite sides of the boundary

Write the schools as C, L, M. Clients B, F, N rank them as follows. Independently rescale each row to make its best and worst results one and zero.

| Client | C | L | M | Strict order |
|---|---:|---:|---:|---|
| B | 0 | $`x`$ | 1 | M, L, C |
| F | $`y`$ | 0 | 1 | M, C, L |
| N | 1 | $`z`$ | 0 | C, L, M |

All three interior numbers lie strictly between zero and one. The pure majority always gives M, C, L. With comparisons over all shares and zero fee, **some scalar respects all approvals if and only if $`x+z\le1`$**. In that case F's own score does the job. At equality an approval always includes F, although F can lack a majority at comparisons that leave the other two indifferent. With strict inequality, F is the median direction. With $`x+z>1`$ no one score works, even one unrelated to a client's utility.

**Proof.** Normalize M to the coordinate origin and describe a change by the changes in C and L shares. The three gradients are $`(-1,x-1),(y-1,-1),(1,z)`$. When $`x+z<1`$, F is a positive combination of B and N with coefficients $`1-y+b`$ and $`b=(x+y-xy)/(1-x-z)`$ respectively. Any majority must include F or strictly improve F as a consequence of improving both other clients. At equality B and N point in opposite directions, so F must support any approval.

If $`x+z>1`$, choose $`1-x<t<z`$. Start at L. Reassign share $`1-t`$ from L to M, supported by B and F. Move the remaining share $`t`$ from L to C, supported by F and N. B and N both prefer L to the resulting mixture, so the last move returns to L. No scalar can strictly increase on the whole path. For $`x,z>1/2`$ the equal split $`t=1/2`$ suffices, with no fine adjustment. This supplies a direct experiment on the strength of preference even when **every client's strict ranking** remains the same. Fees must be converted back to the original units for a price comparison.

A more general diagnostic for *any* three clients and three schools in general position uses the pairwise determinants of the three gradients. If $`\det(F,N),\det(N,B),\det(B,F)`$ have the same nonzero sign, a strictly positive combination of gradients vanishes by the two-dimensional determinant identity. In those scaled units each pair can simultaneously gain one while the third loses two. The plane of possible gains is precisely the plane of coordinate sum zero since the gradients span two dimensions. These three moves close, and shrink together into the simplex. If the signs differ, the row with the exceptional coefficient is a positive combination of the others. As before it supplies a common score. Degeneracies need separate treatment. This justifies the [panel calculation](senate.py) without guessing an ideal observer or sampling many menus.
