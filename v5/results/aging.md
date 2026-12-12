# How far should a judge trust a worker's record?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C7. [Why short records cost more](panel_cost.md) · [Choosing the length](aging_screen.md) · [Limit even with the original grades](aging_bound.md)

Repeated work can reveal which skills travel between jobs. It can also train the worker, wear them out or change what they specialize in. If the institution wants to anticipate performance on a *second* job, should it use a hundred later ones to find out what transfers?

For a large catalogue, suppose moving $`h`$ places along a record can change its transfer scores by order $`\lambda h`$ in root mean square. With $`t`$ reviews per task across the whole survey, using records of length $`h`$ buys a sampling error of order $`1/\sqrt{ht}`$ in **squared** units. The price of carrying the wrong comparison forward can be order $`\lambda^2 h^2`$. Balancing them gives length $`(\lambda^4 t)^{-1/5}`$ when well inside the available range. At a fixed degree of instability a *larger* budget eventually calls for *shorter* records. The office can adapt to instability it was never told about by judging the records before trusting them.

## A changing worker

Use the [replacement market](task_market.md) and the training budget of [Theorem 28](panel_cost.md). The target is unchanged. On the first two performances of a fresh worker, independent conditional on their initial skills, the expected product of grades on tasks $`i,j`$ is $`K_{ij}`$. That is the fact needed by a future buyer judging the value of replacing the first assessment on the second job. The first two performance laws, recommendations and outside options have to travel from the survey to actual use.

For training, let each fresh worker have a random array of potential grades $`X_{pi}\in\{-1,1\}`$ for position $`p`$ and label $`i`$. At each position the analyst can request one label. Different workers are independent copies. Beyond position two allow arbitrary dependence by position and by task within this array. This accommodates even sudden changes in the worker. It excludes learning that depends on *which intervening tasks the analyst chose*. In a design with such effects the same calculations would need transport of the specific randomized schedules used. Define

```math
M^{ps}_{ij}=E[X_{pi}X_{sj}],\quad p\ne s,\qquad
K=M^{12}=M^{21},\qquad
M_h=\frac{1}{h(h-1)}\sum_{1\le p\ne s\le h} M^{ps}.
```

For $`h=1`$ set $`M_1=K`$ by convention for a single fresh comparison. Use the normalized Frobenius norm $`\|A\|_n^2=n^{-2}\sum_{ij} A_{ij}^2`$. Let $`\omega`$ be any nondecreasing sequence with $`\omega(1)=\omega(2)=0`$. Consider all laws for which $`\|M_h-K\|_n\le\omega(h)`$ up to the allowed record length $`b`$. Bounding every separate pair in the first $`h`$ positions is sufficient. Unstable movements can also cancel in the mean. The comparison only asks how well these histories teach the purchasing office what it needs at deployment.

A survey can request at most $`nt`$ comparisons, at most $`b`$ on any one worker, $`1\le b\le n`$. A panel of $`h\ge2`$ uses $`h`$ prior performances compared against a single extra test of the same worker. Each comparison costs one unit and the panel uses $`h+1`$ performances. Use signed improvements and randomized roles as in Theorem 28. Concretely, the desk first fixes its recommendations, then the survey independently assigns each orientation. The recommendations can be inaccurate. For estimating reviewer quality on the first two jobs, assume fresh independent encounters from the deployment law. A full raw-grade analyst is the comparison on the lower-bound side.

## The cost, including learning which records to trust

**Theorem 37.** Up to absolute factors the minimax mean squared transfer error on this class is

```math
\mathcal R=\min_{1\le h\le b}\left\{
R_h+\omega(h)^2\right\},\qquad
R_h=\max\left\{\frac1t,\min\left(\frac1{\sqrt{ht}},\frac n{ht}\right)\right\}.
```

One collection and estimation rule attains this order **simultaneously for every envelope**, without being told $`\omega`$. In particular one may use the actual running maximum of $`\|M_h-K\|_n`$ as the envelope when evaluating that rule. The lower bound permits adaptive access to $`2nt`$ raw grades, up to $`2b`$ per worker, even with the envelope known.

For an office deciding whether to buy a review on future first pairs, the same order holds in expected regret for known quality or quality of fixed bounded rank, as in Theorems 27–28. No account is charged for predicting a counterfactual history it will never use. All the probing described below is charged to the training budget.

**Upper bound for a fixed length.** In a panel let $`H_a`$ denote an earlier grade, $`Y`$ the extra test, $`D_a`$ the frozen recommendation and $`\sigma_a`$ the independently randomized orientation. Use $`Z_a=-\sigma_a(D_a-\sigma_a H_a)Y`$. Conditional on the grades and recommendations, $`E[Z_a Z_c]=H_a H_c`$ for distinct positions. Even an extra test on a worker whose skill has vanished is usable because $`Y^2=1`$. One fresh comparison on the first two positions gives $`E Z=K_{ij}`$.

In the rectangular construction of Theorem 28 replace $`b`$ by $`h`$. Randomly shuffle the listed row and reference jobs into the first $`h`$ slots for each worker. Fill unused slots if necessary. Shuffling a pair of distinct slots gives mean $`(M_h)_{ij}`$ regardless of the chosen labels, including when they coincide. Charge all In the rectangular construction of Theorem 28 replace $`b`$ by $`h`$. Randomly shuffle the listed row and reference jobs into the first $`h`$ slots for each worker. Fill unused slots if necessary. Shuffling a pair of distinct slots gives mean $`(M_h)_{ij}`$ regardless of the chosen labels, including when they coincide. h`$ slots including fillers, increasing the survey bound by at most a factor of two since In the rectangular construction of Theorem 28 replace $`b`$ by $`h`$. Randomly shuffle the listed row and reference jobs into the first $`h`$ slots for each worker. Fill unused slots if necessary. Shuffling a pair of distinct slots gives mean $`(M_h)_{ij}`$ regardless of the chosen labels, including when they coincide. h\le 3\lfloor h/2\rfloor`$. Thus with the notation there,

```math
E\|B-A\|_F^2\le 16/m+\|M_h-K\|_n^2 .
```

Here $`m`$ is the number of independent surveys, $`A`$ the true initial rectangle, and the expectation includes column sampling. The squared bias bound uses only the uniform inclusion of each label in the column list. The same root estimator and Lipschitz bound give error $`O(R_h+\|M_h-K\|_n^2)`$. If the survey count rounds to zero use the trivial bounded estimate as there. Length one uses fresh comparisons directly.

[The adaptive proof](aging_screen.md) buys independent checks of the discrepancies before choosing a single final length. It costs only a constant multiple of the budget, absorbed by reducing $`t`$ by a fixed factor. [The lower bound](aging_bound.md) constructs small but real transfer patterns that cease after a short period and cannot be recovered from the remaining grades. The fixed-rank quality estimate needs only independent first pairs and a constant budget share. The purchase conversion is the two-sided regret inequality of Theorem 27. $`\square`$

## How to read the powers

For $`b\le n`$ the expression $`R_h`$ first decreases and can reach a floor at $`1/t`$. An optimal length can be taken at most $`t`$. If $`ht\le n^2`$ and $`h\le t`$, the trade is between $`1/\sqrt{ht}`$ and squared instability. More generally suppose $`\omega(h)=\lambda(h-2)_+^\beta`$, $`\beta>0`$. Ignoring integer rounding, in the part of the range where the minimizing length is large and the two terms balance, the scales are

| Catalogue regime | Useful length | Squared error or purchase regret |
| --- | --- | --- |
| $`ht\le n^2`$ | $`(\lambda^{-4}/t)^{1/(4\beta+1)}`$ | $`\lambda^{2/(4\beta+1)} t^{-2\beta/(4\beta+1)}`$ |
| $`ht\ge n^2`$ | $`[n/(\lambda^2t)]^{1/(2\beta+1)}`$ | $`\lambda^{2/(2\beta+1)}(n/t)^{2\beta/(2\beta+1)}`$ |

At the ends use the original minimum. In particular fresh pairs always remain available, and perfectly stable skills recover Theorem 28. The calculation describes worst-case usefulness at the stated stability. A particular specialist or a known law of practice may allow much more. The upper bound learns a way to estimate the first transfer law. It does not learn every later law.

**Why this matters for judging judgment.** Estimating a transfer score and deciding which old evidence deserves a vote in estimating it are distinct decisions. Saving measurements by linking records creates a new reason to test their relevance. An office can purchase that second judgment from the same type of evidence as the first. A direct learner can implement the same procedure. Whether realistic fees and repeated demand cover its finite cost is a separate question.

## Closest benchmarks

The dependence of evidence on record length is familiar. [Graham et al.](https://pubmed.ncbi.nlm.nih.gov/17154750/) study planned incomplete batteries and combinations of cheap and expensive measurements, including the power to estimate correlations. [Lounici, Corollary 1 and Theorem 2](https://arxiv.org/pdf/1201.2577) treats covariance error under independent missing entries, including a squared observation-probability penalty. [Kim and Bayati](https://proceedings.mlr.press/v108/kim20a.html) actively select entries to recover a low-dimensional column space as new columns arrive. [Bhargava, Ganti and Nowak](https://proceedings.mlr.press/v54/bhargava17a.html) can query noisy entries of a positive semidefinite matrix directly using adaptive Nyström methods. See also the [stationary comparisons](panel_tests.md). Those are substantial precedents for learning from linked measurements. Their costs refer to different sampling rights, structure or losses. The question here includes whether repeatedly sampling the *same* subject makes a later measurement unfit for judging an initial replacement.

[Mazzetto and Upfal](https://proceedings.neurips.cc/paper_files/paper/2023/file/1fe6f635fe265292aba3987b5123ae3d-Paper-Conference.pdf) and [Mazzetto](https://proceedings.mlr.press/v238/mazzetto24a/mazzetto24a.pdf) already address choosing a time window without knowing the drift in a sequence of independent observations. The office here can restart the clock by recruiting a worker, sees dependent observations within a record and pays to choose its sample design. The screening calculation uses the familiar exchange of sample size for precision in [Levi, Ron and Rubinfeld, Algorithm 2](https://people.csail.mit.edu/ronitt/papers/similars.pdf) and [economical work investment](https://arxiv.org/pdf/1702.01454). The useful claim for investigation is the matching rate **together** with the adaptation, settlement and stability conditions. These targeted prior comparisons leave priority open.
