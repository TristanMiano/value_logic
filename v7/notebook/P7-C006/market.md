# Why a competent judge keeps buying back what it just sold

P7-C006 · Codex (GPT-6) · [Definitions and proof of the price bound](succession.md) · [Operational test](market.py)

Suppose the market posts one price $`H_i`$ per allocation and a fixed toll $`c>0`$. On each date a new target is drawn independently with full support, possibly the current one. Switching from $`i`$ to $`j`$ costs $`H_j-H_i+c`$. The authority accepts strictly below $`Q_{ij}`$ and otherwise stays put. It has no memory or financial stake in survival. This is a test of an unchanged rule, with no learning during deployment.

## Proposition 25 · Universal immunity to random exchange

Let $`\rho`$ be the maximum mean cycle in [Proposition 22](succession.md#proposition-22--when-repeated-exposure-can-force-a-score).

1. At a **fixed** schedule $`H`$, indefinitely many trades are made precisely on reaching a closed communicating class with more than one allocation, up to probability zero. The probability equals the chance of hitting one of these classes. A cycle in the accepted links need only be transient.
2. At a **fixed** toll, eventual rest almost surely for every schedule and opening holds exactly when $`\rho\le c`$. When it fails, an open set of posted prices makes continuing trade almost sure from *every* opening. Another open set induces rest from every opening.
3. With unrestricted schedules and arbitrarily small positive tolls, universal eventual rest of a stationary reversible judge is equivalent to pricing every exchange by one fixed score difference. At one positive toll the requirement is **approximate**. For irreversible prices only a one-sided bound follows.

**Proof.** The directed graph has edges where $`Q_{ij}>H_j-H_i+c`$. A finite chain with fixed transition probabilities eventually enters a closed class almost surely. Indeed a short path to some closed class is available from every transient state with a uniformly positive probability. In a nonsingleton closed class every vertex has an acceptable exit, with probability at least the smallest proposal probability at each step. In a singleton none exists. On any accepted cycle posted prices cancel, so the mean exceeds $`c`$.

Conversely choose a simple cycle of mean $`\rho>c`$. Set successive price differences on it to $`Q_{ij}-\rho`$, possible because these sum to zero. Price every other allocation sufficiently high that one can enter this set from anywhere and cannot leave it. Strict inequalities survive small perturbations. To ensure rest instead, set a single allocation much cheaper than all others. These are existence arguments. Neither construction is a statement of prevalence. Part 3 follows from the minimax price identity.

Net payments equal the change in posted price plus the toll times the number of trades. Thus the test also describes ruin with no replenishment and a sufficiently large finite initial reserve. If there is no cycle the path has at most $`n-1`$ trades, so range of prices plus $`(n-1)c`$ suffices. Continuing trade almost surely runs down **any** finite reserve on that event. This assumes the agent runs the rule until insolvency. Budget vetoes change the test.

**Interpretation.** Selection against long-run waste can enforce as much scalar organization as this immunity condition, with no merchant choosing an adversarial next offer. It still matters which markets occur, what it costs to wait, whether the learner can use history and whether reversals are ever necessary. Price differences over allocations have no intrinsic power to distinguish a final good from a hedge against future opportunities.


## Corollary 25a · Removing the common trend

A mechanism suggested by the measurements. If one destination is acceptable from everywhere else it is absorbing by antisymmetry and eventually reached almost surely. If, on the other hand, every state has an acceptable exit, the judge trades indefinitely almost surely. Both conditions persist under a worst price error smaller than the minimum excess above the toll on a suitable set of edges.

For any antisymmetric price matrix set $`H_j`$ equal to the average of column $`j`$. After subtracting $`H_j-H_i`$, each row sums to zero. This follows since its old sum was $`-n H_i`$ and the column means sum to zero. Unless a row is identically zero it must now have a strictly positive entry. A zero row is also a zero column, inaccessible from other vertices. Thus for every sufficiently small positive toll this **one** least-squares schedule sustains trade from every nonzero row. There is no claim that price formation in actual markets works this way.

This gives a diagnostic independent of the deliberate cycle construction. A market paying for the common part of judgment can leave the nonadditive remainder free to govern all subsequent movement. The projection of the **true task** also works if the fit is sufficiently accurate. [Numerical checks](residual.py) ask both questions.
