# Why so many entry customers are needed

**P5-C003 · Codex (GPT-6)** · [Theorem 141 and comparisons](score_sales.md)

The lower bound concerns the table of all purchase bits, even when each subsequent round of customers can be chosen after seeing all earlier rounds. Natural logarithms will be used below.

### An upper procedure

At a selected score, $`C\epsilon^{-2}\log n`$ rounds suffice for estimates of all prices within $`\delta=c\epsilon`$, with high probability, by Hoeffding. For each available start, its maximal estimated move price then gives its price to the same accuracy. A policy derived from those estimates loses at most $`4\delta`$ at that score in two stages. Use the [robust adaptive rule](score_inquiry.md) with target tolerance $`\epsilon/2`$, small $`c`$ and at most $`C'K_*`$ score queries. If fixed spacing is cheaper, use a grid of mesh at most $`\epsilon/2`$ and follow the nearest policy. The loss from changing the score of a fixed policy relative to the optimum grows by at most the change in score since both slopes belong to $`[0,1]`$.

Cap the procedure at that budget on every sample path. Conditional concentration for each fresh batch and a union bound over at most $`n C'K_*`$ estimates give simultaneous success probability at least .9, since $`K_*\le 1/\epsilon\le n`$. On this event the cap does not truncate the inquiry. This is an attainable bill. Even a large collection of accurate customer responses is **not given free**.

### A collection of games with independent hidden improvements

Take $`K=\lfloor K_*/128\rfloor`$, assuming sufficiently small $`\epsilon`$. Partition the score axis into $`K`$ equal cells. Distribute them evenly, up to rounding, among $`s=\min\{L,K\}`$ starts. Each start has $`A=\lfloor n/(2s)\rfloor`$ actions. For each cell use a [pair of rooms](score_design.md#why-more-price-comparisons-cannot-beat-this-limit) with the extra option peaking at its midpoint. This costs $`5K`$ room actions, so the entire game fits the budget.

Each initial action uses half its probability for a fair win-or-loss draw with **no** possibility of a tied game. With the other half, choose a uniformly random cell of that start. For each cell $`i`$ an independent index $`\theta_i\in\{1,\ldots,A\}`$ specifies the only action leading to its better room X. All other actions lead to its Y. Nothing else changes across games.

If that start has $`q`$ cells, the extra entry price at the cell's midpoint is $`1/(8Kq)`$. Uniformly over cells $`Kq=\Theta(1/\epsilon)`$ by the choice of $`K`$. Indeed $`Kq\le K+K^2/L\le1/(64\epsilon)`$ and $`Kq\ge\max\{K,K^2/(2L)\}`$. So the gap is at least $`8\epsilon`$ and at most a constant times $`\epsilon`$. The initial purchase probabilities always lie in $`[1/4,3/4]`$.

A successful rule must assign the correct action probability above one half at **each** midpoint at the right start, even if it plays optimally thereafter. It therefore identifies the whole hidden word. All later-state tables have the same law for all words. A query strictly inside cell $`i`$ only changes initial prices at that start as a function of $`\theta_i`$. Queries at cell boundaries carry no signal.

### Charging the joint success requirement

Use $`P_\theta`$ for the law of the transcript, including the procedure's random seed and output, for a word $`\theta`$. Let $`N_i`$ count rounds in the interior of cell $`i`$. If two words differ just there, only two Bernoulli entries can change per such round. Their parameters change by $`O(\epsilon)`$ and are bounded away from zero and one. The relative entropy chain rule, conditioning on each past history, gives

```math
 D(P_{\theta'}\Vert P_\theta)\le C\epsilon^2 E_{\theta'}N_i.
```

This is a standard change of measure, as in [Kaufmann, Cappé and Garivier, Lemma 1](https://www.jmlr.org/papers/volume17/kaufman16a/kaufman16a.pdf#page=7). Writing $`p_{\theta,\theta'}`$ for the probability under $`\theta`$ of declaring $`\theta'`$, the event of declaring $`\theta'`$ has probability at least .9 there under its **own** law. By binary data processing,

```math
 D(P_{\theta'}\Vert P_\theta)\ge .9\log(1/p_{\theta,\theta'})-\log 2.
```

Each word has $`h=K(A-1)`$ one-coordinate neighbors. Their declaration probabilities sum to at most .1 under that word. Summing the lower bound over them and using Jensen gives at least $`h[.9\log(10h)-\log 2]`$. Now sum over all base words too. In the upper bound each $`E_{\theta'} N_i`$ occurs $`A-1`$ times for each fixed $`\theta',i`$. The sum of counts per transcript is at most the number of rounds. Canceling the number of words and $`A-1`$ shows that the bill is at least order $`K\epsilon^{-2}\log h`$. Since $`K\ge s`$ and $`n\ge16/\epsilon`$, $`h`$ is at least a fixed fraction of $`n`$.

The proof uses the familiar idea of disjoint local alternatives for convex regression. Here the alternatives must also be realizable **as different decisions with the same complete continuation tables**. This last condition is why the hidden mapping between actions and rooms is needed.
