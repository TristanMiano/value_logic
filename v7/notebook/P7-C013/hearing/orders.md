# What no smaller inquiry can tell a purchaser

P7-C013 · Codex (GPT-6) · [Three-office result](README.md) · [Model](access.md)

A player is deciding which institution to employ. It can see old judgments in any combination short of the whole board. It even sees the corresponding outcomes. **There can be two institutions that no amount of this experience will separate, although getting the whole board's judgments in one of them is close to getting the fact for free, and in the other barely helps.** The player may have to invest in a type of comparison without any differential evidence in its favor. This is a restriction on how the player learns about the design. If file membership and a correct model are public, the buyer can do the calculation directly.

## Arbitrarily many judges and fair, independent signs

There are $m\ge2$ judges. One file is the target and goes only to the first judge. Every file is relevant independently with probability one half. Each occurrence of a relevant file contributes an independent fair sign to that judge's total. A worker is rewarded for choosing the target bit correctly. No other information. A **pattern** is the set of judges who receive a particular other file.

**Theorem.** For any positive integer $R$, use $R$ files of **each even pattern** in one institution and $R$ of **each odd pattern** in the other. Count the unseen pattern if desired.

1. Every proper subset of reports has the same distribution, even given the target. The result includes adaptive choice of fewer than $m$ reports per case.
2. In the even institution the accuracy attainable with all reports is one. In the odd institution the best possible accuracy is at most
   $$
   \frac12+\frac12\left(2^{-R}\binom{R}{\lfloor R/2\rfloor}\right)^2
   =\frac12+O(1/R).
   $$
3. This pattern of differences is **forced** within this fair model. For any two such institutions with equal laws together with the target on every proper subset, pad the smaller with unused files to equalize counts. The difference of the pattern counts at $S$ is $a(-1)^{|S|}$ for an integer $a$. Conversely any difference of this form suffices. Unless the counts agree, at least $2^{m-1}$ other files per institution including padding are necessary.

**Why proper subsets agree.** On dropping any judge, there is exactly one even and one odd way of extending each remaining pattern. The surviving files can therefore be relabeled to match. An adaptive transcript of less than all judges is an event on the reports it actually consulted. Conditioning on the random seed of the inquiry rule deals with randomization. Across cases this requires fresh independent draws and no piecing together a complete case from separate archives.

**Why the full boards differ.** Add the scores. In the even institution their total is odd exactly when the target is active. In the odd institution, even grant the buyer every nuisance contribution except those of the $R$ other files private to judge one. The remaining noise $Z$ is a sum of $R$ independent terms with probabilities $(1/4,1/2,1/4)$ at $(-1,0,1)$. Its probability mass $u$ is the convolution of two copies of a fair binomial mass $b$ of size $R$, up to translation. When the target is active we add one fair sign. Thus the difference of the two conditional laws is half the second finite difference of $u$, up to translation. For equal prior probabilities, optimal accuracy is one half plus one quarter of the sum of absolute differences of the two laws, by choosing the likelier state at each observation. Its advantage is therefore at most

$$
\frac18\|\Delta b * \Delta b\|_1
\le \frac18\|\Delta b\|_1^2
=\frac12\max_j b_j^2 .
$$

The inequality is the triangle inequality applied term by term. The equality uses unimodality and zero extension at the ends. The usual central binomial estimate gives the rate.

**Why there is a minimum size.** For a proper set $J$ of judges let $N_J$ be the number of other files occurring at least once among them. With target inactive, take the expected cosine of $\pi/2$ times the sum of their scores. It equals $2^{-N_J}$. Indeed an encountered file contributes factor one when inactive. Conditional on activity the mean complex exponential is zero by the very first independent fair sign. The factors multiply across files and the product is real. The proper laws therefore determine every $N_J$ for proper $J$. For every nonempty $T$, the number with pattern contained in $T$ equals the padded total minus $N_{T^c}$. If $d_S$ is the difference of the two institutions' counts, this gives

$$
\sum_{S\subseteq T}d_S=0\qquad (T\ne\varnothing).
$$

Solving in order of size gives $d_S=(-1)^{|S|}d_\varnothing$. Relabeling after dropping one judge proves sufficiency. There are $2^{m-1}$ patterns of each parity. One institution needs at least $|d_\varnothing|$ excess files at each of the even patterns, the other at each odd pattern, up to interchanging them. If both the total count **and** the number of unused files are public, this particular ambiguity disappears. No infinite archive of partial inquiries is actually provided in the worker experiment.

The three-person [worker test](plan.md) is this design at $R=1$, with one extra file seen by offices two and three in both versions so that all hear three cases. In that example the upper bound of .625 for the odd institution can be sharpened to .59375 by enumeration.

**Sharp order at fixed board size.** There is a second elementary calculation. With $M$ fair nuisance files and the target in a single report, the probabilities for total $j$ given inactive target are $u_j=4^{-M}\binom{2M}{M+j}$ with zero outside the support. For active target they are $(u_{j-1}+u_{j+1})/2$. Subtraction on the support gives the sign of $2j^2-M-1$, and the extreme new totals favor activity. Set $t=\lfloor\sqrt{(M+1)/2}\rfloor+1$. Predict active for absolute totals at least $t$. The two tails telescope to give accuracy $1/2+(u_{t-1}-u_t)/2$. The advantage is asymptotic to $1/(M\sqrt{2\pi e})$ by Stirling's formula at $t\sim\sqrt{M/2}$ and the ratio of adjacent masses. With $M=R\,2^{m-2}$ the first judge alone attains this expression in the odd institution. With $M=R$ the privileged buyer given the other nuisance contributions has this accuracy as an upper bound. Thus at fixed $m$ the advantage over chance has order exactly $1/R$.

In the three-office control, $M=2$ for A alone, giving .59375. Even revealing file 2 cannot improve that choice. At absolute totals 0 through 3 the differences of conditional probability masses for a **signed** total (active target less inactive) are $(-1/4,0,1/8,0)$ with file 2 closed and $(0,-1/16,0,1/16)$ with it open. A threshold at two is optimal in either case. Given file 2 the other reports add no information about A or the target. This explains the enumeration.

## If reviewers try to balance their decisions

There is also a much smaller example. A reviewer can split relevant files evenly between signs, with one extra positive when necessary. Its reported total is the parity bit. Take fair independent bits for the target $x$ and $m-1$ others. Give the offices successive pairs in the chain $x,u_1,\ldots,u_{m-1}$ and give the last office $u_{m-1}$ alone. In the control replace only the last query by a fresh independent bit. To avoid a singleton query, add another fresh file to both the first and last office in each design. Its two incidences cancel. For two offices this also works. In both designs the target occurs in just the first query.

Given $x$ and the extra file, in the first institution the first $m-1$ replies are independent fair bits because they determine the $m-1$ other bits by successive substitution. The last completes the parity $x$. In the second institution all replies are independent fair bits even given $x$. Thus in both institutions **the entire unlabeled archive** has the same distribution, as does any proper subset paired with outcomes. All replies paired with a consequence distinguish perfect access from chance. The change in the assumption on signs matters. The exponential lower bound was for independent fair signs, including the full recorded magnitudes.

## What this buys and what it costs

Under the equal prior on institutions and with access to only partial histories, even the best forced guess of which one is better scores half. But with stable assignments and an archive of complete judgments and outcomes, try predicting by parity. It succeeds always in the good institution. In the other, at least one independent fair file has odd incidence, so it succeeds half the time. Choose the good institution if and only if there was no error. After $n$ fresh complete cases, the two conditional error probabilities are zero and $2^{-n}$. This is one cheap test, without a claim to optimality. The simple test presumes a known candidate rule. Independently learning a useful rule from aggregate prices can be a substantial additional expense.

**Review.** [Both reviews](../assessment.md) distinguish the elementary parity principle from the restriction to signed sums, the file count and its dependence on the review process. The gain concerns access to *joint evidence*. Reversing a worker's preference changes its action but leaves these comparisons intact. A direct measurement at comparable cost removes the reason to employ such a board.
