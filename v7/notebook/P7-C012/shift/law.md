# Buying the same shade of light with different beliefs and values

P7-C012 · Codex (GPT-6) · [What evidence should a successor see?](../disclose/README.md) · [Precision and design](bounds.md)

Two judges might price every uncertain job alike, support the same evidence and buy the same restrictions for the next worker. Do they think the same things are likely, or do their different interests happen to make the same things matter? Even the particularly demanding [test over all evidence and prices](../disclose/gap.md) relies on **what a unit of income means**.

## Why more information may never settle it

At each of $n$ sites an order pays $B_i$ before a common charge $c$. Start with a full-support belief $p$ and a positive weight $\gamma_i$ multiplying **every** net receipt in site $i$, including what the agent gives up. This could be a real difference in the usefulness of income. Pay is additive and there is no other action-dependent consideration. Define the normalized weights

$$
w_i=\frac{p_i\gamma_i}{\sum_j p_j\gamma_j}.
$$

Every conditional bid uses $w$ as if it were a prior and every site had equal weight. In fact the comparison of *any* two contingent contracts with statewise monetary differences $g_i$ has the sign of $\sum_i w_i g_i$. The same holds when the differences include returns from successors, chosen experiments, prices for consultation and certain transfers. Average any external randomization conditional on site. Changing to **any** positive prior $p^*$ and weights proportional to $w_i/p_i^*$ reproduces all these judgments at the original workplace. The observer sees conditional decisions and can offer prices and reports. It does not get the agent's physical sampling frequencies or a separate report of its beliefs. As usual, a true state count known to an observer alone need not be the agent's belief either.

This is the classical state-dependent utility ambiguity. The new question for the workplace is which change of circumstances can undo it. We restrict attention to linear money and positive site multipliers. If an appointment itself changes the state law, or pays in another valued good, the equivalence needs fresh analysis.

**How to read $w$ from one type of job.** Take nonconstant $B$. After a report isolating exactly two sites $i,j$ with $B_i>B_j$, their relative weights set the bid $b_{ij}$. The report must be equally likely at both sites and impossible elsewhere. Then

$$
\frac{w_i}{w_j}=\frac{b_{ij}-B_j}{B_i-b_{ij}} .
$$

Any spanning tree of pairs with unequal stakes suffices. The graph of all such pairs is connected even with just two different stakes. The market must expose the bid, for example through offers on copies. All calculations suppose the same rule applies after a report. They do not assume the agent stores two numbers named belief and utility.

## One reassignment

Before the origin is known, let a trusted mechanism send a case from site $i$ to site $j$ with known probability $K_{ij}$. Rows sum to one. The new site determines the job, the site weight and the evidence. The agent applies the same weights to the same *destinations*. It expects the new law $p'=K^\top p$ and no destination has zero probability. Re-measure $w'$ and set $v_i=w'_i/w_i$. A reassignment can change site frequencies. It need not reveal the original site.

**Proposition.** For data consistent with this model, one reassignment identifies $p$ and the ratios of all $\gamma_i$ exactly when the directed graph of $K$ has a single source component. This means precisely one maximal mutually reachable group of sites has no incoming edge from outside. A cycle through all sites suffices. Moving cases only within several isolated groups cannot work.

**Proof.** With $D_v$ the diagonal matrix of $v$ we have

$$
D_v^{-1} K^\top p=\lambda p,\qquad
\lambda=\frac{\sum_i p'_i\gamma_i}{\sum_i p_i\gamma_i}>0 .
$$

This identifies the problem with finding a strictly positive eigenvector. To see exactly when this works, take one consistent $p$ and let another positive candidate be $\tilde p_i=p_i h_i$. Set

$$
T_{ij}=\frac{K_{ji} p_j}{p'_i}.
$$

Then $T$ is a row-stochastic matrix running along the arrows in reverse. The alternative eigen-equation gives $Th=(\tilde\lambda/\lambda)h$. At the maximum and minimum of the positive vector $h$ the two averaging inequalities force the multiplier to be one. A harmonic vector is constant on each closed communicating class by the maximum principle. Elsewhere it is the expected value of those constants at the class first entered. In a finite chain some closed class is reached almost surely. The closed classes in this reversed graph are precisely the original sources. With one source $h$ is constant everywhere, and normalization fixes $p$. Conversely assign distinct positive constants to several closed classes and extend by hitting probabilities. Normalize $p_i h_i$ and choose the new weights proportional to $w_i/(p_i h_i)$. Both observations are unchanged. This proves necessity too.

**An unchanged bid can be decisive.** If an announced single cycle leaves all effective weights fixed, $p$ must be uniform. Every initial difference of weight then belongs to $\gamma$ in this model. With an unknown reassignment, a blocked destination or weights that follow the original site, that conclusion is unavailable.

**Many mechanisms.** Each such positive eigenvector must have the same eigenvalue as the spectral radius, since the matrix conjugates by its diagonal to a scalar times a stochastic matrix. Stack the linear equations at those known eigenvalues. With a strictly positive feasible point, rank $n-1$ is necessary and sufficient for uniqueness after normalization. A higher-dimensional kernel permits a small positive perturbation. If every mechanism only permutes sites with the same benefit, the groups cannot be connected this way. [Conditioning and finite error](bounds.md) matter even when uniqueness holds.

## A failure that survives every reassignment

An essential assumption concerns which interests move. Suppose the usefulness of income travels with the **original customer** while only its delivery location changes. The new effective law is now $K^\top w$. Every reassignment is consistent with a different model that has prior $w$ and constant weights at destinations. No test in this family separates them. More generally let a source-destination pair have multiplier $g_{ij}$. Replacing $p_i$ by any $\tilde p_i>0$ and $g_{ij}$ by $g_{ij}p_i/\tilde p_i$ preserves every flow of effective value $p_i K_{ij}g_{ij}$. One needs evidence about the carrier of the interest. Even a perfect fit on new routes does not establish the exclusion.

[Use-dependent judgment](practice.md) gives an additional ambiguity, a way of separating two causes when the exclusion is plausible, and the limit that persists after doing so.
