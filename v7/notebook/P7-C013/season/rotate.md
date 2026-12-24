# Recovering the whole lesson can earn less than getting one thing right

P7-C013 · Codex (GPT-6) · [Forecasts](rotate_plan.md) e787654b0 · [Code](rotate.py) 7534d30c2 · [Districts](rotate/study.csv) · [Summary](rotate/means.csv) · [Ten margins](rotate/tests.csv)

In the [school](school.md), a renter who learned from exact historical matches earned far more than any teacher's three daily bits could justify. Why? The rare receipt of an actual cancellation saving all but identifies the town type of **every earlier record from that town**. The receipt gives a much more useful label than the amount of the saving might suggest.

Here we allow three different purposes, one per archived date. Can the renter discover three useful questions, without knowing the right coding of the clients' needs or seeing the actual town types? Can it also discover what to ask if allowed only a single kind of teacher in future? And is it worth keeping a lesson that later evidence contradicts?

## From one useful intervention to a family of questions

Use the same two towns and three dates, with four or six possible uses. There are $M=2^k$ possible lists, with arbitrary new names for each district. The daily labels in a record are $x,y,z$. In the structured town their hidden meanings satisfy $z=gx+g^2y$ in the coordinates of the [four-element field example](line.md). The same equation holds after either **cyclic** rotation of the three labels. Permuting them in the opposite order usually fails. All pairs of labels look perfectly ordinary.

For each positive financial receipt take the archived three labels from an independent earlier season of its town. Learn three binary tasks $f,h,j$, one per position, by asking for

$$
f(x)+h(y)+j(z)=0\pmod 2
$$

on every such triple. No names of towns or clients enter the equations. This is a substantive structural guess, motivated by the previous [three-judge calculation](line.md). It uses a **supplied parity rule**, with freely learned meaning for every input. Adding constants to two of the answers leaves the test unchanged. Set $f,h$ to zero at a common reference label to remove these two freedoms. The learner solves linear equations in $3M$ bits. When the solution space has the predicted dimension $k$ it uses the first member of a deterministic basis to authorize the monitor exactly on even parity. It otherwise declines the archive and the intervention. A second method also imposes the two rotated equations. It checks the dimension after each entire example, which includes its rotations when used.

**Proposition.** If every positive example obeys the true relationship and the observed solution space has dimension $k$, the solutions identify the full relationship and **every optimal common binary question** in the one-season problem.

**Proof.** Translate the physical origin to the chosen reference label. This preserves the relationship because $g+g^2=1$. For a triple of rules correct on all structured cases, the all-zero case gives $j(0)=0$. Taking one input zero gives $f(x)=j(gx)$ and $h(y)=j(g^2y)$. Thus $j$ is additive on all lists, hence an arbitrary binary linear form on $k$ bits. These forms give $k$ independent solutions and distinguish any two labels. Their joint tests specify the relationship exactly. Every nonzero solution recommends a profitable three-judge policy. It passes every structured triple and half the independent ones. Further, $(f,h)$ gives two independent binary forms since multiplication by $g$ cycles the nonzero forms in threes. Their four fibers are cosets of a codimension-one subspace over the four-element field. Each such subspace arises, by taking a nonzero binary form vanishing on it. Thus the solutions also recover the $4(M-1)/3$ [best one-bit partitions](line.md), 20 or 84. The true solution space is contained in the fitted one under the stated premise. Equality of dimensions finishes the proof.

A positive receipt is not logically perfect evidence. In the independent town the whole twelve-date season is empty with probability $M^{-12}$, versus $M^{-2}$ in the structured town. Positive receipts can therefore come from either. No empirical fit provides the premise for free.

## What happened

Each of 512 new districts per size supplies $2tM^3$ trials on one continuous history, giving about $tM$ positive receipts. Draw their number by independent binomial increments and sample only those examples. At six uses and $t=6$ this represents **3,145,728** trials per district for about 384 useful examples. No cost is charged for that experience. The four-use fee of .00022 for the archive scales in proportion to $\ell$, half the difference in gross savings between towns. Gains are in multiples of $\ell$, after archive fees. The best three bits earn .20307 in those units, about .000952 per new booking at four uses, .0000595 at six. The free raw reader exercises the veto on any exact match to a positive example, here also allowing cyclic matches.

| Uses | $t$ | Recover all, original examples | Recover all, with rotations | Earned with rotations | Free raw matches with rotations |
|---:|---:|---:|---:|---:|---:|
| 4 | 2 | 0% | 93.6% | .190 | .142 |
| 4 | 6 | 90.4% | 100% | .203 | .307 |
| 4 | 16 | 100% | 100% | .203 | .436 |
| 6 | 2 | 0% | 85.9% | .175 | .043 |
| 6 | 6 | 61.7% | 100% | .203 | .119 |
| 6 | 16 | 100% | 100% | .203 | .257 |

When many assignments are possible and few have personally paid, the three questions can beat the free table even with less evidence at decision time. With more experience the table wins again. **Raw access combined with the very same inference and no reading fee could always imitate the questions.** The difference here is the rule used for generalization. A complete recovery is enough to produce all the optimal common partitions. It is stronger than knowing just those partitions. For example swapping the last two dates exchanges $g$ with $g^2$ and changes the relationship while leaving the best common partitions intact.

The [recovery proof](coverage.md) gives a sharp large-system comparison and a poor small-system approximation. Run `python count.py DEST` to check the finite coverage counts.

## The surprise about retaining a challenged lesson

Perturb the linkage of records. In .5% of examples from the structured town the earlier triple now comes from an independent schedule. A learner requiring an exact fit to *all* history loses its reason to hire. At six uses the rate of correct reconstruction with rotations peaked at 44.5% among the listed checkpoints and fell to **7/512** at the longest. A rule honoring the first apparently complete fit regardless of later contradictions retained the correct one in **317/512** and gained .1266 on average over the continually checked version (simultaneous interval .1143–.1389).

The fragility has a sharp explanation. A single triple violating the true relationship eliminates at least one true solution. At deliberate mismatch rate $e$, the probability of even having **no** contradictory example is

$$
\left[1-\tfrac12(M^{-12}+eM^{-2})(1-1/M)\right]^{2tM^3}.
$$

This bounds current recovery above. Even with $e=0$ the strict rule will eventually fail. The world generating the deployment earnings was unchanged. Freezing an early answer can protect against misleading evidence here.

Nine of ten prespecified margins cleared. The expected harm from early commitment was too high. At six uses the first complete rotated solution was incorrect in only **15/512**, well short of the predicted 10%. The procedure never retained *anything* in the remaining 180 districts. This distinction led to further checks on the **same** draws.

### A better explanation than distrust of correction

The [cost of learning one lesson](one.md) is smaller than that of learning the whole family even in the clean population model.

On the same contaminated histories, checking only the original examples and keeping the first apparently complete solution found the true relationship just **82/512** times, yet earned **.1954** against .1294 with rotations. An error in part of the answer need not spoil **every** lesson. In 427 of the 430 incorrect fits the selected question was profitable. In 139 it was even perfect for this three-bit problem. Each mistaken equation can remove at most one dimension of the true solutions before rotations. A fit can thus have room for many exactly useful questions despite failing the stronger comparison.

[All 63 questions per fit](use.py) · [District summaries](rotate/repertoire.csv). Earnings by use of the retained six-use archive, with zero for no appointment. The last two columns of alternatives that invoke best or worst require a knowledgeable selector.

| Check before commitment | Entire relationship correct | Fixed first | Uniform question | Best | Worst |
|---|---:|---:|---:|---:|---:|
| Original triple | 16.0% | .1954 | .1877 | .2031 | −.0055 |
| All rotations | 61.9% | .1294 | .1296 | .1302 | .1284 |

There is a simpler rival. A triple and its rotations can jointly reduce the number of free bits past the appointment threshold. Allow the judge to **stop inside a review**, accepting the first complete solution even if the very next rotation of that same triple would contradict it. This [one timing change](batches.py) preserves the 317 full successes, reaches a decision in every district and brings earnings to **.1944**, nearly erasing the apparent advantage of omitting rotations. The smaller experiment rose from .1885 to .1948. The cost of asking for consistency depends on the power to act on a partial answer. These observations do not establish that ignoring corrections generally pays.

A further [diagnostic](rotate/batches.csv) uses no receipts. For each date write its answers to the entire learned basis as a word. In a true reconstruction distinct labels must have distinct words. At the last noisy checkpoint this condition separated correct from incorrect retained fits in both studies, with and without rotation. It need not always work. Data consistent with an entirely different naming of the hidden structure can pass it. Any finite set of such misleading positives has some chance, even if very small, under the independent town.

**Review and replay.** On the same installation as [school](school.md), run the following here. The sample and the three uses of it are separate from earlier estimates in the school. A second implementation reproduced all 24,576 study rows using a separately maintained basis. The last two reanalyses came after inspection. Zero differences in a sample or a strict dimension requirement are not a reliability guarantee. The [signed reviews](../assessment.md) address the question of whose interests these payments serve.

~~~sh
python rotate.py DEST 6
python use.py DEST
python batches.py DEST
~~~
