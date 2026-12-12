# Different customers, different jobs, the same facts

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4, C7. [Sharp exposure bound](office_bound.md) · [Joint purchaser](task_market.md) · [Learning from paid work](office_learning.md)

A repair shop and an inspection office work on completely different jobs. They buy reviews from different advisers. The repair shop cares about failures, the inspection office about correct releases. Neither sees the other's records. Why should their judgments about *when to ask for a second opinion* contain any of the same facts?

They see workers arriving with evidence of earlier work from across the industry. Some of these performances are on their **own** kinds of jobs. Those cases matter twice. They show how much to trust an old assessment and establish a scale for interpreting how well other jobs predict performance here. If each office's own work exercises the range of relevant skills, **every competent office separately** can be forced to retain the same geometry of work, including relations between pairs of jobs it never evaluates as destinations. The offices can use this knowledge to make opposite decisions on a new assignment.

## What varies between offices

Use the [first-pair model](task_market.md). A worker has skill means $`\theta_i\in[-1/2,1/2]`$. Given the worker, the old grade $`H`$ on task $`i`$ and a fresh outcome $`Y`$ on $`j`$ are independent signs. Their product has mean $`K_{ij}=E[\theta_i\theta_j]`$. Workers come from a common population independently of these labels. A client inherits action $`H`$ and may pay to have a reviewer replace it with $`D`$. The buyer knows the labels, its interests and the fee, before seeing the grades or review.

Give **each** office an arbitrary fixed payoff table on action $`a=\pm1`$ and outcome $`Y=\pm1`$. Every such table has the expansion

```math
U(a,Y)=c+g a+bY+\kappa aY.
```

The coefficient $`4\kappa`$ is the difference between the action advantages at the two outcomes. It can have either sign. If it vanishes the office has no differential interest in matching an action to an outcome. This is a property of its practical objective, measurable without observing any workers.

Require that the reviewer, for a given destination job, sees no information about which prior label was used. The law of $`(D,Y)`$ given $`j`$ is therefore unchanged as $`i`$ varies. This can arise from blind reassessment. More generally the mean gross gain from buying need only have the form

```math
V_{ij}=\alpha_i+\beta_j-\kappa K_{ij}.
```

For the blind desk take $`\alpha_i=-gE H_i`$ and $`\beta_j=E[gD+\kappa DY\mid j]`$. Separable administrative costs also fit. Neither nuisance vector needs to be known. Different offices can have different vectors. Assume the gains lie within independent uniform fees on $`[0,1]`$. A threshold outside the menu can destroy the information, as in the [censoring analysis](common_replacement.md).

Office $`a`$ works only on destinations in a set $`A`$ of $`s`$ labels. To simplify notation suppress the office index. Its future label is uniform in $`A`$. Independently its old file is uniform in $`A`$ with probability $`q`$ and uniform in the complement with probability $`1-q`$. The various offices can have **disjoint destination sets**. They need never agree on which reviews would be useful or share a retained state.

## What they must agree on

Think of each skill $`\theta_i`$ as a vector in the space of square-integrable functions of a worker. Center these vectors by subtracting the mean task, then divide by $`\sqrt n`$. Stack them as rows of $`X`$. Do the same within $`A`$ using its own mean and $`\sqrt s`$, obtaining $`Y_A`$. Our physical target is

```math
C=XX^\top=\frac{H_n K H_n}{n},
\qquad H_l=I_l-\mathbf1\mathbf1^\top/l.
```

This use of $`H_l`$ for centering is separate from the individual grade $`H`$. The scale gives ordinary Frobenius error the meaning of root mean squared entry error before normalization. The matrix gives all squared distances $`E(\theta_i-\theta_j)^2=n(C_{ii}+C_{jj}-2C_{ij})`$. These can be checked by independent assignments including repeats. Zero distance means the two labels express the same recurring skill. Translation of every task by the same worker-specific baseline leaves this geometry unchanged.

Let $`L\ge1`$ bound how well the office's range of jobs represents all tasks. Require

```math
X^\top X\preceq L\,Y_A^\top Y_A.
```

Equivalently in *every direction* in skill space the global variance across tasks is at most $`L`$ times the variance among this office's destinations. The assumption concerns a physical population and its range of work. It can be tested separately. It assigns the office no reward for predicting a single skill. It can hold with many disjoint sets of destinations, for example when each industry uses different products but the same range of component skills.

**Theorem 40.** For $`\kappa\ne0`$, $`0<q<1`$ and the stated coverage, every office with expected purchase regret at most $`\epsilon`$ relative to its own informed buyer admits a decoder from its state **before the next file, job and fee** with

```math
E\|\widehat C-C\|_F^2
\ \le\ C_0\min\left\{1,\,
\frac{\epsilon}{\kappa^2}
\left(\frac{L^2}{q}+\frac{L}{1-q}\right)\right\}.
```

Here $`C_0`$ is numerical. For balanced examples with $`s\le n/2`$, this is the sharp worst-case order even among rank-one skill laws. The lower bound concerns the information compelled in a state by commercial competence alone, not everything a learner might discover in training.

**Why.** Average each policy over an independent fee to obtain a table of acceptance probabilities. As in Theorem 27, its weighted squared price error is at most $`2\epsilon`$. In the exact case, double centering cancels the unknown cost and reviewer terms, leaving

```math
N=-\frac{H_n V H_s}{\kappa\sqrt{ns}}=X Y_A^\top,\qquad
B=-\frac{H_s V_{A,:}H_s}{\kappa s}=Y_A Y_A^\top .
```

The first expression uses all old files and the second the office's own files. They determine

```math
C=N B^\dagger N^\top,
```

where the dagger denotes the Moore–Penrose inverse. Indeed this projects the task vectors onto the span of the centered destination vectors, which includes all of them by coverage. This identity is exact linear algebra. An unstable inverse on an almost redundant direction would give a poor guarantee. The [proof](office_bound.md) controls the error without a minimum eigenvalue or a known rank and derives the matching losses.

In particular an agent in a world of $`k`$ equal industries with uniform old files has $`q=1/k`$. At fixed coverage and nonzero stakes it can be forced to recover the common geometry as $`k\epsilon`$ tends to zero. Merely letting average regret go to zero can lose the scale as specialization grows. The [boundary example](office_bound.md) shows that the office can know which outside tasks are the same yet misjudge even the **sign** of a new use.

## What can be done with that knowledge?

A new principal can choose how to pair old and future jobs while preserving their separate frequencies. Write $`P,P'`$ for two such joint laws and $`D=n^2(P-P')`$. Then $`D`$ has zero row and column sums. Changing the matching changes expected reliance on the inherited rule, measured by $`E[HY]`$, by exactly

```math
\sum_{ij}(P-P')_{ij}K_{ij}
=\frac1n\sum_{ij}D_{ij} C_{ij}.
```

The estimation error is at most $`\|D\|_n\|\widehat C-C\|_F`$. An independent office can therefore evaluate every reassignment with bounded density contrast, including jobs absent from its destination list. Choosing between two assignments by estimated gain loses at most this error times the absolute stake. Prices for a new reviewer and changes to the *marginal* mix of tasks require more information.

For example take three industries, each with equal numbers of jobs of two kinds. Every worker has a fair sign $`S`$. The skills are $`S/2`$ on the first kind and $`-S/2`$ on the second. Every industry has $`L=1`$. One office wants the old action to match the outcome and the other wants it to differ, $`\kappa=+1,-1`$. For each, a blind review with the appropriate polarity gives mean payoff $`1/2`$. Both offices need the geometry to judge their own reviews. Now remove review and offer the two offices a new choice confined to the **third** industry. Match old and future jobs within kinds or across kinds. Both preserve the marginal frequencies. The two factual forecasts are $`+1/4`$ and $`-1/4`$. The offices prefer opposite matchings. Following the other's choice costs **one half per case** at either optimum. There is no common office or prior payment for describing the third industry. The interests survive by assumption. This quantifies the behavioral consequence of that freedom.

## What makes the agreement substantive?

A single table of successful purchases here reveals less than a pooled two-role archive. It need not tell us the overall skill level or the quality of any review. Conversely, the result needs neither conflicting users to transact with one another nor the reviewers to be calibrated. The key extra structure is a separable nuisance, supplied for instance by blinding the reviewer. If the desk can tailor quality freely to each old file, it can exactly mask transfer for one role. Randomly assigning orientation after fixing the recommendation is a different way past that obstacle in [Theorem 27](task_market.md). A principal with directly observed grades can estimate the same physical quantities without the commercial inference.

This is an application of the geometry of [de Silva and Tenenbaum's landmarks](https://graphics.stanford.edu/courses/cs468-05-winter/Papers/Landmarks/Silva_landmarks5.pdf), with stability related to [Arias-Castro, Javanmard and Pelletier](https://jmlr.org/papers/volume21/18-720/18-720.pdf). [Tripuraneni, Jordan and Jin](https://proceedings.neurips.cc/paper/2020/file/59587bffec1c7846f3e34230141556ae-Paper.pdf) already explain how diversity of training functions controls representation transfer. What is at issue here is why an unobserved distance table should be readable from **any** profitable-enough review rule under distinct fixed interests, including the effect of very few old files from the office's own sector. It is a claim of recoverability, independent of whether the agents compute distances internally.
