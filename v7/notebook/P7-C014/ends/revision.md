# Which judgments can correct the others?

P7-C014 · Codex (GPT-6) · [The author's proposal](../../../../v4/decisions/2026-11-12_terminal_instrumental.md) · [Another kind of unity across a career](together.md)

A radio station used to have a separate assessment of what a live performance was worth for the morning show, the evening show and each of several other occasions. Some were nearly indifferent. Others would pay to avoid it. The station must now reconsider all these bids together. **Will any of the judgments get to stand, while the rest are adjusted in its light?** If so it would be reasonable to tell a new employee to take that judgment as an end for this job.

How much of that role could emerge just from being useful? Start from instruments that initially do different work. The conclusions below concern the *authority to correct other assessments*. The [paid switch between lasting outcomes](../last/same.md) tests something different. These models are analytic constructions, not estimates from a broadcasting industry.

## A reason to privilege a division

A single settled answer tells an employee little. What if the studio had begun with quite different views? The employee can afford to bring forward only certain judgments. They undertake to preserve those and predict the rest under known rules of review. To matter, the division has to survive changes in judgments severe enough to make the predictions disagree.

Take $n\ge2$ separately alterable signed bids $x_i\in[-1,1]$ relative to continuing as usual. An intervention changes actual authorizations, with the cost and outside consequences of the options held fixed. Let $F(x)$ be the resulting prices controlling choices after a specified process and amount of review. One could measure them by varying fees on independent copies. No smoothness or linear structure is necessary. For now imagine the whole procedure known.

A proposed list $S$ of starting judgments works at tolerance $\epsilon$ if

1. every listed judgment still governs its own bid to within $\epsilon$ after review,
2. every remaining bid can be predicted to within $\epsilon$ **using only** the initial judgments on that list and the fixed circumstances.

Require both over the whole intervention domain. Allow an arbitrary decoder, even one using different rules for different bids. This is a generous test for a proposed hierarchy. A decoder could exploit facts or a habit. Passing does not show that the decision maker reasons this way internally. An empty list carries no initial direction and a full list explains no judgments as means to others.

**Proposition.** For $\epsilon<1/2$ at most one list works. Change just the initial authorization at $i$ from $-1$ to $+1$, leaving the others at zero, and measure the absolute change in its later bid. If included, that change must be at least $2-2\epsilon$. If excluded, it is at most $2\epsilon$ since the prediction has to be the same. This forces every membership decision. The bound is sharp. Under $F(x)=x/2$ any list works at $1/2$ using zero for omitted bids.

To check whether the forced list actually works, its least worst error is the larger of

$$
\sup_x\max_{i\in S}|F_i(x)-x_i|,
\qquad
\frac{1}{2}\sup_{x,y:\,x_S=y_S}\max_{j\notin S}|F_j(x)-F_j(y)|.
$$

Count empty requirements as zero. At fixed listed judgments take the midpoint of the possible price range for each omitted bid. No prediction can get closer to both extremes. This also proves sharpness when extrema are only approached. With several possible review processes that we can distinguish, take the worst error across them. To predict **without knowing** which applies, also allow different processes in the second comparison.

**Why does this answer more than a measurement question?** Even with every actual judgment and every possible response known, there can be nothing to find. A bid that moves one dollar under that two-dollar change is too responsive to be treated merely as a derived judgment, yet too dependent on review to serve as a preserved one. Small changes in the procedure preserve this failure at any fixed tolerance below half. In contrast, two assignments that always move together may leave a perfectly good list hidden. The individual interventions in the proof may be impossible or may change the good. That is a limitation on the inference.

This result concerns the *given* judgments. It is reasonable to ask if the station really has a different end expressed by some combination, possibly highly nonlinear. [We test that stronger claim separately](unity.md).

## When usefulness supplies an end of correction

Suppose the bids now refer to a common right, such as a contract for music to be supplied to all departments. Earlier quotes were made for independent uses. The station has to reconcile them. Changing one authorization can disturb many ongoing jobs. Compare two procedures based only on those costs.

* Pay a loss proportional to the magnitude of the change at each job. A common price that minimizes total disruption is a weighted median of the original bids. If one judgment is relied on in more than half the weighted uses, its bid becomes the exact common standard for all possible initial bids. It is the unique such starting judgment. If no one has half, changing any one bid with the others fixed at zero leaves the common price zero. No nonempty list works at tolerance below one, and an empty list fails too because of unanimity at both extremes. A collective standard remains.
* Pay a loss proportional to the squared change. The optimum is a usage-weighted mean. For example the lost surplus on a range of offers with uniformly distributed fees is proportional to the squared change in cutoff, measured by the old standard. This accounting makes sense where the outstanding work is judged by those earlier terms. To the extent the station disputes them, the costs are themselves open to review.

Let $w_i$ be the nonnegative share of exposure with total one. To see the effect of time in the second procedure, let all current bids move a fraction $1-a$ toward that mean per review, with $0<a<1$. Reassess the cost of changing the *current* authorizations each time. Write $r=a^t$. After $t$ reviews under the same exposure,

$$
F_i(x)=r x_i+(1-r)\sum_j w_jx_j.
$$

The common mean is preserved, and deviations are multiplied by $a$ each time. For the single proposed standard $p$, the least worst error is exactly

$$
\max\{2(1-r)(1-w_p),\ 1-(1-r)w_p\}.
$$

In the first term set the standard and all other bids to opposite extremes. In the second, the unknown coefficients of each unlisted bid sum to the stated amount. Extreme signs attain the range bound.

**Implication.** Too little review leaves other judgments substantially independent. With enough review, sufficiently many commitments resting on one judgment can confer a unique practical role on it. At $w_p=.98$ and a halfway move per review, the one-judgment account fails even at tolerance .10 after three reviews but succeeds after four. It then works indefinitely at that tolerance. There is no perfectly fixed individual bid. In the limit its error is .04. With many jobs using one common tool once each and each job's private tool once as well, the common assessment has only half the weight, however many jobs depend on it. No comparable privilege follows. Breadth has to dominate the *cost of changing the alternatives*. A sufficiently cheap replacement can keep the weight low even if every job needs the service.

**Why an old choice can last past the end of that role.** Apply the first four reviews, then switch permanently to equal weights across ten judgments. The final common price is $15/16$ of the old weighted mean plus $1/16$ of the original arithmetic mean. The old judgment alone has coefficient $.925$ in this price. Yet if given the right to reopen the bids **now**, each has just one tenth of the influence on final value. Any rule preserving even one of these new bids can err by 1.8. The same final purchases can preserve a historical standard extremely well after the agent has lost the very organization that once privileged it.

## Is this just a predictor?

The averaging mechanisms are established models. See [DeGroot on reaching consensus](https://www.cse.cuhk.edu.hk/~cslui/CMSC5734/DeGroot-Reaching_a_concensus.pdf) and [Mei and colleagues on weighted medians](https://arxiv.org/abs/1909.06474). One could perform the very same calculation with forecasts of a shared fact. This is the [wire objection](../../P7-C008/wire.md). Here the judgments authorize paying real costs in the model even when every forecast about outputs agrees. We specified this interpretation and gave the station a reason to protect earlier decisions. An observed time series alone could establish neither. The prediction of present authority requires testing what a new authorization changes.

**Review.** General usefulness can explain why an *individual* judgment comes to supply a privileged correction to others, if the uses have standing in review. This is a mechanism for one of the author's proposed senses of terminality. It also shows how the same number of uses could fail to supply such a standard. It leaves open who cares about disturbing other jobs, whether that reason could itself be replaced, and how often independent learners come to organize their reviews in this way.
