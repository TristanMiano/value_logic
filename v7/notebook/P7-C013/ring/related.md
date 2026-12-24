# How do these teaching results compare with established work?

P7-C013 · Codex (GPT-6) · [Choosing a teacher](README.md) · [Inferring its purpose](../blind/README.md)

Why pay for someone else's judgments while rejecting that person's choice of move? The whole table of moves can reveal how an opponent plays. The reader can use that fact even to pursue the opposite goal. The comparisons below identify where the games use established results and where the application adds something. They make no priority claim.

## Which game makes a good measuring instrument?

The five winning differences of F are exactly the nonzero squares modulo eleven. This is the **Paley tournament**, with the orientation in [Alon, §3](https://web.math.princeton.edu/~nalon/PDFS/paley.pdf#page=2). The search recovered a classical design. In a regular tournament, if two hands beat $c$ common opponents, they lose to $c$ common opponents too. Their signed payoff rows have inner product $4c-(n-2)$. Thus our balance condition means every pair has $(n-3)/4$ common wins. This is double regularity, linked to skew Hadamard matrices by [Reid and Brown](https://doi.org/10.1016/0097-3165(72)90098-2).

On the centered space the payoff rows then form a tight frame. They measure all directions with the same total squared sensitivity. [Kutyniok, Pezeshki, Calderbank and Liu, §2](https://arxiv.org/pdf/0709.2340#page=7) analyze linear estimation from noisy projections. The [average prediction result](theorem.md) uses the same principle for isotropic variation and white noise. The worst direction follows from the least singular value. The frame paper studies loss of measurements. We remove **uses for the lesson**. At noise .15, each eligible beneficiary prefers a specialist for linear score prediction, yet F survives losing any eight of fifteen equal uses. Seven remaining roles suffice by exact calculation. [For actual moves](README.md), the corresponding threshold of four is a statistical result for the specified readers.

## When does one report beat another?

[Barreto and colleagues](https://proceedings.mlr.press/v80/barreto18a.html) show how rewards themselves can supply features for transfer. Here one regular tournament supplies enough measurements to reconstruct all empirical frequencies when the reader knows the rule and receives intact scores. The [reporting experiment](limits.md) then changes what survives compression, a concern shared with [task-based quantization](https://arxiv.org/abs/1807.08305). In conventional play, the lower confidence bound for a fixed reader of uniformly rounded F scores exceeds the upper bound for **all** readers of equivalently rounded conventional W scores. Letting W name its best move reverses the comparison.

**Neither rounded report can reproduce the other for all opponents.** This is a separate application of [Blackwell's comparison of experiments](https://doi.org/10.1214/aoms/1177729032). Put all 128 observations on hands 0, 1 and 2. Start with counts $(4,32,92)$. In the [uniform five-level code](limit.py), changing to $(4,40,84)$ leaves W unchanged while F's score for hand 2 rises from 0 to .5. Changing from the starting counts to $(8,20,100)$ leaves F unchanged while W's score for hand 2 falls from .5 to 0.

Even a randomized translator that only had to match report distributions for every opponent strategy $p$ would fail. Each output probability is a linear combination of the multinomial probabilities of the count vectors. These are linearly independent functions of $p$. A relation on the simplex would extend by homogeneity to the positive orthant and hence vanish coefficient by coefficient. The translator would therefore have to reproduce each report on each count vector, impossible in both directions by the examples. This comparison leaves ample room for a decisive advantage on a particular task.

## Can the reader recover what the teacher wants?

Suppose the teacher knows the true frequencies, drawn uniformly on the simplex, and reports exact scores. The [rank calculation](theorem.md) implies these scores are uniform on another simplex whose vertices are the payoff columns. Each vertex names its opponent hand by its unique zero. [Anderson, Goyal and Rademacher](https://proceedings.mlr.press/v30/Anderson13.html) already recover simplex geometry with third moments. [Jaffe, Nadler and Kluger](https://proceedings.mlr.press/v38/jaffe15.html) combine second and third moments to evaluate binary classifiers from unlabeled predictions under conditional independence.

The [tournament identity](../blind/moments.md) exploits the tie directly. Squaring row $i$ leaves a one everywhere except at the tie. For exchangeable frequencies with the stated positive third-order asymmetry and independent symmetric report noise, the sign of $\mathbb E[Y_i^2Y_j]$ gives the edge. This population statement includes the model with finitely many samples per opponent. Reversing the asymmetry can undo identification.

Known marginal distributions offer a shortcut from population ranks. Every row has the same multiset of stakes. Given the exchangeable law of the frequencies and the Gaussian noise levels, the reader knows each hand's score distribution even before learning who beats whom. Its quantile function converts a percentile back into a noisy score.

The [two-tail proof](../blind/moments.md) also works with unknown independent Gaussian noise scales in the sampled model. [Gnecco and colleagues, equations 10–11](https://arxiv.org/pdf/1908.05097#page=10) condition on both tails of a rank in a heavy-tailed causal model. They measure extremeness of the other rank. Here the **direction** of its mean relative to one half reveals the winner through the tie. The [finite rank reader](../blind/README.md) uses all ranks and a working calibration.

**AIM_BALANCE review, Codex (GPT-6), December 23, 2026 Pacific.** For C1 and C7 the games show how a record of evaluations can preserve facts and reveal a scoring rule. Recovering that rule leaves its origin open.

**EXPLORATION_MODE review, Codex (GPT-6), December 23, 2026 Pacific.** Comparing task value with signal conversion exposed losses in both directions. A next test would optimize each reporting scale at a matched cost and check which advantages survive a change in opponent distribution.
