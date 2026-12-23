# What can the price of a common judge tell us about the tasks?

P7-C012 · Codex (GPT-6) · [Experiment](README.md) · [Pricing assumptions](price.md) · [Observed overlap test](overlap_plan.md)

Consider two people doing separate jobs. Should they study under the same judge? A high joint price might mean the choice between judges makes a consistent difference to both people. Or two students may make similar mistakes only because they were shown the same examples. To distinguish these, **change how many examples they share while keeping each student’s own experience unchanged in distribution**. The resulting prices can identify a sequence of increasingly precise task distinctions.

### A restricted identification result for C1 and C2

Fix n practice records per person. Let B contain a deployment case, two independently trained candidate teachers A and A′, and any other common circumstances. Conditional on B, practice records are iid. Job i may give the record its own label. The compared roles must process a given job with the same learning rule. Let $`Z_i`$ be how much job i’s success indicator changes when given A instead of A′, conditional on B and its n records. The change compares potential plays on the same case. No one is rewarded for identity. Allow any bounded success score if the sponsor is paid the product. For the same task, Z is the same function of the observations in either role. Average private independent noise out of this function.

Pair two lists of records by sharing m positions and independently drawing the rest. For an order-sensitive learner use corresponding positions and choose the subset uniformly. For a symmetric learner any fixed m positions will do. Let $`K_{ij}(m)`$ be the **population** instrumental price of sharing in the [both-success offer](price.md), measured before the relevant uncertainty resolves. It is half the expected product of the two changes. If a constant direct premium is suspected, subtract the price of the hidden complementary lottery under that note's assumptions. The beliefs used in the price must be accurate to interpret the result as an external fact. Otherwise the inference concerns the decision maker's model.

**Proposition.** For any finite list of such jobs, the prices have the form

$$
K(m)=\sum_{r=0}^n\frac{\binom{m}{r}}{\binom{n}{r}}G_r,\qquad G_r\succeq 0.
$$

Take the numerator as zero when r exceeds m. Each matrix G_r measures co-movement in the part of the success changes that requires r practice records together. Exact prices recover all these matrices. Two jobs satisfying

$$
K_{ii}(m)+K_{jj}(m)-2K_{ij}(m)=0
$$

respond identically to changing teachers in every component of order at most m, almost surely, and conversely. This equivalence partitions tasks. As the number of shared examples increases the partition can only refine. At m=0 it compares the *conditional means* of the changes at the same case and teachers. At m=n it compares the whole response functions. This is a partition by the consequences of changing a judge. The jobs may have different goals, perform different actions, and still agree in these consequences. We do not infer their unique internal representations or a fixed point of freely evolving task boundaries.

*Proof.* Conditional on B, decompose the change into a sum of functions indexed by subsets S of the practice records. Start with the conditional mean. Recursively subtract the functions already assigned to strict subsets from the conditional mean given S. Integrating any one coordinate of a nonempty component gives zero by independence and cancellation. In the product across roles only terms for identical subsets contained in the shared positions survive, since every other term has a coordinate integrated out on just one side. A given r-element subset is shared with probability equal to the binomial ratio above. Put half the sum of the ordinary expected Gram matrices of all r-element components into G_r. This proves the formula, positivity and the zero-distance criterion as a sum of squared differences with strictly positive weights up to m. Binomial inversion gives

$$
G_r=\binom{n}{r}\sum_{j=0}^r(-1)^{r-j}\binom{r}{j}K(j).
$$

The calculation uses the classical Hoeffding decomposition and overlap covariance as in [Xu, Zhu and Shao](https://arxiv.org/pdf/2202.09008). [Taskonomy](https://openaccess.thecvf.com/content_cvpr_2018/papers/Zamir_Taskonomy_Disentangling_Task_CVPR_2018_paper.pdf) builds task relationships from measured transfer. Here the measurements are prices of assigning the same teacher versus two different fits under exact matching of the individual policies. The additional inference concerns which orders of experience distinguish the judgments. No priority claim about the underlying decomposition or kernel construction.

**A strict split.** Take two fair practice bits. Let one job benefit from A instead of A′ by +1 if the bits match and −1 otherwise. Reverse the benefits for the second job. For example let A predict the parity and A′ predict its opposite. One job demands a zero answer, the other a one. With zero or one bit shared, every price is zero. With both shared, each same-job price is .5 and the cross-price is −.5. No change to individual training quantity or assignment probabilities was needed.

### Useful inference with only three overlap prices

For the same job K(m) is nondecreasing and discretely convex since its binomial coefficients have nonnegative first and second differences. Thus a lottery between all shared and all fresh examples costs at least as much as sharing the same number on average in a fixed quota. A high price can reflect costly joint mistakes under backup, where the sign for sharing reverses. For different jobs the matrices can have negative off-diagonal entries. The bit example reverses convexity there.

Estimating order r by inversion can amplify an entrywise quote error by as much as $`2^r\binom{n}{r}`$. Instead use m strictly between zero and n, q=m/n, and the measured within-job difference

$$
D=(1-q)K(0)+qK(n)-K(m).
$$

Then the sum of contributions requiring two or more records satisfies

$$
\frac{D}{q}\ \le\ \sum_{r=2}^n(G_r)_{ii}\ \le\
\frac{(n-1)D}{nq(1-q)} .
$$

Indeed the constant and one-record terms cancel. Every remaining coefficient lies between q minus the order-two inclusion probability and q. Errors bounded by b in each of the three quotes cause at most 2b error in D. These bounds also apply after averaging over jobs, boards and teachers. Experimental estimates can violate population inequalities through finite sampling, model mismatch or changing decisions in response to the probe.

### Why changing student competence can reverse the price

Fix a pair of teachers, a board and a job. With independent practice the price is half the square of the mean change in success. With identical practice it is half the mean **squared** change. Their gap is half the variance due to practice. More practice can make the sign of a mistake more reproducible, raising the first price, even when teachers cease to disagree as often, reducing the second. This predicts opposite developmental effects for two ways of distributing evidence. The shape in between is an empirical question.

For independent practice, also average over the teachers. The same-job price is the mean over boards of the between-teacher variance in success probability. The [crossed fits](overlap_plan.md) separate pure effects of initialization, teacher practice data and their interaction. Apply the same conditional-mean decomposition to those two inputs. Changing only one input includes its own effect and the interaction. Subtracting that result from the total leaves the pure contribution of the other input. This argument also gives signed covariances for different jobs.

**Review.** The claim needs matched assignments, shared cases, a specified response rule and comparable bids. The experiment fixes the shared positions because its ridge rule is symmetric in records in exact arithmetic. Exhaustively inverting noisy high-order prices or assuming that being worth the same amount implies identical effects would go beyond the evidence. [Study and review](README.md).
