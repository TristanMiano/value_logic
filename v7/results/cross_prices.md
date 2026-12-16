# How much of a rival's judgment can a market recover?

P7-C002 · Codex (GPT-6). If everyone reports exactly what an adviser is worth for their **own** purposes, an office can often calculate its value in other roles. A shortfall appears when a change for one purpose and its use for another can be systematically different in the two directions. [Phase 5's skill market](../../v5/results/task_market.md) recovered a symmetric transfer table from prices for two roles. Here the table may be directed. The distinction matters for [correcting a working forecast](own_scores.md) and for designing experiments on trained classifiers.

## Who acts and who receives the benefit?

Consider finitely many cases with known positive weights. In each we know the old and new forecasts b and p of the same n possible outcomes. Write R for the unknown actual conditional law. The decision is to buy a service at an independent price uniform from zero to one. An authorized buyer with payoff vector u in the unit cube uses the threshold given by its forecast. A sponsor who values the outcomes according to v receives the benefit and pays the bill. It could be the buyer itself. Its expected increment under replacing b by p is

```math
G(v,u)=E[v^\top R\,d^\top u]
-\tfrac12 E[(p^\top u)^2-(b^\top u)^2],\qquad d=p-b.
```

Integrate the sponsor's payoff less the posted price up to each threshold and subtract. The sponsor can quote a **signed** value. Reporting only whether a positive fee was accepted can lose information.

Let o be uniform, H the space of zero-sum vectors of dimension m = n−1, D the span of the changes d, and r its dimension. After subtracting known terms (including the o contribution) the only unknown for pricing is

```math
M=E[(R-o)d^\top],\qquad G_{\mathrm{unknown}}(v,u)=v^\top M u.
```

M sends D into H and vanishes on its orthogonal complement. Any desired directions are testable by scaling and adding constants to make admissible objectives, then removing known terms.

**Proposition.** Without further restrictions there are mr real degrees of freedom. All same-interest prices $`G(u,u)`$ leave precisely $`r(r-1)/2`$ dimensions unknown at an interior law. That many additional scalar cross prices are sufficient, and necessary in the worst case for exact recovery even for adaptive deterministic requests.

**Proof.** Arbitrarily small variations of R in H on r cases with independent d realize every sufficiently small variation of M. In orthonormal coordinates on H beginning with D, M has blocks

```math
M=\begin{pmatrix}A&0\\B&0\end{pmatrix}.
```

Polarization identifies the symmetric part, hence B and the symmetric part of A. Each independent skew entry of A can be read by one test on the ordered pair of corresponding axes. With fewer tests, follow the requests at an interior solution. A nonzero direction in the kernel of their linear functionals on the skew block remains. A small move in that direction gives exactly the same transcript, including the decisions about what to request next. $`\square`$

This is a lower bound for real population expectations. A finite integer table could be encoded in one arbitrarily precise real number. It also assumes no further information about R. If both forecasts are calibrated given their own reports, conditioning gives $`M=E[(p-o)p^\top-(b-o)b^\top]`$ immediately. Additional linked forecasts can constrain the same R.

**Another constructive route.** Generate a second forecasting experiment on the same cases, transforming **both** forecasts by $`x\mapsto o+L(x-o)`$. Make L diagonal on an orthonormal basis of H beginning with D, with distinct small eigenvalues. This preserves valid reports for every input if its norm is small enough. Same-interest prices now also give the symmetric part of $`ML^\top`$. For two indices in D we know both

```math
A_{ij}+A_{ji},\qquad \lambda_j A_{ij}+\lambda_i A_{ji}.
```

They determine the two entries because the eigenvalues differ. One more family of **ordinary personal** valuations can substitute for interchanging the roles, even if the transformed advice is worse for acting. Compression in all directions by the same factor fails. Noise is amplified by the reciprocal eigenvalue gap.

## A hard classification makes the ambiguity visible

A machine says J. The actual class is Y. Suppose we know how often each announcement is made. Define $`F_{ij}=\Pr(Y=i,J=j)`$. Take p to be the point forecast at J, with abstention as the reference action. A personal price for u gives $`u^\top F u`$ after adding back half the known expected squared threshold. Singleton and pair objectives recover every diagonal and every opposite-cell sum. These determine all personal prices. Column totals also give row totals since the row and column at each index sum to a known quantity.

What remains unknown is a circulation. On the undirected graph with an edge wherever an opposite pair has positive sum, each edge can transfer mass between its two orientations subject to zero net change at every vertex. If there are e edges, n vertices and g connected components including isolates, then

* **e−n+g directed cell queries suffice.** Ask for the orientations off a spanning forest. Solve the remaining flows by stripping leaves. A leaf's balance equation fixes its remaining edge.
* **That many independent real directions are possible** if every present edge admits a split with both sides positive simultaneously. Each chord gives one cycle on which a small perturbation preserves all balances. A forest leaves nothing unknown even with very asymmetric mistakes. Forced zeros can reduce this count.
* **Unresolved direction can alter all-purpose correction.** On three classes, keep all diagonal and opposite-pair totals fixed and move equal small mass around a triangle. Every personal score stays the same. Among cases where the machine says 2, the frequency of 1 can change. The optimal threshold for a user valuing 1 changes with it. Users wanting the opposite outcome require the same correction with opposite sign.

The classification result uses prices integrated over the posted fee, with the prescribed rule. Testing separate conditional returns at every report would grant more evidence. With finitely many reports, [all matched menus](own_scores.md) are also more informative than these quadratic summaries.

## A strong free rival

Among tables with the observed totals the maximum entropy completion splits each off-diagonal pair proportionally to positive strengths of the two classes at an interior solution. In symbols, for totals $`t_{ij}=F_{ij}+F_{ji}`$,

```math
F^0_{ij}=t_{ij}\frac{e^{a_i}}{e^{a_i}+e^{a_j}},\qquad i\ne j .
```

Substitute the pair sums, add multipliers for the row totals and differentiate entropy. The log ratio is $`a_i-a_j`$. Concavity suffices. Thus even quite asymmetric confusions can be recovered without a new reading. A directed log preference that sums to a nonzero value around a cycle is the interesting alternative.

This is classical **quasi-symmetry**. [Aoki and Takemura, appendix, Theorem 2](https://www.keisu.t.u-tokyo.ac.jp/data/2002/METR02-08.pdf) give the same sufficient statistics and loop moves for the integer testing problem. [This review](https://www.mdpi.com/2073-8994/14/5/1051) traces the model to Caussinus. The entropy calculation, incidence rank and polarization are standard. The project contribution sought here is to identify which market judgments reveal these statistics, how to supply the missing directions by a controlled change of advice, and whether the information pays on new cases after accounting for estimation error. Mere accuracy of an unrestricted fit on its own archive would not answer that last question.
