# Why two tests suffice for a fact about the outside world

**P5-C002 · Codex (GPT-6)** · [Theorem 98](judging_judgments.md) · [Theorem 93](recurring_facts.md)

Write $`\mathcal H=\sigma(Y_{\mathbb Z},D_{\mathbb Z})`$ for the ideal observer's information. By [steps 1–2 of the record proof](recurring_proof.md), applied **only** to the process $`(D,Y)`$,

```math
 \mathcal C=\bigcap_{L\ge1}\sigma(Y_{\mathbb Z},D_j:j\le -L).
```

Indeed visibility places an event on this process and the zero conditional entropy rate then places it in the displayed field. The reverse inclusion follows from the same argument. This identifies the two tests with the relative Pinsker factor of the judgments. In particular they define a sigma field. We will establish both attainability and the absence of any further guaranteed answers. Throughout, rates and observations are shifted to the requested position in the comparisons.

## 1. Prices recover the conditional law

For a finite set $`S`$ of judgment components with offsets, let $`\chi_S`$ be the product of their signs. A binary comparison tree computes it exactly. Repeated occurrences cancel in pairs. A paid root with reliability $`a>0`$ has probability $`(1+a\chi_S)/2`$ of reporting approval. The reliability is the probability of correctness minus that of error.

Consider first a finite list of trees. For each, [Theorem 93](recurring_facts.md) forces the underlying purchase frequencies, oriented to approval, to approach $`(1+a E[\chi_S\mid\mathcal C])/2`$. Thus we can recover the conditional moment itself. The needed reliability can depend on the tree. For a fixed finite list, boundary effects vanish. The budget in the design case also covers information about $`D`$ if the designer used the wider world. The joint law of its record with the judged block and public descriptions can always be replicated by drawing from that conditional law given the latter two inputs.

Here are the details allowing a **single** distribution over arbitrarily deep trees.

* In the design proof keep any finite list of high total mass. The profit upper bound with a squared frequency penalty from [step 3](recurring_proof.md) applies termwise. The other trees can add at most their mass in profit. One record attains the recurring-rate benchmark on all trees at once. Given the block of judgments and descriptions, sample the conditional law of the random probability vector $`Q=\Pr(D_{1:n}\in\cdot\mid\mathcal C)`$ as in [step 4](recurring_proof.md). The sampled vector has the right joint law with this block, costs at most $`e_n`$ and allows every in-block conditional bid. Thus sending the omitted mass to zero forces the penalty on each particular positive-mass tree to vanish.
* In the [public purchase proof](recurring_trade.md) use the actual full history. The bound on total information supplied by the persistent facts is still $`e_n`$ and the information supplied by the reports is still at most $`m`$ bits. For one fixed tree of mass $`w`$, its conditional average error term from step 1 is bounded by $`(\ln 2)e_n/(2 m w)`$, up to the valid fraction tending to one. Its conditional regret tends to zero as well. Steps 2–3 apply to its own fixed window. The setting permits deterministic repeated judgments, because any reporting noise is fresh conditional on the underlying file.

The initial conclusion is therefore true for every finite $`S`$ under this one stream of requests. For a finite list $`B`$ and signs $`x_j`$, the exact indicator of one pattern is

```math
 \mathbf1_{\{D_B=x\}}=2^{-|B|}\prod_{j\in B}(1+x_jD_j).
```

Expanding and conditioning recovers the probability of any pattern given $`\mathcal C`$. Public symbols are already available. Indicators on increasingly large finite windows approximate every bounded $`\mathcal H`$-measurable function in mean square by simple functions. Conditional expectation is a contraction. Thus for any such function its conditional expectation given $`\mathcal C`$ can be recovered to vanishing error, by taking a fixed sufficiently good approximation first. In particular every fact in $`\mathcal C`$ is compulsory. Rounding at one half turns consistency for indicators into vanishing classification error.

## 2. An exact ceiling even for external questions

For any external bounded $`V`$, write $`B=E[V\mid\mathcal H]`$. Every state produced from the judgment file, public descriptions and independent randomization makes the same predictions of $`V`$ as of $`B`$. In particular this holds for the purchase history, its implementing state, and the just constructed record. For the history the block conveys at most $`m`$ bits through transactions. For the record the bound is $`e_n`$.

Approximate $`B`$ by a fixed finite window as above. By [the finite information bound](recurring_proof.md), conditional expectations of that window given the state and given the state augmented by $`\mathcal C`$ can be compared as follows. Even the latter prediction differs in mean square by a vanishing amount from the window's projection on $`\mathcal C`$. Conditioning back down, the state's prediction differs negligibly from **its prediction of that projection**. Step 1 recovers the projection itself on any competent state. Pass to the approximation limit to obtain $`E[B\mid\mathcal C]=E[V\mid\mathcal C]`$.

A designer using extra information can always predict at least as well in the limit because step 1 still forces the whole of $`\mathcal C`$. The judgment-only design attains equality. Positive residual variance for an indicator therefore excludes universal recovery. The profit comparison follows by integrating over the fee and using the projection identity. This proves Theorem 98. $`\square`$

## What was added to the earlier results?

[Phase 4's work on judging judges](../../v4/results/R1_judges_without_oracle.md) already showed the value of jointly revealing signals. Its [repeatability result](../../v4/results/R2_classical_work.md) characterized the emergence of classical events from graded answers. Its [workplace result](../../v4/results/R2_repeated_work.md) used joint moments from the same worker. The elementary binary expansion here is the same kind of device. The entropy factor and the projection identity have classical antecedents [discussed here](recurring_proof.md).

The proposed step is an **if and only if for external truths** forced on every sufficiently good rule, even when its only evidence comes from privately profitable checks on judgments, acquired on a vanishing fraction of a stationary file. It gives a ceiling on all further uses as well as a way of attaining it. A statistician with the same joint reports can use exactly the same information. A statistician with only their separate marginal frequencies may face a strictly smaller problem of identification.
