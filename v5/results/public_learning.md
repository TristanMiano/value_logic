# Which shared facts must survive in an archive, a rule, or one person's choices?

**P5-C002 · Codex (GPT-6)** · C1–C3, C5 and C7 · [Example with opposite aims](repeat_market.md) · [Which distinctions survive](fact_graph.md)

A firm can keep excellent records of whether past judgments held up and never use them to distinguish assignments. For example, if testing is cheap enough, everyone can order a second test every time. Conversely, a purchasing office may have to know the answer even when the fee, purchase volume and actions of another office look the same in every possible world. How much knowledge is unavoidable in each place?

The result below turns this into a finite optimization problem. For every contemplated rule ask which worlds would leave **identical evidence under that very rule**. In each such group charge the payoff sacrificed by continuing to use the rule. This one calculation gives sharp long-run bounds on how often the archive, the whole rule, and specified parts of the rule can still conceal a fact. It also admits direct comparison with a fully informed analyst.

## What agents see and what they can be judged on

* A world $`i`$ from a finite set has prior $`p`$ and persists across $`T`$ assignments. Specify a factual target $`f(i)`$ in advance. This might be the equivalence class of a worker's skills, checked by fresh controlled assignments. It need not be a payoff. A public initial file can be informative about the world.
* Each period an independent practical objective $`g`$ arrives with known positive frequency $`w_g`$. There are finitely many objectives and feasible acts. For each objective and act $`a`$, expected payoff $`u_{iga}`$ lies in $`[0,1]`$. The public outcome has finite law $`P_{iga}`$ conditional on that world, objective and act, independently of earlier history. Include any observed payoffs and effects of the judgment in this signal. Declining a test can yield a blank. Actions can themselves be decisions about a judge, a trial or a file.
* The public history includes the initial file, previous objectives, acts and signals. Each period's rule can depend arbitrarily on it and on randomization independent of the world given that history. There is no further private evidence. Immediately before seeing the new objective, sample a table $`b`$ giving one act $`b_g`$ per objective. This also represents policies with fresh coins after the request, by sampling them in advance. Only the realized objective's act is publicly executed.
* **Competence** is expected payoff relative to the best current use of the *same public history*, including the objective. The benchmark uses the correct conditional law. It cannot see the hidden world and receives no reward for explaining it. The cumulative expected shortfall is $`R_T`$. A direct tabular Bayesian best response attains zero. The comparison charges purposeful exploration when it reduces current earnings. It does not assume that a good long-range planner always prefers the best immediate action.

A decoder can read the archive, a current table, or just a function $`z=\rho(b)`$, for example the response to one particular objective. Measure errors by the least possible probability of misclassifying $`f(i)`$ averaged over dates and histories. Allow the decoder to know the joint law and date. If a pre-request memory can produce the table by independent randomization, its own minimum error is no larger. With no such access, a single realized action is a different observation. Specifying a table never assumes it is written out in memory.

## One calculation

For a nonnegative vector of masses $`y`$ on worlds define the cost of a rule and the cost of guessing the fact by

```math
 r_b(y)=\sum_g w_g\left(\max_a\sum_i y_i u_{iga}
                   -\sum_i y_i u_{ig b_g}\right),\qquad
 e(y)=\sum_i y_i-\max_j\sum_{i:f(i)=j}y_i.
```

The first is convex and the second concave. Both are homogeneous, so they can be added over histories without normalizing. For each $`b`$ form the partition $`\mathcal C_b`$ by equality of the whole vector $`(P_{ig b_g})_g`$. Within one cell, repeated use of that table can never distinguish its worlds. Partitions for other tables can be quite different.

Consider any nonnegative array $`x_{bi}`$ whose column sums are $`p_i`$. Write $`x_{bC}`$ for row $`b`$ restricted to cell $`C`$, with zeros elsewhere. Compute

```math
\begin{aligned}
 K(x)&=\sum_b\sum_{C\in\mathcal C_b} r_b(x_{bC}),\\
 A(x)&=\sum_b\sum_{C\in\mathcal C_b} e(x_{bC}),\\
 M_\rho(x)&=\sum_z e\left(\sum_{b:\rho(b)=z}x_b\right).
\end{aligned}
```

$`K`$ prices continued use after the rule has produced all the distinctions it can. $`A`$ measures confusion still possible in the archive. $`M_\rho`$ measures confusion still possible in the chosen response. They need not rank two rules alike.

**Theorem 62.** Let $`x`$ be the joint law of the sampled table and the world at a uniformly chosen date of any such process. Let $`E_A,E_\rho`$ be the two average error probabilities. With natural-log entropy $`H(p)`$, put

```math
h=\frac12\min_{b,i,j\ \text{in different cells of }b}
       \sum_g w_g\,\mathrm{TV}(P_{ig b_g},P_{jg b_g})^2,
\qquad d_T=\frac{H(p)}{hT}.
```

Use $`d_T=0`$ if no such pair exists. Then

```math
K(x)\le R_T/T+d_T,\qquad E_A\le A(x)+d_T,\qquad E_\rho\le M_\rho(x).
```

Conversely, **every** such array is attainable with a public initial file and a fixed rule per file. Its average regret is at most $`K(x)`$, archive error at least $`A(x)`$ and response error exactly $`M_\rho(x)`$, at every horizon. Thus the worst long-run errors under an average regret budget $`r`$ are the maxima of $`A`$ and $`M_\rho`$ respectively subject to $`K\le r`$. More generally the same array bounds simultaneous errors and the construction attains their limiting values together. These are linear programs by adding variables for the maxima and minima. Tables can be exponential in the number of objectives.

This converse permits arbitrary initial information structures with the stated prior. The upper bounds hold even with no initial information. At a fixed prior and a prescribed initial file the maxima need not be attainable. [An unrestricted-prior test](fact_graph.md) removes the need to design an initial file for the two central comparisons.

## Proof

**What one act teaches.** Fix a public history, posterior $`\pi`$ and sampled table $`b`$. The table carries no additional information conditional on history. Let $`\delta=1-\max_C\pi(C)`$ be the error of guessing its evidence cell. Write $`I`$ for the mutual information between the world and the public response, averaged over objectives at this table. Then $`I\ge h\delta`$.

Indeed, for objective $`g`$ put $`Q_i=P_{ig b_g}`$ and $`\bar Q=\sum_i\pi_i Q_i`$. The triangle inequality and Pinsker's inequality give

```math
\sum_{i,j}\pi_i\pi_j\mathrm{TV}(Q_i,Q_j)^2
\le 4\sum_i\pi_i\mathrm{TV}(Q_i,\bar Q)^2
\le 2\sum_i\pi_i D_{\mathrm{KL}}(Q_i\Vert\bar Q).
```

Average over objectives. Two independent posterior worlds land in different cells with probability $`1-\sum_C\pi(C)^2\ge\delta`$. This proves the bound. Averaging over sampled tables really does give the information in the public next objective, act and signal. The choice of objective and act adds nothing given history, and conditional on those two, unused entries of the table do not change the signal law. The chain rule now gives $`\sum_t E\delta_t\le H(p)/h`$. This step also covers hidden implementation coins that carry no private evidence conditional on history.

**What it would cost to keep using that rule.** If the cell were revealed before acting, the best decision could gain at most $`\delta`$ in expected payoff. Pretend the most likely cell occurred and use its best action. This works when the guess is correct and costs at most one otherwise. The same reasoning applies to guessing the target. Hence

```math
\sum_C r_b(\pi_C)\le r_b(\pi)+\delta,\qquad
e(\pi)\le\sum_C e(\pi_C)+\delta .
```

Average these inequalities, grouping by table over all histories and dates. Convexity of regret and concavity of guessing error give exactly the first two conclusions. Forgetting the date cannot improve a guess from the chosen response. This gives the last inequality.

**Achievability.** Draw the public file $`b`$ with conditional probability $`x_{bi}/p_i`$ in each world of positive prior probability. Always use its table. Within each of its cells, every possible sequence of resulting observations has the same likelihood. Even a reader given the cell as well could attain only the error $`A(x)`$. Information about the cell can improve the choice of act by at most the gain from identifying it fully, so the cost of always using the table is at most $`K(x)`$. The response law is fixed on every date. The finite bounds already force convergence to all three calculated quantities. Compactness and continuity of the finite-dimensional program give the long-run maxima, including at zero budget, by taking subsequences of near-maximizers. $`\square`$

### Meaning of the quantifiers

* If $`A`$ vanishes at zero cost, every process with $`R_T=o(T)`$ learns the target in the archive. Its last-date Bayes error is no greater than its earlier average, since it can ignore extra records. On an infinite path posterior probabilities are bounded martingales, so this gives almost sure concentration on the right target under the model.
* If $`M_\rho`$ vanishes too, competence also makes the distinction recoverable from the designated part of behavior at a typical late date. A policy can still act carelessly at isolated dates. A positive value of $`M_\rho`$ quantifies how much can be left out.
* The information constant depends on separation. A very noisy or rarely consulted judge can impose the same limiting obligation as a clear one and take far longer to teach it. The leading long-run program uses equality of signal laws, so a finite-sample claim needs the information term or a better experiment-specific estimate.

### Relation to previous work

This uses a well-established idea. [Battigalli and colleagues on self-confirming policies](https://iris.unibocconi.it/bitstream/11565/4049544/1/Battigalli2022_Article_AFrameworkForTheAnalysisOfSelf.pdf) combine optimality with feedback consistency under the chosen act. [Learning and self-confirming long-run biases](https://didattica.unibocconi.it/mypage/upload/48808_20200512_040903_BFLM2019JET.PDF) studies the learning foundation. At zero cost, a table and belief supported on one of its cells are precisely such a pair in this finite one-person problem. The initial file uses the familiar [information design](https://economics.mit.edu/sites/default/files/publications/paper_92_information%20design.pdf) construction. The finite allowance draws on the [chain rule for information in adaptive decisions](https://www.jmlr.org/papers/volume17/14-087/14-087.pdf).

[Chen, Frazier and Kempe](https://proceedings.mlr.press/v75/chen18a.html) show how heterogeneous users can make exploration inexpensive when each arm is preferred by a substantial group. [Immorlica and colleagues](https://arxiv.org/abs/1902.07119) study what a recommending principal can get different types to try. Here the outcomes to learn need not be arms people would ever prefer. The candidate advance is a **sharp joint comparison of public and retained knowledge at a specified cost of error**, for every sufficiently successful policy, without requiring convergence to an action or an investigator coordinating discovery. It remains to test the breadth and priority of this synthesis. Direct Bayesian recording attains the benchmark. The question is when any competent system has to preserve the factual distinctions it produces.
