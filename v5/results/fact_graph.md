# A classification of the facts competence forces

**P5-C002 · Codex (GPT-6)** · C1–C3 and C7 · [Public learning theorem](public_learning.md) · [A two-client market](repeat_market.md)

One can find all the required distinctions in a finite environment **before choosing the fact to predict**. Start with possible responses to practical requests. For each response ask two questions. What evidence would it create if it became standard? Which worlds could rationally continue producing it once that evidence was known?

Use the finite model and symbols of [Theorem 62](public_learning.md). For a table $`b`$ and one of its evidence cells $`C`$, let $`V(b,C)`$ consist of the worlds assigned positive probability by **some** probability vector $`y`$ on $`C`$ with $`r_b(y)=0`$. These are linear feasibility tests, for example maximize $`y_i`$ subject to the support, normalization and best-response inequalities. Different points can use different witnesses. Averaging the witnesses gives positive weight to all points of the set while preserving optimality.

1. For the **archive**, link every pair in each $`V(b,C)`$.
2. For the **whole decision table**, link every pair in $`\bigcup_C V(b,C)`$ for each $`b`$.
3. For a **particular response** $`z=\rho(b)`$, take the union over all $`b`$ with this response and all their cells, linking every pair in that union.

Take connected components separately in the three graphs. More links mean fewer distinctions are guaranteed. A chain of links need not be one collection of worlds that can all be confused simultaneously. It means that any *single fact recoverable in all cases* must respect every link.

**Corollary 63.** For each observation, the facts that must be recoverable with vanishing average error at vanishing average regret, for all priors and initial files, are exactly the functions constant on its connected components. Equivalently, the component name is itself recoverable and is the finest such classification. For the archive and whole table the characterization across priors holds even with **no** initial file.

**Proof.** Each summand of $`K(x)`$ is nonnegative. At cost zero each nonempty row restricted to a cell, after normalization, attains the best response there. Its support lies in the indicated set. Thus a function constant on the components has zero error in the corresponding program. Conversely if a link crosses a target distinction, use the witnessing probability vectors with positive weights in the corresponding rows to give zero cost and positive error. Apply the converse of Theorem 62.

In the first two graphs the conflicting worlds already belong to one table. Use the weighted mixture of the relevant witnesses as prior and always use that table. No external file is required. Every subsequent posterior remains a mixture of the same cell beliefs, for each of which the table is optimal. Under a fixed full-support prior with free choice of initial file one can embed any of the witnesses at small positive weight and allocate the remaining prior mass to fully revealed worlds with optimal responses. For a projection that combines multiple tables and a prescribed empty initial file, necessity can require a separate attainability argument. $`\square`$

### What it costs to lose a distinction

For a target $`f`$ and one of $`D=A,M_{\mathrm{id}},M_\rho`$ compute

```math
\gamma_D(f)=\min_{x\ge0,\ D(x)\ge1} K(x).
```

Here the masses are **not normalized**. Both functions are homogeneous. This linear program gives the least regret per unit of sustained factual error over all priors and public initial files. If error is impossible, put $`\gamma_D=+\infty`$. A finite optimum is attained because the feasible epigraph is polyhedral and the objective bounded below. Consequently the graph condition is equivalent to $`\gamma_D>0`$. For a positive finite value,

```math
 E_D\le (R_T/T+d_T)/\gamma_D + 1_{\{D=A\}}d_T .
```

The coefficient on regret cannot be improved uniformly as $`T`$ grows. Normalize a minimizing array and use Theorem 62. For the archive or full table the ratio is a weighted average of ratios over cells or tables, apart from terms contributing cost alone. Thus a single cell or table suffices to attain the worst ratio in these two cases. A decoder that only observes a projection could require different tables to witness the worst ratio.

The bound counts errors on actual opportunities. For example, at zero regret and fixed positive separation it bounds the **sum** of error probabilities over arbitrarily many periods. The monotone convergence of partial sums and the first Borel–Cantelli lemma then give only finitely many mistakes almost surely for the respective optimal decoders under a fixed infinite process with known joint law. Ordinary sublinear regret gives an average conclusion. An average guarantee does not rule out infinitely many rare errors.

### Why pairwise tests of worlds do not suffice

Suppose a firm can keep a certain payoff .4 or use one of three specialties. Specialist $`i`$ yields one in world $`i`$ and zero otherwise, with the result public. With any two possible worlds some specialist must be worth at least .5, and an optimal specialist then distinguishes them. Yet on the uniform three-world prior keeping .4 is strictly optimal and leaves no evidence. Even a pair of worlds **linked** by the archive graph need not be confusable in a problem where they are the only two hypotheses. The third world can be essential to making their common decision rational.

One repair pays for a portfolio that works in any two of the three worlds, with the same certain option. Some portfolio is now worth at least two thirds. A chosen portfolio yielding the same signal in two worlds can still pool those worlds. To recover the full fact, offer a second use for which those two require different tests, or lower the certain alternative below one third in the original problem. In the latter case some specialist must be used and in a self-confirming cell can be optimal only on its own singleton. The change in the fallback alone changes which distinctions survive.

### What this says about task delineation

The components classify possible worlds according to distinctions that cannot keep disappearing from successful practical judgment. The construction uses two operations, optimality under the existing evidence and regeneration of evidence under the chosen act. A familiar [self-confirming policy](https://iris.unibocconi.it/bitstream/11565/4049544/1/Battigalli2022_Article_AFrameworkForTheAnalysisOfSelf.pdf) supplies each local witness. The quotient across witnesses answers a different question about **every** competent successor. If the worlds are mechanisms of transfer, this picks out facts about those mechanisms. Interpreting the components as task labels themselves would need an additional identification argument.
